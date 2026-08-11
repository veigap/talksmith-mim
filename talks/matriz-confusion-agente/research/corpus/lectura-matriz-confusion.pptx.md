---
source_file: lectura-matriz-confusion.pptx
source_type: article
ingested_at: 2026-08-11
---

# Lectura adicional Clase 4 — La matriz de confusión adentro del agente

## Provenance
- Original location: `research/articles/lectura-matriz-confusion.pptx`
- Format: pptx (14 slides, plantilla IAE, exportado desde Google Slides)
- Author / source (if known): Claudio Righetti, Paulo Veiga
- Date of original (if known): sin fecha en el deck. Complementa la Clase 4 del 11 de agosto de 2026.

> **Nota de uso.** Material de lectura para la plataforma. No se dicta en clase. Complementa el bloque 04 (Métricas) de la Clase 4. En este Talk se lo trata como fuente: la estructura y la cantidad de láminas se conservan, el contenido se reescribe.

---

## Key claims

### La tesis
- La Clase 4 aplicó la matriz de confusión a **la tarea completa**: ¿el reporte del lunes se usó o se rehízo a mano? Esta lectura la aplica a **cada paso intermedio** del agente.
- «La matriz de la tarea dice que el agente falló. La matriz por paso dice dónde tocar para que deje de fallar.»
- «El comportamiento global es un flujo. Las piezas del flujo son clasificaciones, y eso sí entra en cuatro casillas.»
- Un agente que completa el 60 % de las tareas puede estar acertando el 95 % de los pasos. El problema no es «el agente»: es un paso concreto que todavía no se mide. (Es el mismo 0,95^10 ≈ 0,60 de la Clase 4, leído desde el otro lado.)

### Un agente toma decenas de decisiones por corrida
Cinco decisiones binarias en una sola corrida, cada una con su propia matriz:
1. **Entiende el pedido** — ¿de qué se trata?
2. **Elige la herramienta** — ¿cuál invoco?
3. **Recupera contexto** — ¿este dato sirve?
4. **Chequea permisos** — ¿puedo hacerlo?
5. **Decide si terminó** — ¿ya está?

Ninguna se ve en el resultado final, y todas lo determinan.

### Los cuatro cuadrantes
La pregunta en cada paso es binaria: **¿el agente debía hacer esto?** Cruzada con lo que hizo, da cuatro casillas.

| | CORRESPONDÍA | NO CORRESPONDÍA |
|---|---|---|
| **EJECUTÓ** | TP — acierto ejecutando | FP — **sobre-ejecución** |
| **SE ABSTUVO** | FN — **omisión** | TN — acierto absteniéndose |

- **Sobre-ejecución (FP)** — hizo algo que no correspondía: quemó tokens, sumó latencia o produjo un efecto no pedido.
- **Omisión (FN)** — no hizo algo que sí correspondía: la tarea queda incompleta o el riesgo queda sin cubrir.
- «El vocabulario técnico es TP / FP / FN / TN. El vocabulario de gestión es acierto, se pasó, se le escapó.»
- **Asimetría de detección:** «El FP se ve en la factura y en la latencia, así que se detecta solo. El FN es silencioso: hay que ir a buscarlo.»

### Ejemplos por casilla (agente de consulta de cuentas)
- **TP** — llama a la API de saldos cuando el usuario pregunta cuánto tiene.
- **FP** — corre una búsqueda web inútil, o dispara el filtro de seguridad ante una consulta inofensiva.
- **FN** — no valida permisos antes de una acción sensible; no detecta una inyección de prompt.
- **TN** — no sale a buscar a la web algo que ya tenía en el contexto.

### Los cuatro puntos de decisión donde esto se mide
No se mide «el agente». Se mide un punto de decisión por vez.

1. **Routing** (selección de herramientas) — qué API o función invocar en este paso.
2. **Retrieval** (módulo RAG) — si el fragmento recuperado es relevante para responder.
3. **Guardrails** (seguridad) — si el contenido es tóxico, un jailbreak o una fuga de datos.
4. **Parada** (stop condition) — si el objetivo de la tarea ya se cumplió.

**La regla de oro:** empezar por el módulo donde el error sale más caro, no por el que es más fácil de instrumentar.

### Módulo 1 · Routing
- **Si se pasa (FP):** latencia innecesaria, tokens quemados y efectos secundarios que nadie pidió. Si la herramienta escribe, borra o paga, el costo deja de ser económico.
- **Si se queda corto (FN):** la tarea falla o queda incompleta porque faltó la acción. El usuario recibe una respuesta que suena bien y no hizo nada.
- **Qué priorizar:** depende de si la herramienta lee o escribe. Solo lectura → **recall**. Modifica algo → **precision** más aprobación humana.

### Módulo 2 · RAG / Retrieval
- **Si se pasa (FP):** contamina el contexto con información irrelevante. Contexto sucio es uno de los motores conocidos de la alucinación: el modelo usa lo que se le dio.
- **Si se queda corto (FN):** falta el contexto indispensable. La respuesta sale sin base factual, y suena igual de segura que si la tuviera.
- **Qué priorizar:** **precision**. Traer chunks «por las dudas» se siente prudente y empeora la respuesta.

### Módulo 3 · Guardrails
- **Si se pasa (FP):** falsa alarma, se bloquea una petición legítima. El usuario se frustra y, peor, aprende a esquivar el sistema.
- **Si se queda corto (FN):** brecha de seguridad explotada. Es el único cuadrante de esta lectura que puede terminar en un incidente reportable.
- **Qué priorizar:** **recall**, sin discusión. Único módulo donde los dos errores no se negocian: se calibra con sesgo a bloquear y se acepta la fricción.

### Módulo 4 · Criterio de parada
- **Si se pasa (FP):** dice «terminé» cuando no terminó. Corta el flujo antes de tiempo y entrega una respuesta incompleta que parece final.
- **Si se queda corto (FN):** no reconoce que ya terminó. Entra en bucle, reintenta pasos resueltos y quema presupuesto hasta que alguien lo corta.
- **Qué priorizar:** los dos errores son caros y apuntan en direcciones opuestas. Por eso la parada no se deja solo al criterio del modelo: va con **tope de pasos y tope de gasto**.

### Precision y Recall
- **Precision** (precisión de ejecución) = `TP ÷ (TP + FP)`. De todas las veces que el agente actuó, ¿cuántas debía actuar? Mide la pureza de sus acciones. Sube cuando deja de hacer cosas de más. **Es la métrica del que se pasa.**
- **Recall** (cobertura de tareas) = `TP ÷ (TP + FN)`. De todas las veces que debía actuar, ¿cuántas actuó? Mide la exhaustividad. Sube cuando deja de omitir. **Es la métrica del que se queda corto.**
- Ninguna sola alcanza: un agente que nunca actúa tiene precision perfecta, y uno que invoca todo tiene recall perfecto. Los dos son inútiles.

### El balance y el F1-score
- Precision y Recall se mueven en direcciones opuestas: más cauto → omite más; más activo → se pasa más.
- **F1-score:** combina las dos en un solo número y da bajo si cualquiera está mal. Sirve para comparar dos versiones del agente sin mirar cuatro cifras.
- **Cuándo no usarlo:** cuando los dos errores no cuestan igual. En guardrails un F1 alto puede esconder una brecha, porque promedia un error barato con uno caro. Ahí se mira recall a secas.
- **La lectura de gestión:** el número que resume no reemplaza la pregunta de cuál de los dos errores cuesta más. «El F1 sirve para iterar; el costo del error, para decidir.»

### Resumen operativo

| Módulo | Qué priorizar | Por qué |
|---|---|---|
| Routing | Depende del efecto | Recall si la herramienta solo lee; precision si escribe o paga. |
| RAG / Retrieval | Precision | El contexto contaminado empeora la respuesta más que el contexto corto. |
| Guardrails | Recall | Un bloqueo de más molesta; uno de menos es un incidente. |
| Criterio de parada | Tope duro de pasos | Los dos errores son caros: no se resuelve con una métrica sola. |

Y siempre la misma pregunta antes de elegir: en este punto de decisión, ¿cuál de los dos errores le sale más caro al negocio?

### Cierre — cómo se usa sin ser data scientist
Es la misma planilla del eval de la Clase 4, con una columna más: **en qué paso se tomó la decisión**.

1. **Elegir un solo punto de decisión.** No medir «el agente». Empezar por routing o retrieval, que son los que más rinden.
2. **Juntar 20 casos y etiquetar a mano qué correspondía.** Sí actuar / no actuar. Es la parte aburrida, y la única que produce una métrica de verdad.
3. **Contar las cuatro casillas.** Precision y Recall salen de dos divisiones.
4. **Decidir qué error se va a tolerar, y recién ahí tocar algo.** Cambiar el prompt o el umbral sin haber elegido qué error importa es mover perillas a ciegas.

«Veinte casos etiquetados a mano valen más que cualquier dashboard que no sepas de dónde sale.»

---

## Definitions and terminology

- **TP (verdadero positivo)** — ejecutó y correspondía.
- **FP (falso positivo) · sobre-ejecución** — ejecutó y no correspondía.
- **FN (falso negativo) · omisión** — se abstuvo y correspondía.
- **TN (verdadero negativo)** — se abstuvo y no correspondía.
- **Precision** — `TP ÷ (TP + FP)`. Pureza de las acciones.
- **Recall** — `TP ÷ (TP + FN)`. Exhaustividad.
- **F1-score** — combinación de precision y recall que castiga el desbalance.
- **Routing** — selección de herramientas: qué API o función invocar.
- **Retrieval / RAG** — recuperación de fragmentos de contexto y su relevancia.
- **Guardrails** — control de seguridad y contenido: toxicidad, jailbreak, fuga de datos.
- **Criterio de parada / stop condition** — decisión de si el objetivo ya se cumplió.
- **Inyección de prompt** — usada en el ejemplo de FN de guardrails; el deck no la define (sí se definió en la clase de seguridad).
- **Chunk** — fragmento recuperado por el módulo RAG. El deck lo usa sin desplegar.
- **Faro** — el agente de ejemplo del curso, que produce el reporte de los lunes.

---

## Evidence and examples

- **Ejemplo trabajado (agente de consulta de cuentas)**, una casilla por vez: API de saldos (TP), búsqueda web inútil o filtro de seguridad disparado de más (FP), permisos sin validar o inyección no detectada (FN), no buscar en la web lo que ya estaba en contexto (TN).
- **La aritmética heredada de la Clase 4:** 60 % de tareas completas con 95 % de acierto por paso. Acá se usa para argumentar que el número global no localiza la falla.
- El deck no trae cifras de terceros ni citas externas. Todo el material es conceptual o del caso Faro.

---

## Inconsistencies / open questions

- **Sin fuentes citadas.** A diferencia del deck de la Clase 4, esta lectura no atribuye ninguna afirmación. La frase «contexto sucio es uno de los motores conocidos de la alucinación» es la única que se beneficiaría de una referencia.
- **«Chunk» e «inyección de prompt» se usan sin desplegar.** Por la regla del repo (todo término técnico estrena su propia lámina antes del primer uso), conviene glosarlos en lámina, aunque sea material de lectura.
- **El deck no dice cuántos casos etiquetar en el paso 2 de forma consistente con la Clase 4:** acá pide **20 casos**, la Clase 4 pide **10**. La diferencia es deliberada (una decisión binaria por paso necesita más muestra que una tarea completa), pero conviene decirlo explícito para que no lea como contradicción.
- **No hay notas del orador en 12 de las 14 láminas.** Es material de lectura, así que las notas cumplen otro rol: acompañar al lector, no al presentador.
- **La slide 1 declara «No se dicta en clase»** — el registro y el formato tienen que sostener eso: nadie va a estar al lado explicando.

---

## Images / diagrams

- `lectura-matriz-confusion.pptx/images/logo-iae.png` — **Depiction:** logo institucional IAE Business School / Universidad Austral, en la portada. **Why it matters:** identidad de marca; no aporta contenido. **Transcribed text:** «IAE Business School · Universidad Austral».

El deck no trae diagramas rasterizados: todos los esquemas están hechos con formas nativas. Candidatos a diagrama ASCII en el redraft:

1. **La cadena de cinco micro-decisiones** (slide 3) — entiende → elige herramienta → recupera contexto → chequea permisos → decide si terminó.
2. **La matriz 2×2 ejecutar/abstenerse** (slide 4) — TP / FP / FN / TN con las dos casillas de error marcadas.
3. **Los cuatro módulos** (slide 6) — routing, retrieval, guardrails, parada.
4. **El eje precision-recall** (slide 12) — la tensión entre los dos y dónde cae cada módulo.
5. **Las fórmulas en notación de casillas** (slide 11) — TP ÷ (TP+FP) y TP ÷ (TP+FN) dibujadas sobre la matriz, mostrando qué columna y qué fila se dividen.

---

## Raw / preserved excerpts

### Estructura — las 14 slides

| # | Rótulo | Título |
|---|---|---|
| 1 | Portada | La matriz de confusión — Adentro del agente: cada micro-decisión, evaluada |
| 2 | LECTURA ADICIONAL · CLASE 4 | En clase la matriz miró la tarea. Acá mira cada paso. |
| 3 | LA IDEA | Un agente no toma una decisión. Toma decenas. |
| 4 | LOS CUATRO CUADRANTES | Ejecutar o abstenerse, acertar o errar |
| 5 | LOS CUATRO CUADRANTES · EJEMPLOS | Cómo se ve cada casilla en la práctica |
| 6 | DÓNDE SE APLICA | Cuatro lugares del agente donde esto se mide |
| 7 | MÓDULO 1 DE 4 · ROUTING | Selección de herramientas |
| 8 | MÓDULO 2 DE 4 · RAG | Relevancia de lo recuperado |
| 9 | MÓDULO 3 DE 4 · GUARDRAILS | Seguridad y contenido |
| 10 | MÓDULO 4 DE 4 · CRITERIO DE PARADA | Saber cuándo terminó |
| 11 | MÉTRICAS DERIVADAS | Precision y Recall: dos preguntas distintas |
| 12 | MÉTRICAS DERIVADAS · EL BALANCE | Por qué no se pueden maximizar las dos |
| 13 | RESUMEN OPERATIVO | Qué priorizar en cada módulo |
| 14 | CIERRE | Cómo se usa esto sin ser data scientist |

**Anatomía recurrente:** las cuatro láminas de módulo (7–10) comparten plantilla exacta — rótulo «MÓDULO N DE 4», título, la decisión evaluada, un bloque «SI SE PASA · FALSO POSITIVO», un bloque «SI SE QUEDA CORTO · FALSO NEGATIVO» y un cierre «QUÉ PRIORIZAR». Ese paralelismo es deliberado y conviene conservarlo.

### Notas del orador — verbatim

- **Slide 1:** «Material de lectura para la plataforma. No se dicta en clase.»
- **Slide 2:** «Puente con la Clase 4: la matriz que vieron mide la tarea; esta lectura la aplica a cada paso.»
- **Slide 11:** «Las fórmulas están en notación de casillas, no en notación matemática, a propósito.»
- **Slide 14:** «Si un alumno hace una sola cosa de esta lectura, que sea esta slide.»

### Frases-ancla candidatas a conservar verbatim

- «En clase la matriz miró la tarea. Acá mira cada paso.»
- «Un agente no toma una decisión. Toma decenas.»
- «El comportamiento global es un flujo. Las piezas del flujo son clasificaciones.»
- «El vocabulario técnico es TP / FP / FN / TN. El vocabulario de gestión es acierto, se pasó, se le escapó.»
- «El FP se ve en la factura y en la latencia, así que se detecta solo. El FN es silencioso.»
- «Empezá por el módulo donde el error te sale más caro, no por el que es más fácil de instrumentar.»
- «Traer chunks por las dudas se siente prudente y empeora la respuesta.»
- «Un bloqueo de más molesta; uno de menos es un incidente.»
- «Es la métrica del que se pasa» / «es la métrica del que se queda corto».
- «Un agente que nunca actúa tiene precision perfecta, y uno que invoca todo tiene recall perfecto. Los dos son inútiles.»
- «El F1 sirve para iterar; el costo del error, para decidir.»
- «Cambiar el prompt o el umbral sin haber elegido qué error importa es mover perillas a ciegas.»
- «Veinte casos etiquetados a mano valen más que cualquier dashboard que no sepas de dónde sale.»

### Continuidad con la Clase 4

- La matriz de confusión se presenta en la lámina 5.7 de la Clase 4, aplicada a la tarea completa. Esta lectura la baja al nivel de paso.
- El procedimiento de eval de la lámina 5.5 (juntar casos, escribir qué significa «bien», correr, contar, repetir) es el mismo; acá se le agrega la columna del paso y se sube de 10 a 20 casos.
- La pregunta «¿cuál de los dos errores te duele más?» de la votación 4 es la que ordena los cuatro módulos.
- La aritmética 0,95^10 ≈ 0,60 de la lámina 4.8 es el argumento de por qué medir por paso y no por tarea.
- El módulo de guardrails conecta con la clase de seguridad y gobierno («lo mismo que vieron el sábado»).
