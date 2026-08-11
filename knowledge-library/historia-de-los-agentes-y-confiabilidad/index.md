---
topic: Historia de los agentes, tres olas que no escalaron, tres cerrojos que se abrieron y la aritmética que sigue rota
language: Español
sources:
  - talk: agent-fundamentals
    date: 2026-08-11
    contributed: Las tres olas anteriores y su modo común de falla, los tres cerrojos (planificar, manos, memoria) con AutoGPT como caso, la confiabilidad compuesta (0,95 elevado a 10) con sus tres consecuencias de gestión, y el contraste automatizar contra aumentar del Anthropic Economic Index.
last_updated: 2026-08-11
---

# Historia de los agentes y confiabilidad de las cadenas largas

Tres preguntas de negocio, no historia de la computación: por qué no funcionó antes, por qué ahora sí, y qué sigue sin funcionar. El detalle de MCP vive en [`../mcp-y-estandares-abiertos/index.md`](../mcp-y-estandares-abiertos/index.md).

## Tres olas, la misma promesa

| Ola | Prometía | Por qué no escaló |
|---|---|---|
| **Años 80 · Sistemas expertos** | Codificar el criterio del experto en reglas | Cada excepción pedía una regla nueva |
| **Años 2010 · RPA** | Automatizar el clic en la pantalla | Se rompía al cambiar la pantalla |
| **2016-2020 · Chatbots** | Atender al cliente sin gente | Árbol de decisión disfrazado de conversación |

Las tres murieron por lo mismo: frágiles ante la excepción. Y la excepción es donde vive el trabajo real. Esa es la vara para juzgar si esta vez cambió algo.

RPA merece un párrafo aparte porque muchas organizaciones la tienen instalada hoy: automatizaba el proceso malo tal como estaba, que es la causa 4 de la lista de fracasos vista desde 2010 (ver [`../adopcion-retorno-y-fracaso-de-la-ia/index.md`](../adopcion-retorno-y-fracaso-de-la-ia/index.md)).

## Cerrojo 1 · Planificar

Entre 2022 y 2023 el modelo pasó de completar texto a descomponer un objetivo en pasos y decidir el siguiente según el resultado del anterior.

**AutoGPT, marzo de 2023.** El primer intento ruidoso de autonomía total sin supervisión. Se volvió viral y fracasó.

Qué documenta la fuente primaria y qué no. El repositorio (186.500 estrellas y 46.100 forks al 11 de agosto de 2026, Python) confirma el origen en marzo de 2023 y, sobre todo, **la corrección de rumbo**: la autonomía total quedó archivada en el directorio `classic/` bajo licencia MIT, y el producto actual es una plataforma de flujos de trabajo con disparadores explícitos (a demanda, por horario o por evento), lienzo visual, marketplace y un tablero de supervisión que muestra corridas, estados, costos y **acciones requeridas**, que es una cola de aprobación humana. El README, previsiblemente, no describe a su propio antecesor como un fracaso: los modos de falla que se le atribuyen (loops, gasto, nada terminado) necesitan otra cita. Lo que este repositorio prueba es el pivote, que es la evidencia más fuerte.

Precisión de licencia, para un público que la va a notar: el directorio `autogpt_platform/` está bajo **Polyform Shield 1.0.0**, que es source-available y no open source OSI (gratis para uso personal e interno de negocio, prohibida la reventa como servicio hosteado competidor). Solo `classic/` y el resto son MIT.

**La lección de management, que sigue vigente:** la autonomía sin verificación no es un producto. Es una demo.

## Cerrojo 2 · Las manos

Un modelo que planifica pero no puede tocar nada es un consultor sin teléfono. Esta es la pieza «acciones» de la anatomía formal, y la abrió MCP como estándar de conexión. Cronología verificada, argumento de compra y cifras: [`../mcp-y-estandares-abiertos/index.md`](../mcp-y-estandares-abiertos/index.md).

## Cerrojo 3 · La memoria

Un agente que planifica y tiene manos pero arranca de cero cada vez no acumula. Cuatro piezas resuelven eso, con los nombres que usa la herramienta:

1. **Archivos `.md`**, la evidencia y los datos.
2. **Instructions**, la regla que aplica a toda tarea.
3. **Skills**, el procedimiento que se explica una vez.
4. **Memory**, la continuidad entre tareas.

El detalle operativo de las cuatro está en [`../claude-cowork/index.md`](../claude-cowork/index.md).

## Lo que sigue roto: la confiabilidad se compone

Un agente que acierta el **95 % de los pasos individuales** termina bien solo el **60 % de las tareas de diez pasos encadenados**. La cuenta es directa: 0,95 elevado a 10 da 0,60.

| Largo de la cadena | Probabilidad de que la tarea completa salga bien |
|---|---|
| 1 paso | 95 % |
| 3 pasos | 86 % |
| 5 pasos | 77 % |
| 10 pasos | 60 % |

Dicho de otra forma: un agente que acierta 19 de cada 20 pasos falla cuatro de cada diez tareas de diez pasos, no porque el modelo sea malo, sino porque los errores se multiplican. La distancia entre la intuición (casi todos apuestan a 95 % u 86 %) y la aritmética es el contenido de la lámina.

**Tres consecuencias de diseño de proceso, que le pertenecen a quien gestiona:**

- **Cadenas cortas.** Cinco tareas de tres pasos, en vez de una de quince.
- **Puntos de control donde el error es caro.** Ahí va la aprobación humana, no en todos lados.
- **Por eso el humano sigue en el medio.** No es desconfianza, es aritmética.

Este resultado es también el que justifica medir: si la cadena larga se rompe, hay que saber dónde se rompe.

Evidencia convergente desde otra fuente: en el MIT NANDA, ante la pregunta de a quién asignarían una tarea, los encuestados prefieren humano en **90 %** de los proyectos complejos (trabajo de varias semanas, gestión de clientes) y prefieren IA en **70 %** de las tareas rápidas (mails, resúmenes, análisis básico).

## Automatizar o aumentar

Distribución del uso real medido por el **Anthropic Economic Index**:

| | Aumentación | Automatización |
|---|---|---|
| Uso personal (claude.ai) | 50 % | 50 % |
| Uso empresarial (API) | 12 % | 77 % |

La organización automatiza lo acotado y verificable; la persona se aumenta en lo ambiguo. Es la misma distinción de los tres niveles de autonomía, medida sobre uso real. En el uso empresarial el 11 % restante queda sin clasificar.

**Estado de verificación, importante.** La captura disponible del Economic Index es la página de aterrizaje del tablero interactivo, que **no contiene la mitad empresarial**: no hay dataset de API, ni campos de modo, ni ningún par parecido al 12/77. Ese par tiene que salir del informe del índice sobre uso de API, que no se capturó. Lo que sí es citable desde la captura, y es interesante por sí mismo, es que el reparto aumentación-automatización resulta llamativamente **plano en todo el mundo**: 121 países entre 42,37 % y 58,74 % de aumentación (Noruega la más alta, Zimbabue la más baja, Estados Unidos 50,41 / 49,59, Argentina 52,13 / 47,87), y 51 estados de EE. UU. más DC entre 46,09 % y 54,48 %. En ese dataset aumentación y automatización son complementos exactos, así que un par que no suma 100 pertenece a otra edición con otra taxonomía.

Dato del deck que **no** está en la captura y hay que sostener con otra fuente o retirar: «cerca de la mitad de los puestos ya tiene al menos un cuarto de sus tareas tocadas por el modelo».

## Imágenes

- `talks/agent-fundamentals/images/s4-2-1-tres-olas-anteriores.png`. Sistemas expertos, RPA y chatbots en paralelo, con la misma fila de falla.
- `talks/agent-fundamentals/images/s4-8-1-confiabilidad-compuesta.png`. Barras de 95 %, 86 %, 77 % y 60 % según el largo de la cadena.
- `talks/agent-fundamentals/images/s4-9-1-automatizar-o-aumentar.png`. Barras agrupadas de uso personal contra uso empresarial.

## References

- [`../../talks/agent-fundamentals/final.md`](../../talks/agent-fundamentals/final.md). Bloque «Historia» completo (láminas 4.1 a 4.10), con la votación que instala la brecha entre intuición y aritmética.
- [`../../talks/agent-fundamentals/research/corpus/github-autogpt.web.md`](../../talks/agent-fundamentals/research/corpus/github-autogpt.web.md). Estado actual del repositorio, licencias y la advertencia de qué documenta y qué no.
- [`../../talks/agent-fundamentals/research/corpus/anthropic-economic-index.web.md`](../../talks/agent-fundamentals/research/corpus/anthropic-economic-index.web.md). Datos recuperados del tablero y las cinco discrepancias contra el deck.
- [`../../talks/agent-fundamentals/research/corpus/mit-nanda-genai-divide-2025.pdf.md`](../../talks/agent-fundamentals/research/corpus/mit-nanda-genai-divide-2025.pdf.md). El 90/10 de trabajo complejo y el 70/30 de tareas rápidas (exhibit pg. 13).
- Anthropic Economic Index: https://www.anthropic.com/economic-index
- AutoGPT: https://github.com/Significant-Gravitas/AutoGPT
