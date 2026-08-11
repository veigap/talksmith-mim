---
topic: Qué es un agente, qué no lo es y en qué nivel de autonomía conviene ponerlo
language: Español
sources:
  - talk: agent-fundamentals
    date: 2026-08-11
    contributed: Definición operativa de agente (test de tres preguntas), las cuatro cosas que se venden como agénticas y no lo son, la anatomía formal con la medida de desempeño como cuarta pieza, y la escala de tres niveles de autonomía como decisión de gestión.
  - talk: intro-curso-mim
    date: 2026-08-11
    contributed: Cifras de mercado sobre el nivel de autonomía que las empresas realmente operan (Bain 2026, Zapier 2026) y el patrón de qué tareas se delegan primero.
  - talk: claude-cowork
    date: 2026-08-11
    contributed: El contraste operativo entre chatear y delegar, tal como se enseña sobre una herramienta concreta.
last_updated: 2026-08-11
---

# Qué es un agente y en qué nivel de autonomía ponerlo

Vocabulario mínimo del curso. Este archivo cura la definición y la escala de autonomía. Las cifras de adopción viven en [`../adopcion-retorno-y-fracaso-de-la-ia/index.md`](../adopcion-retorno-y-fracaso-de-la-ia/index.md); cómo se mide si un agente sirve, en [`../metricas-y-evals-de-agentes/index.md`](../metricas-y-evals-de-agentes/index.md).

## La definición operativa

Un LLM contesta, un agente hace. La analogía que funciona con público de gestión: el LLM es un asesor brillante detrás de un vidrio, sabe todo y no toca nada; el agente es un analista junior con acceso al sistema, recibe un objetivo, decide los pasos y los ejecuta. La diferencia está en qué puede tocar y quién decide el próximo paso, no en cuánto sabe el modelo.

**Definición corta, la que se repite en el examen y en la oficina:**

> Un agente decide el paso siguiente, toca algo fuera de la conversación y mira si le salió bien. Si falta una de las tres, es otra cosa.

## El test de las tres preguntas

| | LLM | Agente |
|---|---|---|
| ¿Quién decide qué hacer? | La persona | El agente |
| ¿Puede tocar algo afuera? | No | Sí |
| ¿Mira si le salió bien? | No | Sí |

Ninguna de las tres pregunta cuánto sabe el modelo. Ese es el punto del test.

**Traducción a lenguaje de compra** (las mismas tres preguntas, para hacerle a un proveedor):

1. ¿Qué decide solo, sin que nadie lo apruebe?
2. ¿Qué pasa cuando el caso no está en el guion?
3. ¿Cuál es la tasa de intervención humana de un cliente real?

La tercera es la que más incomoda del otro lado del escritorio, porque obliga a mostrar un número de un cliente concreto en vez de un caso de éxito genérico.

## Cuatro cosas que se venden como agénticas y no cierran el bucle

- **Chatbot.** Responde dentro de un guion. Fuera del guion no actúa.
- **RPA** (automatización de tareas repetitivas en pantalla). Repite clics sobre una pantalla fija. No decide, y si cambia la pantalla se rompe.
- **Reglas fijas.** Si pasa A, hacé B. Cada excepción pide una regla nueva.
- **LLM con plugins.** Contesta y puede llamar a una herramienta, pero la secuencia la arma una persona.

## La anatomía formal

Cuatro piezas: **entorno** (sistemas, archivos, mails, la web), **percepciones** (lo que puede ver antes de decidir), **acciones** (lo que puede tocar) y **medida de desempeño** (contra qué se juzga si lo hizo bien). Es la definición clásica de Russell y Norvig, dicha sin matemática.

El punto que la lámina viene a instalar es la cuarta pieza. La definición formal ya exige una métrica, no la agrega la clase: **sin medida de desempeño no hay agente, hay una demo.**

## Tres niveles de autonomía

«Agente» no es un interruptor de sí o no. Es una escala de tres posiciones:

| Nivel | Qué hace | Cuándo corresponde |
|---|---|---|
| **1 · Sugiere** | Propone y otro ejecuta | Error caro o irreversible |
| **2 · Ejecuta con aprobación** | Hace la tarea y frena antes del paso sensible | El default para casi todo |
| **3 · Ejecuta y avisa** | Completa y reporta después | Error reversible y métricas en verde |

El eje que ordena la escala va de más control a más velocidad. **El nivel se elige por cuánto cuesta el error y si se puede deshacer, y esa es una decisión de gestión, no de programación.** El nivel 3 conviene presentarlo como excepción y no como meta.

## Qué nivel opera el mercado (dato, no opinión)

Las encuestas coinciden en que la autonomía plena es rara y el modelo dominante es el nivel 2:

- **7 %** de las empresas corre agentes totalmente autónomos en producción; **38 %** opera con «aprobación humana requerida» (el modelo dominante) y **32 %** con guardarraíles y excepciones. Bain, *Automation and AI Pathfinder Survey 2026*, n = 951 empresas globales. La nota de la propia fuente aclara que los segmentos no suman 100 por redondeo.
- **38 %** de los líderes encuestados nombra *human in the loop* como su forma de gestionar agentes, definida como poner compuertas de aprobación en el flujo antes de que la salida siga camino; **20 %** dice operar con supervisión mínima. Encuesta Centiment para Zapier, 23 al 27 de octubre de 2025, 525 respuestas de C-suite de EE. UU. en empresas de más de 1.000 empleados.
- Dato de gestión que aporta Bain: entre las empresas que **no** alcanzaron sus objetivos, solo el 38 % tiene agentes en nivel de guardarraíles o superior, contra 50 % de las que sí los alcanzaron. La lectura de Bain apunta al hueco entre el caso de inversión (que asumió economía de automatización total) y lo que realmente corre.

Consecuencia práctica para un caso de negocio: si el número se armó suponiendo autonomía plena y la operación real enruta una parte de las decisiones a una cola humana, el CFO aprobó un juego de números y la organización vive con otro.

## Qué se delega primero

Patrón consistente en las encuestas de adopción: primero se delega trabajo de alto volumen, bien definido y con mucho texto, no decisiones de criterio.

| Tarea | Empresas que la delegan |
|---|---|
| Gestión y extracción de datos | 47 % |
| Análisis y resumen de documentos | 41 % |
| Generación de reportes | 36 % |

Fuente: Zapier 2026 (encuesta Centiment, n = 525). Nadie está delegando a quién contratar ni qué precio poner. El filtro completo de qué tarea conviene delegar está en [`../adopcion-retorno-y-fracaso-de-la-ia/index.md`](../adopcion-retorno-y-fracaso-de-la-ia/index.md).

## Chatear contra delegar

El mismo corte, visto desde la herramienta:

| | Chatear | Delegar a un agente |
|---|---|---|
| Forma de trabajo | Un mensaje por vez | Se describe un resultado |
| Los pasos | Los hace la persona | El agente planifica y ejecuta |
| La salida | Texto en la ventana | Archivos en el disco |
| El rol humano | Hacer cada paso intermedio | Revisar el plan y corregir el rumbo |

## Imágenes

- `talks/agent-fundamentals/images/s2-4-1-anatomia-del-agente.png`. Entorno, percibe, actúa y medida de desempeño como bucle cerrado.
- `talks/agent-fundamentals/images/s2-5-1-niveles-de-autonomia.png`. Los tres niveles sobre el eje control-velocidad.
- `talks/claude-cowork/images/s1-2-1-chat-vs-agente.svg`. Pedir pasos de a uno contra delegar un resultado completo.

## References

- [`../../talks/agent-fundamentals/final.md`](../../talks/agent-fundamentals/final.md). Bloque «Fundamentos» (láminas 2.1 a 2.6) y las tres preguntas de compra en la lámina de agent washing (3.5).
- [`../../talks/agent-fundamentals/research/corpus/gartner-agentic-ai-cancelaciones.web.md`](../../talks/agent-fundamentals/research/corpus/gartner-agentic-ai-cancelaciones.web.md). La taxonomía de Gartner que ordena el vocabulario: agentes cuando hacen falta decisiones, automatización para flujos rutinarios, asistentes para búsqueda simple.
- [`../../talks/intro-curso-mim/research/corpus/bain-ai-budget-returns-2026.web.md`](../../talks/intro-curso-mim/research/corpus/bain-ai-budget-returns-2026.web.md). Niveles de autonomía con sus porcentajes y la comparación entre quienes cumplieron y quienes no.
- [`../../talks/intro-curso-mim/research/corpus/zapier-agentic-ai-adoption-survey-2026.web.md`](../../talks/intro-curso-mim/research/corpus/zapier-agentic-ai-adoption-survey-2026.web.md). Human in the loop al 38 %, supervisión mínima al 20 %, tareas delegadas por tipo, con metodología completa.
- Russell y Norvig, *Artificial Intelligence: A Modern Approach*. Origen de la anatomía formal (agente, entorno, percepciones, acciones, medida de desempeño). Citado de memoria en el deck, sin edición ni página.
