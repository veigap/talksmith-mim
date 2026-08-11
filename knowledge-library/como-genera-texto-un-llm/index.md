---
topic: Cómo genera texto un LLM — predicción del próximo token, softmax con temperatura, muestreo ponderado y test-time compute
language: Español
sources:
  - talk: hiperparametros-ai
    date: 2026-07-07
    contributed: El modelo mental de generación token a token (candidatos con confianza → ruleta ponderada), la mecánica del softmax con temperatura (fórmula + ejemplo numérico), el pipeline completo del sampling, y el fundamento de por qué "razonar más" equivale a "generar más tokens" (cómputo fijo por token, contexto como scratchpad, test-time compute).
  - talk: claude-desktop-chat
    date: 2026-08-11
    contributed: El in-context learning como única palanca disponible sobre un modelo ya entrenado, y las dos formas de enriquecer el contexto (búsqueda web y conectores) que se derivan de esa restricción.
last_updated: 2026-08-11
---

# Cómo genera texto un LLM

La mecánica interna sobre la que se apoyan las perillas de inferencia. Este archivo cura el **substrato técnico** (cómo se produce cada palabra y dónde "engancha" cada parámetro). La lectura de negocio de las perillas vive en [`../parametros-inferencia-llm/index.md`](../parametros-inferencia-llm/index.md); el detalle del razonamiento/effort en [`../razonamiento-y-effort-en-llms/index.md`](../razonamiento-y-effort-en-llms/index.md).

## El modelo mental mínimo (sin fórmulas)

Un LLM hace una sola cosa, muchas veces: **predecir la siguiente palabra (token)**. En cada paso arma una **lista de candidatos con un puntaje de confianza** (los `logits`, puntajes crudos por token). Elige uno, lo agrega al texto y vuelve a empezar leyendo todo lo escrito hasta ahí. La clave conceptual: el modelo no tiene *una* respuesta, tiene una *lista rankeada* de opciones; todas las perillas de sampling intervienen en esa lista (cuánto respetarla, cuánto cortarla).

![El modelo arma una lista de palabras candidatas con un puntaje de confianza y elige una](images/s2-1-1-candidatos-con-confianza.svg)

**Elegir no es siempre el más probable.** La selección tiene un componente de azar: es una **ruleta ponderada** donde cada candidato ocupa una tajada proporcional a su confianza. El más probable gana más seguido, pero no siempre — y esa es la razón por la que la misma pregunta da respuestas distintas.

![La palabra final sale de una ruleta ponderada por confianza, no siempre la más probable](images/s2-2-1-ruleta-ponderada.svg)

## La mecánica: logits, softmax y temperatura

Los `logits` (puntajes crudos) se convierten en probabilidades vía **softmax**, que incorpora la **temperatura `T`** dividiendo cada logit:

```
P(token_i) = exp(logit_i / T) / Σ exp(logit_j / T)
```

- **T → 0:** los logits se agrandan; el token top se lleva casi toda la probabilidad → salida casi determinista (*greedy* / argmax).
- **T = 1:** distribución tal cual la produjo el modelo.
- **T > 1:** aplana la distribución (más variedad, más riesgo de incoherencia).

Punto conceptual importante: **la temperatura NO selecciona el token** — arma/deforma la distribución; quien *elige* es el **sampler**, mediante muestreo aleatorio ponderado (la ruleta, vía la CDF / suma acumulada; el número aleatorio — donde entra el `seed` — cae en la porción correspondiente).

**Ejemplo numérico** (logits `[2.0, 1.0, 0.5]`):

| Token | logit | T=0.5 | T=1.0 | T=2.0 |
|-------|-------|-------|-------|-------|
| A | 2.0 | ~0.84 | ~0.63 | ~0.48 |
| B | 1.0 | ~0.11 | ~0.23 | ~0.29 |
| C | 0.5 | ~0.05 | ~0.14 | ~0.23 |

A T=0.5 el token A domina (84%) → predecible; a T=2.0 la distribución se aplana.

![Temperatura baja concentra la elección; temperatura alta aplana la distribución](images/s3-1-1-temperatura-baja-vs-alta.svg)

**Ejemplo de la ruleta / CDF** (probabilidades A=0.48, B=0.29, C=0.23):

```
A: 0.00 – 0.48
B: 0.48 – 0.77
C: 0.77 – 1.00
```

El random (ej. 0.63) cae en el rango de B → se elige B. "Cada uno gana proporcional a su tajada", no "el más probable gana siempre".

## El pipeline completo del sampling

```
logits → [temperature deforma] → [top_k / top_p / min_p recortan] →
       → normalizar → muestreo aleatorio ponderado (con seed) → token elegido
```

Los recortes (todos alternativos entre sí, en la práctica se usa uno): **`top_p`** (nucleus) conserva el conjunto mínimo de tokens que suma la probabilidad p y descarta la cola; **`top_k`** deja solo los K más probables (más crudo); **`min_p`** descarta lo que esté por debajo de un umbral relativo al token top (buen balance a temperaturas altas).

## Reproducibilidad: por qué `seed` es "best effort"

Mismo seed **no** garantiza misma salida. Cuatro razones: (1) hardware/paralelización GPU — el punto flotante no es perfectamente asociativo; el orden de acumulación de sumas cambia mínimamente los logits y puede voltear un empate cercano; (2) batching en servidores compartidos; (3) cambios del provider (actualización de modelo/infra rompe el mapeo — OpenAI acompaña el seed con `system_fingerprint`); (4) `temperature=0` (greedy) no es lo mismo que seed y tampoco es 100% determinista por (1). Determinismo real solo corriendo el modelo uno mismo con hardware fijo, batch de tamaño 1 y kernels deterministas.

## Test-time compute: por qué "razonar más" = "generar más tokens"

Un transformer hace una cantidad **FIJA** de cómputo por token (mismo forward pass); un token "fácil" y uno "difícil" consumen exactamente lo mismo. La única forma de gastar más cómputo en un problema es **generar más tokens**. Los "reasoning tokens" son tokens comunes (mismo mecanismo next-token: logits → temperature → sampler → token; indistinguibles a nivel de máquina). El **contexto funciona como memoria de trabajo**: cada token generado se appendea y los siguientes lo leen vía self-attention → un problema difícil se convierte en una secuencia de muchos forward passes. Esto es **test-time compute** (cómputo en serie; el contexto como "la cinta de una máquina de Turing improvisada"). Es el fundamento mecánico del razonamiento/"effort" — desarrollado en [`../razonamiento-y-effort-en-llms/index.md`](../razonamiento-y-effort-en-llms/index.md).

## In-context learning: por qué el contexto es la única palanca

Consecuencia directa de toda la mecánica anterior, y la bisagra con el uso cotidiano del producto. Un modelo desplegado tiene los pesos congelados: responde desde su **memoria de entrenamiento**, una foto que llega hasta la fecha de corte. De ahí sus dos límites conocidos: la información posterior al corte no existe para él, y ante un vacío inventa con confianza.

**In-context learning** es la capacidad de un modelo de lenguaje de adaptar su comportamiento, o de aprender una tarea nueva, **solo a partir de lo que ve en el prompt**, sin que se actualicen sus pesos ni se lo reentrene. Cada token que entra al contexto condiciona la distribución del token siguiente, que es exactamente el mecanismo curado más arriba: el contexto no es un anexo, participa en cada forward pass.

Consecuencia práctica: sobre un modelo ya entrenado, **enriquecer el contexto es la única palanca disponible** para cambiar lo que responde. Solo hay dos formas de llenarlo, y las dos son las mismas que enseña el bloque de producto:

1. **Traer información al contexto.** Búsqueda web, documentos pegados, archivos leídos. La respuesta pasa a apoyarse en texto presente, y por eso se pueden citar fuentes.
2. **Conectar el modelo a los sistemas del usuario.** Mail, calendario, documentos, sistemas internos, vía conectores. Además de traer información, habilita acciones.

Nota de encuadre: el mismo mecanismo explica por qué el contexto funciona como memoria de trabajo en el razonamiento (ver *Test-time compute* arriba) y por qué funciona como fuente de datos en un agente. Es una sola cosa vista desde dos usos. La bajada de producto, con la regla de cuándo exigir búsqueda y cómo se autorizan los conectores, vive en [`../chat-de-claude-connectors-y-schedule/index.md`](../chat-de-claude-connectors-y-schedule/index.md).

## Definiciones

- **in-context learning:** adaptación del comportamiento a partir de lo que entra en el prompt, sin actualizar pesos ni reentrenar.
- **fecha de corte de entrenamiento:** hasta dónde llega la memoria del modelo; lo posterior no existe para él salvo que entre por contexto.
- **logits:** puntajes crudos sin normalizar por token candidato.
- **softmax:** convierte logits en probabilidades (fórmula arriba).
- **temperature (T):** factor que divide los logits antes del softmax; reescala la distribución. No selecciona el token.
- **sampler / sampling:** mecanismo que *elige* un token de la distribución final vía muestreo aleatorio ponderado.
- **greedy / argmax:** caso límite T=0; siempre el token más probable.
- **top_p / top_k / min_p:** recortes de la lista de candidatos (ver pipeline).
- **seed / system_fingerprint:** reproducibilidad "best effort"; el fingerprint señala si cambió el backend.
- **test-time compute:** ganar capacidad generando más tokens, usando el contexto como scratchpad.

## References

- [`../../talks/claude-desktop-chat/final.md`](../../talks/claude-desktop-chat/final.md). Sección 2 «Context augmentation»: la definición de in-context learning aportada por el presentador y las dos palancas que se derivan. La documentación de Anthropic sobre búsqueda web sostiene el encuadre (sin búsqueda, el modelo responde limitado a su información de entrenamiento).
- `../../talks/hiperparametros-ai/research/corpus/parametros-llm.md.md` — record único (transcripción Q&A con un LLM, 2025+). Secciones fuente: "Key claims" (mecánica de temperature, sampler, seed, transformer y test-time compute), "Definitions and terminology", "Evidence and examples" (ejemplo numérico, ruleta/CDF, pipeline), y "Raw / preserved excerpts" (fórmula del softmax verbatim, "Resumen encadenado — transformer, effort y tokens").
