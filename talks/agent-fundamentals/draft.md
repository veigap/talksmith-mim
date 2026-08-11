---
presentation: Agentes Inteligentes — Master in Management (MiM), IAE Business School, Universidad Austral
class: Clase 4 — Agent Fundamentals: adopción, historia y métricas
research: research/corpus/
description: Slides are grouped into Sections. Each Section contains one or more Slides.
presenter: Paulo Veiga, Marco Sorondo y Claudio Righetti
audience: Profesionales y estudiantes de negocios con fundamentos de programación — Master in Management (MiM). Buscan aplicar AI a problemas de gestión y comprender cómo se construyen, revisan y gobiernan herramientas de software.
duration: 2 horas
date: 2026-08-11
---

# Thesis

**Claim:** Un agente sirve o no sirve según una medida de desempeño definida antes de construirlo; sin esa medida hay una demo, no una delegación.

**Why it matters:** Las dos clases anteriores enseñaron a construir un agente. Falta la decisión de gestión que viene después: escalarlo, rediseñarlo o matarlo. Los estudios coinciden en que los proyectos fracasan por falta de métrica y de rediseño de proceso, no por limitaciones del modelo. Quien sale de esta clase con una métrica y dos umbrales escritos con número queda fuera de la estadística de cancelaciones.

**Presenter feedback:**

---

# Agenda

**Narrative arc:** La clase abre con una cifra que descoloca (el 95 % de las organizaciones sin retorno medible) y con la pregunta operativa que la ordena: el jefe de Atlas pregunta si Faro se escala al resto del equipo. Contestar eso requiere cinco piezas. Fundamentos define qué es un agente, para que la discusión tenga objeto. Adopción muestra qué le pasó a quienes ya lo intentaron y aísla la causa real del fracaso. Historia explica por qué esta vez las condiciones son distintas, y también qué sigue roto: la aritmética de las cadenas largas. Métricas convierte todo eso en cuatro números medibles y un procedimiento de una tarde. Decidir cierra con la Ficha de Decisión, el entregable que traduce la clase a una tarea real de cada alumno.

**Sections (in delivery order):**

- 1. Apertura
- 2. Fundamentos
- 3. Adopción
- 4. Historia
- 5. Métricas
- 6. Decidir

**Presenter feedback:**

---

# 1. Apertura

**Goal of this section:** Abrir con la votación que instala la cifra que sostiene toda la clase, y declarar el contrato: hoy la materia pasa de construir a evaluar.

**Presenter feedback:**

- [closed] 2026-08-11 — "Borrar antes «lo que quedo abierto»"
  Resolution: eliminada la lámina 1.1 completa (Content, Sources, Speaker notes) y archivada verbatim en Cut material. Se renumeró la sección, se reasignaron los 3 minutos entre las cuatro láminas restantes para cubrir el rango 00–15, se reescribió el goal de la sección, se sacó el ítem de Open questions sobre los placeholders del parking lot y se corrigió el callback de la lámina de cierre, que remitía a esta lámina.

---

## 1. Votación: el retorno de la IA

### Content

**Sobre unos USD 30–40 mil millones invertidos por empresas en IA generativa, ¿qué porcentaje de las organizaciones obtuvo retorno medible en el P&L?**

- **A** 60 %
- **B** 35 %
- **C** 15 %
- **D** 5 %

**Respuesta: D — 5 %.** El otro 95 % de las organizaciones no obtuvo retorno medible.

### Sources

- `corpus/clase-4-agent-fundamentals-v3.pptx.md`

### Speaker notes

5 minutos (00–05). Votación 1 de 4, y primera lámina de la clase. Crear el evento de Slido antes de arrancar.

Abrí en frío con la pregunta: sin preámbulo, sin agenda previa. No adelantes nada del contenido, porque el reveal de la lámina siguiente es el gancho de la clase entera. Sesenta segundos de reloj para votar.

Con los minutos restantes declarás las reglas de la sesión online: cámara encendida si se puede, preguntas al chat que se contestan al cierre de cada bloque, cuatro votaciones a lo largo de la clase, break de siete minutos a las 20:10 que se respeta.

Antes de arrancar: compartir pantalla diez minutos antes, cronómetro visible.

### Presenter feedback

---

## 2. La respuesta

### Content

**95 %**

de las organizaciones que invirtieron en IA generativa no obtuvo retorno medible.

La mayoría invirtió sin haber definido qué iba a medir.

MIT · Project NANDA, [The GenAI Divide: State of AI in Business 2025](https://mlq.ai/media/quarterly_decks/v0.1_State_of_AI_in_Business_2025_Report.pdf) (julio 2025)

<!-- generate-image: right | la escala del gasto contra el vacío del resultado -->

### Sources

- `corpus/clase-4-agent-fundamentals-v3.pptx.md`

### Speaker notes

3 minutos (05–08). Dejá que el número respire antes de hablar. Mostrá la distribución de la votación y la distancia con la respuesta correcta.

La metodología importa para que no suene a titular: 52 entrevistas estructuradas a organizaciones, 153 líderes senior encuestados y más de 300 iniciativas públicas analizadas. El propio reporte aclara que sus cifras son «direccionalmente correctas», basadas en entrevistas y no en reportes oficiales de las empresas.

Aclará lo que el número no dice: que la IA no sirve. La lectura que te interesa instalar es la de la segunda línea, y de ahí sale el bloque de Métricas entero.

### Presenter feedback

---

## 3. Qué se decide hoy

### Content

En las dos clases anteriores el curso construyó un agente. Esa parte ya está.

**El tema de hoy:** qué es un agente, por qué recién ahora funciona y con qué números se decide si sirve.

**Al salir, cada uno puede:**

- **Definir** en una frase qué es un agente y qué no.
- **Distinguir** un agente real de un chatbot renombrado.
- **Ponerle un número** al «anda bien», con umbral.

Estar dentro o fuera de ese 95 % no depende del modelo elegido. Depende de haber definido la medida antes de empezar.

### Sources

- `corpus/clase-4-agent-fundamentals-v3.pptx.md`

### Speaker notes

3 minutos (08–11). Es el contrato de la clase, no contenido.

Decí en voz alta las tres cosas que van a poder hacer al salir. No adelantes ninguna: nombralas y pasá.

La bisagra con las clases anteriores conviene decirla explícita: las dos primeras fueron el cómo, esta es el para qué y el cuánto. Sirve para desactivar el reclamo de que hoy no se construye nada.

### Presenter feedback

---

## 4. La pregunta del jefe de Atlas

<!-- template: concept-breakdown -->
<!-- format: editorial -->

### Content

**«Faro anda bien. ¿Lo escalamos al resto del equipo?»**

Contestarla necesita cinco cosas, y son los cinco bloques que siguen.

- **01 · Fundamentos** Qué es un agente y qué no
- **02 · Adopción** Qué les pasó a los que ya lo intentaron
- **03 · Historia** Por qué esta vez sería distinto
- **04 · Métricas** Cómo se demuestra con números
- **05 · Decidir** El framework para decir sí o no

**Lo que se llevan:** una Ficha de Decisión de una página sobre una tarea real del trabajo de cada uno. Se arma después de clase y se sube al portafolio.

### Sources

- `corpus/clase-4-agent-fundamentals-v3.pptx.md`

### Speaker notes

4 minutos (11–15). Es la única lámina de agenda de la clase, así que vale la pena recorrerla entera.

Anclá cada bloque a la pregunta del jefe de Atlas: no son cinco temas sueltos, son las cinco cosas que hacen falta para contestar esa frase.

Cerrá anunciando el entregable. Que sepan desde el minuto quince que se van con tarea, y que la tarea es sobre una tarea propia, no sobre Faro.

### Presenter feedback

---

# 2. Fundamentos

**Goal of this section:** Dar la definición operativa de agente que el resto de la clase usa como filtro, y la escala de autonomía como decisión de gestión.

**Presenter feedback:**

---

## 1. Un LLM contesta, un agente hace

### Content

La palabra «agente» está en el nombre de la materia y todavía no tiene definición en el curso.

- **El LLM** Un asesor brillante detrás de un vidrio. Sabe todo, no toca nada. Cada paso lo ejecuta una persona.
- **El agente** Un analista junior con acceso al sistema. Recibe un objetivo, decide los pasos y los ejecuta.

La diferencia no está en cuánto sabe. Está en qué puede tocar y quién decide el próximo paso.

### Sources

- `corpus/clase-4-agent-fundamentals-v3.pptx.md`

### Speaker notes

3 minutos (15–18). Esto es vocabulario, no teoría.

Si preguntan por ChatGPT, la respuesta corta es que es un LLM, y que solo en algunos modos le dieron manos.

La analogía del vidrio funciona bien con esta audiencia porque todos manejaron alguna vez a un analista junior. Usala y no la expliques de más.

### Presenter feedback

---

## 2. El test de las tres preguntas

### Content

| | LLM | Agente |
|---|---|---|
| ¿Quién decide qué hacer? | La persona | El agente |
| ¿Puede tocar algo afuera? | No | Sí |
| ¿Mira si le salió bien? | No | Sí |

Este es el filtro que usa el resto de la clase.

### Sources

- `corpus/clase-4-agent-fundamentals-v3.pptx.md`

### Speaker notes

2 minutos (18–20). Leé las tres filas y frená.

Pedí que la copien: vuelve en la lámina siguiente aplicada a cuatro casos concretos, en Agent washing convertida en preguntas para un proveedor, y en el cierre del bloque como definición.

Ninguna de las tres pregunta cuánto sabe el modelo. Ese es el punto.

### Presenter feedback

---

## 3. Qué no es un agente

### Content

Cuatro cosas que hoy se venden como agénticas. Ninguna cierra el bucle.

- **Chatbot** Responde dentro de un guion. Fuera del guion no hay nada: no actúa.
- **RPA** (automatización de tareas repetitivas en pantalla) Repite clics en una pantalla fija. No decide, y si cambia la pantalla se rompe.
- **Reglas fijas** Si pasa A, hacé B. Cada excepción pide una regla nueva.
- **LLM con plugins** Contesta y puede llamar a una herramienta, pero la secuencia la arma una persona.

Si falta una de las tres condiciones del test, es otra cosa.

### Sources

- `corpus/clase-4-agent-fundamentals-v3.pptx.md`

### Speaker notes

4 minutos (20–24). Recorré las cuatro rápido, sin detenerte en ninguna: el valor está en el contraste acumulado, no en cada caso.

RPA conviene desplegarlo bien la primera vez que aparece, porque vuelve en el bloque de historia como una de las tres olas que fracasaron.

Cerrá aplicando el test de la lámina anterior a las cuatro columnas. Es la primera vez que se usa sobre casos concretos y ahí queda claro para qué sirve.

### Presenter feedback

---

## 4. La anatomía formal

### Content

```ascii
        +---------------------------------------+
        |               ENTORNO                 |
        |   sistemas, archivos, mails, la web   |
        +---------------------------------------+
             ^                          |
             |  ACTUA                   |  PERCIBE
             |                          v
        +---------------------------------------+
        |                AGENTE                 |
        +---------------------------------------+
                          |
                          v
        +---------------------------------------+
        |        MEDIDA DE DESEMPENO            |
        |   contra que se juzga si lo hizo bien |
        +---------------------------------------+
```
<!-- ascii-note:
intent: mostrar el bucle cerrado percibir-actuar y que la medida de desempeño es la cuarta pieza, no un agregado
emphasize: el ciclo entre ENTORNO y AGENTE, y el bloque MEDIDA DE DESEMPENO abajo como pieza estructural
labels: ENTORNO, AGENTE, ACTUA, PERCIBE, MEDIDA DE DESEMPENO
-->

Sin medida de desempeño no hay agente. Hay una demo.

### Sources

- `corpus/clase-4-agent-fundamentals-v3.pptx.md`

### Speaker notes

4 minutos (24–28). Es Russell & Norvig y no hace falta nombrarlos. Sin matemática: el agente percibe su entorno, actúa sobre él y persigue una medida de desempeño.

Las cuatro piezas, una por una: entorno son los sistemas, archivos, mails y la web; percepciones es lo que puede ver antes de decidir; acciones es lo que puede tocar; medida de desempeño es cómo se sabe si sirvió.

El punto de la lámina es la cuarta pieza. La definición formal ya exige una métrica: no es un agregado de la clase, viene con el concepto. Decí la frase en voz alta.

Avisá que la pieza «acciones» vuelve en el bloque 03 y que la medida de desempeño es el bloque 04 entero.

### Presenter feedback

---

## 5. Tres niveles de autonomía

### Content

«Agente» no es un interruptor de sí o no. Es una escala.

```ascii
   NIVEL 1            NIVEL 2                 NIVEL 3
   Sugiere            Ejecuta con             Ejecuta
                      aprobacion              y avisa
     |                    |                       |
     v                    v                       v
   propone            hace la tarea y         completa y
   y otro             frena antes del         reporta
   ejecuta            paso sensible           despues
     |                    |                       |
   error caro         el default para        error reversible
   o irreversible     casi todo              y metricas en verde

   <---------------- mas control | mas velocidad ---------------->
```
<!-- ascii-note:
intent: presentar la autonomía como escala de tres posiciones y anclar el criterio de elección en el costo del error
emphasize: NIVEL 2 como default; el eje control-velocidad al pie
labels: NIVEL 1 Sugiere, NIVEL 2 Ejecuta con aprobacion, NIVEL 3 Ejecuta y avisa
-->

El nivel se elige por cuánto cuesta el error y si se puede deshacer. Es una decisión de gestión.

### Sources

- `corpus/clase-4-agent-fundamentals-v3.pptx.md`

### Speaker notes

4 minutos (28–32). La lámina tiene una sola idea: la autonomía se gradúa, y quien la gradúa es el que gestiona, no el que programa.

Preguntá al aula en qué nivel está Faro hoy. La respuesta esperada es el 2, y sirve para justificar por qué siguen en el medio del proceso.

El nivel 3 conviene presentarlo como excepción, no como meta. Nadie debería salir de acá queriendo llegar al 3.

### Presenter feedback

---

## 6. Cierre: Fundamentos

<!-- template: quote -->

### Content

**Un agente decide el paso siguiente, toca algo fuera de la conversación y mira si le salió bien. Si falta una de las tres, es otra cosa.**

<!-- generate-image: right | tres condiciones que solo cuentan juntas -->

### Sources

- `corpus/clase-4-agent-fundamentals-v3.pptx.md`

### Speaker notes

1 minuto (32–33). Leela y pasá.

Es la definición que van a repetir en el examen y en la oficina. No la parafrasees ni la expandas: cuanto más corta queda, mejor viaja.

### Presenter feedback

---

# 3. Adopción

**Goal of this section:** Mostrar que la brecha entre adopción y retorno es real, que la causa está en el proceso y la métrica, y entregar el filtro para elegir qué tarea delegar.

**Presenter feedback:**

---

## 1. Cuatro cifras, una pregunta

### Content

Cuatro estudios dicen responder la misma pregunta.

| Fuente | Adopción reportada |
|---|---|
| S&P Global / McKinsey | 31 % |
| Encuestas de proveedores | 51 % |
| Google Cloud (2026) | 70 % |
| Gartner (Q1 2026) | 80 % |

«Tener un agente en producción» puede ser un piloto con cinco usuarios o un proceso crítico sin supervisión. Los proveedores tienen incentivo a definirlo ancho.

Regla de criterio: la pregunta útil no es de dónde salió el número. Es qué contaron exactamente.

Gartner Q1 2026 · [McKinsey State of AI](https://www.mckinsey.com/capabilities/quantumblack/our-insights/the-state-of-ai) (2025–2026) · S&P Global · Google Cloud (2026)

### Sources

- `corpus/clase-4-agent-fundamentals-v3.pptx.md`

### Speaker notes

3 minutos (33–36). Abrí con el dato de contexto: la incorporación se disparó, 80 % dice tener al menos un agente en producción contra 33 % en 2024.

Esta lámina es un ejercicio de criterio, no un dato. La tabla existe para que el aula vea el rango, no para que se lleve un número. Preguntá cuál creen que es la verdadera antes de dar la lectura: alguien siempre elige la más baja por escepticismo y alguien la más alta por optimismo.

Ninguna es la verdadera y todas lo son, porque cada estudio contó algo distinto.

La regla del cierre es lo único que se llevan de acá, y sirve para cualquier informe de mercado que les crucen el resto del año.

### Presenter feedback

---

## 2. Adopción alta, retorno bajo

<!-- template: stat -->

### Content

- **95 %** de las organizaciones, sin retorno medible — MIT · [Project NANDA](https://mlq.ai/media/quarterly_decks/v0.1_State_of_AI_in_Business_2025_Report.pdf), jul 2025
- **39 %** reporta algún impacto en EBIT atribuible a IA, y la mayoría de ese grupo lo ubica por debajo del 5 % — [McKinsey, State of AI](https://www.mckinsey.com/capabilities/quantumblack/our-insights/the-state-of-ai)
- **+40 %** de los proyectos de IA agéntica se cancelará antes de fines de 2027 — [Gartner](https://www.gartner.com/en/newsroom/press-releases/2025-06-25-gartner-predicts-over-40-percent-of-agentic-ai-projects-will-be-canceled-by-end-of-2027), jun 2025

Gartner cita tres causas para las cancelaciones: costos crecientes, valor de negocio poco claro y controles de riesgo insuficientes.

Ninguna de las explicaciones que dan los estudios es «el modelo no daba».

### Sources

- `corpus/clase-4-agent-fundamentals-v3.pptx.md`

### Speaker notes

3 minutos (36–39). Tres cifras y una conclusión. No las expliques una por una: leé las tres seguidas y frená en la última línea.

El 39 % de McKinsey es el más interesante para esta audiencia porque el titular suena bien hasta que se lee la letra chica: la mayoría de los que reportan impacto lo ubican por debajo del 5 %.

El dato de Gartner es el que más incomoda a quien está por pedir presupuesto. Dejalo caer sin dramatizar. Vuelve dos veces en el bloque de Métricas, así que conviene que quede fijado acá.

Si alguien pide la muestra del 40 %: el comunicado no da ninguna. Los 3.412 casos que sí figuran son asistentes a un webinar y miden postura de inversión, no cancelaciones. No los atribuyas al pronóstico.

### Presenter feedback

---

## 3. Las cinco causas del fracaso

### Content

Cinco causas que reportan los estudios. La primera es anterior al proyecto.

- **1 · «Usemos IA», y nadie dijo para qué** El proyecto se enunció como «implementar IA en el área» en vez de «bajar de 40 a 10 horas el reporte del cierre». Si el proyecto se llama «Proyecto IA», ya arrancó mal.
- **2 · Nadie definió la métrica** Se justificó con entusiasmo, apuntado a una tarea que nadie había medido antes.
- **3 · Nadie era dueño** Sin un responsable con nombre de si funcionaba o no.
- **4 · El flujo de trabajo quedó igual** Se puso IA encima del proceso viejo en lugar de rediseñar el proceso.
- **5 · Fragilidad ante la excepción** Anda en el caso típico y se rompe en el borde, que es donde vive el trabajo real.

[MIT Project NANDA](https://mlq.ai/media/quarterly_decks/v0.1_State_of_AI_in_Business_2025_Report.pdf) (2025) · [Gartner](https://www.gartner.com/en/newsroom/press-releases/2025-06-25-gartner-predicts-over-40-percent-of-agentic-ai-projects-will-be-canceled-by-end-of-2027) (2025) · [McKinsey State of AI](https://www.mckinsey.com/capabilities/quantumblack/our-insights/the-state-of-ai) (2026)

### Sources

- `corpus/clase-4-agent-fundamentals-v3.pptx.md`

### Speaker notes

4 minutos (39–43). Cinco tarjetas. Ninguna causa es técnica y ese es el punto de la lámina.

La 1 y la 2 son la misma familia y conviene decirlo: el proyecto sin objetivo medible es el proyecto sin métrica, visto antes de arrancar. La frase del «Proyecto IA» suele arrancar risa de reconocimiento; dejala respirar.

La 5 es la que se conecta con el bloque de historia: las tres olas anteriores murieron exactamente por eso.

### Presenter feedback

---

## 4. Votación: cuántos son reales

### Content

**Gartner revisó a los miles de proveedores que hoy se presentan como agénticos. ¿Cuántos lo son en serio?**

- **A** Unos 1.300
- **B** Unos 600
- **C** Unos 130
- **D** Unos 40

**Respuesta: C — unos 130.**

### Sources

- `corpus/clase-4-agent-fundamentals-v3.pptx.md`

### Speaker notes

1,5 minutos (43–44,5). Votación 2 de 4. Sesenta segundos y no adelantes.

La correcta es C, unos 130, y se revela en la lámina siguiente. La mayoría vota A o B: el orden de magnitud es lo que sorprende.

### Presenter feedback

---

## 5. Agent washing

<!-- template: stat -->

### Content

**~130**

proveedores agénticos reales, de los miles que se anuncian como tales. El resto renombró chatbots, asistentes y RPA que ya tenía.

**Las tres preguntas que hacen caer el disfraz**

- **1** ¿Qué decide solo, sin que nadie lo apruebe?
- **2** ¿Qué pasa cuando el caso no está en el guion?
- **3** ¿Cuál es la tasa de intervención humana de un cliente real?

[Gartner, comunicado de prensa](https://www.gartner.com/en/newsroom/press-releases/2025-06-25-gartner-predicts-over-40-percent-of-agentic-ai-projects-will-be-canceled-by-end-of-2027) (junio 2025)

### Sources

- `corpus/clase-4-agent-fundamentals-v3.pptx.md`

### Speaker notes

2,5 minutos (44,5–47). Pedí que anoten las tres preguntas. Son de uso inmediato: sirven en la próxima reunión con un proveedor y no requieren saber nada técnico.

Son el test de las tres preguntas de Fundamentos, traducido a lenguaje de compra.

La tercera es la que más incomoda del otro lado del escritorio, porque obliga a mostrar un número de un cliente concreto en vez de un caso de éxito genérico. Marcá que usa una métrica que todavía no vimos, y que el bloque de Métricas la define.

### Presenter feedback

---

## 6. Qué hacen los que sí capturan

### Content

- **1 · Rediseñan el flujo de trabajo** Es el predictor más fuerte de impacto en EBIT: rediseñar el proceso en vez de adosarle IA por partes. El hallazgo más consistente de la evidencia y el más ignorado.
- **2 · Empiezan por el back-office aburrido** Los mejores retornos documentados están en soporte, revisión documental y procesos internos, lejos de las demos que se muestran al directorio.
- **3 · Eligen por la forma de la tarea** Alto volumen · criterio de éxito claro · entra y sale texto · error reversible. La industria importa menos que esas cuatro características.

[McKinsey State of AI](https://www.mckinsey.com/capabilities/quantumblack/our-insights/the-state-of-ai) · [MIT Project NANDA](https://mlq.ai/media/quarterly_decks/v0.1_State_of_AI_in_Business_2025_Report.pdf)

### Sources

- `corpus/clase-4-agent-fundamentals-v3.pptx.md`

### Speaker notes

2 minutos (47–49). Es el contrapunto de la lámina de causas de fracaso, así que conviene decirlo como tal.

La 1 es la más difícil de vender internamente porque implica tocar el proceso antes de tocar la tecnología, y eso cuesta político. Nombralo.

La 3 es la bisagra con la lámina siguiente: esas cuatro características son exactamente el filtro que viene ahora.

### Presenter feedback

---

## 7. El filtro de delegabilidad

### Content

```ascii
  +----------------------------------+-------------------------------+
  | PREGUNTA                         | SI LA RESPUESTA ES NO...      |
  +----------------------------------+-------------------------------+
  | Es de alto volumen?              | no justifica el costo         |
  | El criterio de exito es claro    | no se va a poder medir        |
  |   y verificable?                 |   y sin metrica se cancela    |
  | Entra y sale texto?              | suma integracion              |
  | El error es reversible y barato? | aprobacion humana obligatoria |
  +----------------------------------+-------------------------------+
                     |
        +------------+------------+------------------+
        v                         v                  v
  DELEGABLE YA          DELEGABLE SI SE      NO DELEGABLE
                        REDISENA EL PROCESO     TODAVIA
```
<!-- ascii-note:
intent: presentar las cuatro preguntas como filtro con tres desenlaces, no como checklist de aprobación
emphasize: los tres desenlaces al pie; la segunda pregunta (criterio de éxito) como la que decide
labels: PREGUNTA, SI LA RESPUESTA ES NO, DELEGABLE YA, DELEGABLE SI SE REDISENA EL PROCESO, NO DELEGABLE TODAVIA
-->

Cada «no» es una alerta, no un freno.

### Sources

- `corpus/clase-4-agent-fundamentals-v3.pptx.md`

### Speaker notes

3 minutos (49–52). Son cuatro preguntas para saber si una tarea se puede delegar a un agente, y es la lámina más aplicable del bloque. Pedí que piensen una tarea propia mientras la recorrés: la van a necesitar entera para la Ficha de Decisión.

La segunda pregunta es la que manda. Si no se puede escribir qué significa «bien» para esa tarea, el resto no importa: el proyecto se va a cancelar por falta de evidencia aunque el agente funcione.

El desenlace del medio es el más común y el menos escuchado. La mayoría de las tareas de esta audiencia son delegables recién después de rediseñar el proceso.

### Presenter feedback

---

## 8. Cierre: Adopción

<!-- template: quote -->

### Content

**El cuello de botella está en el proceso que nadie rediseñó y en la métrica que nadie definió. El modelo no es el problema.**

### Sources

- `corpus/clase-4-agent-fundamentals-v3.pptx.md`

### Speaker notes

1 minuto (52–53). Leela y pasá.

Es el puente al bloque de historia: si el problema no es el modelo, la pregunta obvia es qué cambió entonces para que ahora sí funcione. Ese es el bloque que sigue.

### Presenter feedback

---

# 4. Historia

**Goal of this section:** Explicar por qué las olas anteriores no escalaron, qué tres condiciones cambiaron entre 2022 y 2026, y qué sigue roto: la confiabilidad de las cadenas largas.

**Presenter feedback:**

---

## 1. Tres preguntas, no un museo

### Content

Este bloque no es historia de la computación. Son tres preguntas de negocio.

- **1 · ¿Por qué no funcionó antes?** Tres olas anteriores que prometieron lo mismo y no escalaron.
- **2 · ¿Por qué ahora sí?** Tres cerrojos que se abrieron entre 2022 y 2026.
- **3 · ¿Qué sigue sin funcionar?** Un cerrojo que sigue cerrado, y que explica por qué el humano sigue en el medio.

### Sources

- `corpus/clase-4-agent-fundamentals-v3.pptx.md`

### Speaker notes

1 minuto (53–54). Decí la frase «si en algún momento suena a museo, párenme». Es el seguro contra el reclamo de exceso de teoría, que en esta materia llega siempre en el bloque histórico.

Las tres preguntas son el mapa del bloque. Nombralas y pasá: no expliques ninguna acá.

### Presenter feedback

---

## 2. Tres olas, la misma promesa

### Content

```ascii
  AÑOS 80              AÑOS 2010            2016-2020
  Sistemas expertos    RPA                  Chatbots
  ---------------      ---------------      ---------------
  PROMETIA             PROMETIA             PROMETIA
  codificar el         automatizar el       atender al
  criterio del         clic en la           cliente sin
  experto en reglas    pantalla             gente

  NO ESCALO            NO ESCALO            NO ESCALO
  cada excepcion       se rompia al         arbol de decision
  pedia una regla      cambiar la           disfrazado de
  nueva                pantalla             conversacion
```
<!-- ascii-note:
intent: mostrar tres olas en paralelo y que las tres fallaron por la misma causa
emphasize: el paralelismo de las filas PROMETIA / NO ESCALO; que las tres columnas terminan en el mismo tipo de falla
labels: AÑOS 80 Sistemas expertos, AÑOS 2010 RPA, 2016-2020 Chatbots, PROMETIA, NO ESCALO
-->

Las tres murieron por lo mismo: frágiles ante la excepción. Y la excepción es donde vive el trabajo real.

### Sources

- `corpus/clase-4-agent-fundamentals-v3.pptx.md`

### Speaker notes

2 minutos (54–56). Recorré las tres columnas rápido: la audiencia vivió al menos dos de las tres y no necesita que se las expliques.

RPA es la que más resonancia tiene en este grupo porque muchos la tienen instalada hoy. La segunda frase de su columna es la importante: automatizaba el proceso malo tal cual estaba, que es la causa 4 de la lámina de fracasos vista desde 2010.

El remate es la línea de abajo, y es la vara para juzgar si esta vez es distinto.

### Presenter feedback

---

## 3. Cerrojo 1: planificar

### Content

Entre 2022 y 2023 el modelo pasó de completar texto a descomponer un objetivo en pasos y decidir el siguiente según el resultado del anterior.

**[AutoGPT](https://github.com/Significant-Gravitas/AutoGPT) · marzo 2023** El primer intento ruidoso: autonomía total, sin supervisión. Se volvió viral y fracasó. Se quedaba en loops, gastaba dinero y no terminaba nada.

**La lección de management, que sigue vigente:** la autonomía sin verificación no es un producto. Es una demo.

### Sources

- `corpus/clase-4-agent-fundamentals-v3.pptx.md`

### Speaker notes

2 minutos (56–58). No expliques cómo razona un modelo: la lección de esta lámina es de gestión.

AutoGPT funciona bien como anécdota porque el fracaso fue público y rápido. Quien lo vivió lo recuerda; quien no, entiende el arco igual.

La frase de cierre es la misma que ya dijiste en Fundamentos con otras palabras. Marcá la repetición: es deliberada.

### Presenter feedback

---

## 4. Qué es MCP

### Content

**MCP · [Model Context Protocol](https://modelcontextprotocol.io)**

Un estándar único para que un modelo se conecte a herramientas y a datos: mails, archivos, bases, sistemas internos.

Antes de MCP, cada conexión se programaba a medida contra cada proveedor. Con MCP, la misma conexión sirve para cualquier modelo que hable el protocolo.

Los conectores que autorizaron en el Milestone 1 de Faro son esto: cada uno es un servidor MCP.

### Sources

- `corpus/clase-4-agent-fundamentals-v3.pptx.md`

### Speaker notes

2 minutos (58–60). Es la lámina de vocabulario del bloque. La sigla se despliega y se define antes de usarla en el argumento, porque la lámina siguiente se apoya entera en ella.

La comparación útil para esta audiencia es con un estándar de conector físico: mientras cada fabricante tenía el suyo, cambiar de proveedor costaba rehacer todo el cableado.

El callback a Faro es lo que hace concreto el concepto: ya usaron MCP sin saber cómo se llamaba.

### Presenter feedback

---

## 5. Cerrojo 2: las manos

### Content

Un modelo que planifica pero no puede tocar nada es un consultor sin teléfono. Esta es la pieza «acciones» de la anatomía de Fundamentos.

```ascii
  2023          NOV 2024       MAR-MAY 2025    DIC 2025
  Tool use      Nace MCP       Lo adopta la    Deja de ser de un proveedor
  el modelo     el estandar    industria       Anthropic lo dona a la
  puede llamar  de conexion    ChatGPT,        Agentic AI Foundation
  a un sistema  entre modelos  Gemini y        (Linux Foundation),
  externo       y herramientas Microsoft       co-fundada con Block
                               Copilot         y OpenAI
                               integran MCP    ~97 M descargas al mes
                                               +10.000 servidores publicos
  --o-------------o--------------o---------------o-->
```
<!-- ascii-note:
intent: línea de tiempo de MCP desde tool use hasta estándar neutral, para sostener el argumento de lock-in
emphasize: DIC 2025, cuando deja de pertenecer a un proveedor y la fundacion queda co-fundada por tres competidores
labels: 2023 Tool use, NOV 2024 Nace MCP, MAR-MAY 2025 lo adopta la industria, DIC 2025 Agentic AI Foundation
-->

**Por qué es una decisión de compra:** cuando el protocolo de conexión es neutral, el costo de cambiar de proveedor baja. Es el mismo argumento de cualquier negociación de contrato de software.

[Anthropic dona MCP a la Agentic AI Foundation](https://www.anthropic.com/news/donating-the-model-context-protocol-and-establishing-of-the-agentic-ai-foundation) (dic 2025)

### Sources

- `corpus/clase-4-agent-fundamentals-v3.pptx.md`

### Speaker notes

2 minutos (60–62). La línea de tiempo importa por un solo hito: diciembre de 2025, cuando MCP deja de pertenecer a un proveedor. Ese es el argumento de compra. Lo demás es contexto.

El dato que más pesa no es el volumen de descargas: es que la fundación quedó co-fundada por Anthropic, Block y OpenAI. Tres competidores sosteniendo el mismo protocolo es lo que hace creíble que el costo de cambiar de proveedor baje.

La bajada práctica es una pregunta para llevarse: si el proveedor no habla MCP, lo que se compra es lock-in.

### Presenter feedback

---

## 6. Cerrojo 3: la memoria

### Content

Un agente que planifica y tiene manos, pero arranca de cero cada vez, no acumula.

- **1 · Archivos `.md`** La evidencia y los datos
- **2 · Instructions** La regla que aplica a toda tarea
- **3 · Skills** El procedimiento que se explica una vez
- **4 · Memory** La continuidad entre tareas

El `CLAUDE.md` del Milestone 3 de Faro es este cerrojo en la práctica: es lo que hace que la conversación del lunes siguiente no arranque de cero.

### Sources

- `corpus/clase-4-agent-fundamentals-v3.pptx.md`

### Speaker notes

2 minutos (62–64). Las cuatro piezas ya las vieron el martes pasado, así que esto es un repaso con etiqueta nueva: lo que hicieron a mano tiene un nombre y resuelve un problema histórico.

Los nombres van en inglés porque así los rotula la herramienta. Si alguien pregunta por qué no están traducidos, esa es la respuesta.

El callback a Faro es lo que cierra la lámina. No lo saltees: es la única prueba que tienen de que el cerrojo está abierto.

### Presenter feedback

---

## 7. Votación: 19 de cada 20

### Content

**Un agente acierta el 95 % de los pasos individuales. En una tarea de diez pasos encadenados, ¿qué porcentaje de las tareas termina bien?**

- **A** 95 %
- **B** 86 %
- **C** 74 %
- **D** 60 %

**Respuesta: D — 60 %.** 0,95 elevado a 10 da 0,60.

### Sources

- `corpus/clase-4-agent-fundamentals-v3.pptx.md`

### Speaker notes

1 minuto (64–65). Votación 3 de 4. Sesenta segundos.

La correcta es D, 60 %. Al revelar decilo en voz alta: 0,95 elevado a 10 da 0,60.

La mayoría vota A o B. Esa distancia entre la intuición y la aritmética es el punto de la lámina siguiente, así que mostrá la distribución antes de pasar.

### Presenter feedback

---

## 8. La confiabilidad se compone

### Content

```ascii
   Probabilidad de que la tarea completa salga bien
   con 95% de acierto en cada paso individual

   100 |
       |   95%
       |  +---+     86%
    80 |  |###|    +---+      77%
       |  |###|    |###|     +---+
       |  |###|    |###|     |###|      60%
    60 |  |###|    |###|     |###|     +---+
       |  |###|    |###|     |###|     |###|
    40 |  |###|    |###|     |###|     |###|
       |  |###|    |###|     |###|     |###|
    20 |  |###|    |###|     |###|     |###|
       |  |###|    |###|     |###|     |###|
     0 +--+---+----+---+-----+---+-----+---+---
         1 paso    3 pasos   5 pasos  10 pasos
```
<!-- ascii-note:
intent: grafico de barras — cuanto se aleja el exito de la tarea completa del acierto por paso a medida que crece la cadena
emphasize: la barra de 10 pasos (60%) contra la de 1 paso (95%); esa brecha es el punto de la lamina
labels: eje Y probabilidad de que la tarea completa salga bien (0-100), eje X 1 paso / 3 pasos / 5 pasos / 10 pasos, valores 95 86 77 60
-->

**Tres consecuencias de gestión**

- **Cadenas cortas** Cinco tareas de tres pasos, en vez de una de quince.
- **Puntos de control donde el error es caro** Ahí va la aprobación humana, no en todos lados.
- **Por eso el humano sigue en el medio** No es desconfianza. Es aritmética.

### Sources

- `corpus/clase-4-agent-fundamentals-v3.pptx.md`

### Speaker notes

3 minutos (65–68). Es la lámina más importante del bloque.

Decí la cuenta en voz alta otra vez: un agente que acierta 19 de cada 20 pasos falla cuatro de cada diez tareas de diez pasos. No porque el modelo sea malo, sino porque los errores se multiplican.

Las tres consecuencias son de diseño de proceso, no de tecnología, y por eso le pertenecen a esta audiencia. La tercera desactiva la frustración de quienes esperaban autonomía total: la aprobación humana tiene fundamento aritmético.

Esta lámina justifica el bloque siguiente entero. Si la cadena larga se rompe, hay que medir dónde se rompe.

### Presenter feedback

---

## 9. Automatizar o aumentar

### Content

```ascii
        AUMENTACION [   ]          AUTOMATIZACION [###]

   80 |                                          +---+ 77%
      |                                          |###|
      |                                          |###|
   60 |                                          |###|
      |                                          |###|
   40 |   +---+ 50%                              |###|
      |   |   |   +---+ 50%                      |###|
      |   |   |   |###|                          |###|
   20 |   |   |   |###|                          |###|
      |   |   |   |###|   +---+ 12%              |###|
      |   |   |   |###|   |   |                  |###|
    0 +---+---+---+---+---+---+------------------+---+---
          Uso personal (claude.ai)    Uso empresarial (API)
```
<!-- ascii-note:
intent: grafico de barras agrupadas — el uso personal se reparte parejo, el empresarial se vuelca a automatizacion
emphasize: la inversion entre los dos grupos; la barra de 75% de automatizacion empresarial contra el 24% de aumentacion
labels: series AUMENTACION y AUTOMATIZACION, categorias Uso personal (claude.ai) y Uso empresarial (API), valores 50 50 12 77
no-caption: el dibujo lleva solo ejes, barras, valores y leyenda. La bajada y la fuente las pone la lamina, no el SVG.
-->

La organización automatiza lo acotado y verificable. La persona se aumenta en lo ambiguo.

[Anthropic Economic Index](https://www.anthropic.com/economic-index) V3, septiembre 2025 (datos de agosto 2025). En el uso empresarial el 11 % restante queda sin clasificar.

### Sources

- `corpus/clase-4-agent-fundamentals-v3.pptx.md`

### Speaker notes

1 minuto (68–69). Es una lámina de ubicación. El contraste entre los dos grupos es lo único que se llevan.

Donde el criterio de éxito es verificable, la organización delega entera la tarea. Donde es ambiguo, la persona se apoya en el modelo y sigue decidiendo. Es la misma distinción de los tres niveles de autonomía de Fundamentos, medida sobre uso real.

Si aparece la pregunta por el empleo, contestá corto y anotala: no es el tema de hoy.

### Presenter feedback

---

## 10. Cierre: Historia

<!-- template: quote -->

### Content

**El modelo ganó manos, memoria y un estándar. Lo que no cambió es que la cadena larga se rompe, y por eso hay que medir.**

La anatomía de Fundamentos ya está completa. Falta la medida de desempeño, que es el bloque que sigue.

### Sources

- `corpus/clase-4-agent-fundamentals-v3.pptx.md`

### Speaker notes

1 minuto (69–70). Leela y pasá al break.

La segunda línea es el puente: la cuarta pieza de la anatomía es lo único que queda sin cubrir, y ocupa el bloque más largo de la clase.

### Presenter feedback

---

## 11. Break

<!-- template: quote -->

### Content

**7 minutos.** Volvemos a las 20:17.

Después del break, la parte más accionable de la clase: con qué números se decide si un agente sirve.

<!-- generate-image: right | la pausa antes de la parte que importa -->

### Sources

- `corpus/clase-4-agent-fundamentals-v3.pptx.md`

### Speaker notes

7 minutos (70–77). Cronómetro visible en pantalla. Se respeta: el feedback de cursadas anteriores marcó que los breaks se estiraban.

Anunciá qué viene después antes de cortar. Da una razón para volver a horario.

### Presenter feedback

---

# 5. Métricas

**Goal of this section:** Reemplazar «funciona bien» por cuatro métricas medibles, dar el procedimiento de eval de una tarde y la forma de contar los errores según cuál duele más.

**Presenter feedback:**

---

## 1. «Funciona bien» no alcanza

### Content

**«Faro anda bien. ¿Lo escalamos?»** ¿Con qué se contesta?

- «Ahorra tiempo»
- «Funciona bien»
- «Al equipo le gusta»

Ninguna de las tres es una métrica. «Funciona bien» es una opinión, y las opiniones producen ese 40 % de proyectos cancelados.

[Gartner 2025](https://www.gartner.com/en/newsroom/press-releases/2025-06-25-gartner-predicts-over-40-percent-of-agentic-ai-projects-will-be-canceled-by-end-of-2027)

### Sources

- `corpus/clase-4-agent-fundamentals-v3.pptx.md`

### Speaker notes

2 minutos (77–79). Pedí las respuestas al chat antes de mostrar las tres. Van a aparecer estas mismas o parientes cercanos, y que salgan del aula vale más que leerlas.

Es la misma pregunta del jefe de Atlas del minuto quince. Marcá el retorno: llevamos una hora y todavía no hay con qué contestarla.

No las descalifiques con dureza. Son respuestas razonables, y ese es el problema: suenan bien y no se pueden auditar.

### Presenter feedback

---

## 2. Cuatro preguntas, cuatro métricas

### Content

| La pregunta del negocio | La métrica | Cómo se mide |
|---|---|---|
| ¿Termina el trabajo? | Tasa de tareas completadas | Tareas terminadas bien ÷ tareas intentadas |
| ¿Sin intervención? | Tasa de intervención humana | Tareas que necesitaron mano humana ÷ total |
| ¿Cuánto cuesta cada resultado bueno? | Costo por tarea exitosa | Costo total ÷ tareas completadas bien |
| ¿Cuánto tarda? | Tiempo hasta el entregable | Del pedido al resultado utilizable |

**Y la quinta, la que justifica a las otras cuatro:** ¿qué indicador del negocio se movió? Horas liberadas · tiempo de ciclo · tasa de error · costo de la función.

### Sources

- `corpus/clase-4-agent-fundamentals-v3.pptx.md`

### Speaker notes

5 minutos (79–84). Es el corazón de la clase y la lámina que más despacio se recorre.

Las cuatro primeras son de operación y se miden dentro del agente. La quinta es de negocio y se mide afuera: es la única que le importa a quien firma el presupuesto, y las otras cuatro existen para explicarla.

Pedí que copien la tabla. En la Ficha de Decisión van a tener que elegir cuál de las cuatro familias manda en su tarea, y esta es la única lámina donde están las cuatro juntas.

Las dos siguientes profundizan la tercera y la segunda, que son las que más se miden mal.

### Presenter feedback

---

## 3. Costo por tarea exitosa

### Content

Los reintentos y los fracasos se esconden en el promedio.

**El reporte de los lunes de Faro**

| | |
|---|---|
| Costo total del mes | USD 40 |
| Corridas | 4 |
| Costo por corrida | USD 10 |
| Corridas que salieron mal | 1, se rehízo a mano |
| **Costo por reporte utilizable** | **USD 13,3** |

Y además consumió una hora de una persona.

La regla: el denominador son los resultados que se usaron, no los intentos que se hicieron.

### Sources

- `corpus/clase-4-agent-fundamentals-v3.pptx.md`

### Speaker notes

3 minutos (84–87). Hacé la cuenta en pantalla, despacio: 40 dividido 4 da 10, pero 40 dividido 3 da 13,3.

El 33 % de diferencia sobre un ejemplo de cuatro corridas es lo que hace la lámina. Escalado a un proceso de mil corridas mensuales, es la diferencia entre un caso de negocio que cierra y uno que no.

La hora de la persona es lo que casi nadie suma. Si la contás al costo real, el número vuelve a moverse.

### Presenter feedback

---

## 4. La trampa de la intervención

### Content

Si la intervención no baja, el trabajo no se redujo. Se reubicó. Y revisar la salida de un agente puede costar más que haber hecho la tarea.

**La pregunta de control:** ¿la persona que antes hacía la tarea hoy hace menos trabajo, o hace el mismo trabajo con otro nombre?

**Y tiene que bajar con el tiempo.** Una tasa de intervención estable a los tres meses es la señal más clara de que el proyecto hay que rediseñarlo o cancelarlo.

### Sources

- `corpus/clase-4-agent-fundamentals-v3.pptx.md`

### Speaker notes

3 minutos (87–90). La pregunta de control es lo que se llevan: sirve para auditar cualquier proyecto propio o ajeno sin mirar una sola línea de código.

El caso del trabajo reubicado es más común de lo que parece y conviene ejemplificarlo: el analista que antes redactaba ahora revisa, y si revisar le lleva lo mismo, el proyecto no ahorró nada.

Si preguntan por el umbral económico: circula en la industria una regla gruesa de que la tarea agéntica debería costar bastante menos que la alternativa humana, y suele citarse un orden del 80 % más barato. No tiene estudio detrás, así que dala como referencia. El umbral que importa lo fija el costo del error.

### Presenter feedback

---

## 5. Un eval es una planilla

### Content

**Eval:** un set fijo de casos con respuesta conocida, contra el que se corre el agente cada vez que cambia algo.

- **1 · Juntar 10 casos reales del mes pasado** De los que ya se sabe cuál era la respuesta correcta. Es trabajo ya hecho.
- **2 · Escribir qué significa «bien»** Una línea por caso. Sin eso escrito, la tarea no está lista para delegarse.
- **3 · Correr el agente sobre los 10**
- **4 · Contar** Cuántos salieron bien solos, cuántos necesitaron corrección, cuántos salieron mal.
- **5 · Repetir el mismo set en cada cambio de instrucciones** Sin el mismo punto de comparación no hay forma de saber si mejoró.

Regla de oro: el set de casos se arma **antes** de construir el agente. Armado después, se eligen los casos que el agente ya resuelve.

### Sources

- `corpus/clase-4-agent-fundamentals-v3.pptx.md`

### Speaker notes

5 minutos (90–95). Bajá la velocidad acá. Es la pieza más accionable de la clase entera y la única que pueden ejecutar el lunes sin ayuda técnica.

La palabra asusta más que la práctica, así que apoyate en la definición de arriba: es una planilla, no un proyecto técnico.

El paso 2 es el que separa las tareas delegables de las que no lo son, y remite al filtro del bloque de Adopción. Si no se puede escribir una línea diciendo qué es «bien» para ese caso, la tarea todavía no se delega.

Si preguntan por qué 10 y no 100: con 10 ya se ve si falla de forma sistemática o esporádica, que es la única distinción necesaria para decidir.

La regla de oro es la que más veces se viola. Decila última y en voz alta.

### Presenter feedback

---

## 6. Votación: qué error duele más

### Content

**Sobre la tarea repetitiva que más tiempo consume: si un agente la hiciera, ¿cuál de los dos errores saldría más caro?**

- **A** Una falsa alarma: marcó algo que no era
- **B** Que se le escape: no marcó algo que sí era
- **C** Los dos cuestan parecido
- **D** No está medido

**Acá no hay respuesta correcta.** La elección de cada uno es su umbral.

### Sources

- `corpus/clase-4-agent-fundamentals-v3.pptx.md`

### Speaker notes

1 minuto (95–96). Votación 4 de 4. Es diagnóstica, no de conocimiento: cada respuesta es válida y describe la tarea de quien vota.

Mostrá la distribución y usala para entrar a la matriz. Si D gana, mejor todavía: es el argumento de la clase entera.

La palabra «umbral» aparece acá por primera vez aplicada a una decisión personal. Marcala: la elección de cada uno es su umbral.

### Presenter feedback

---

## 7. No todos los errores cuestan igual

### Content

Cuando la tarea es decidir sí o no, el paso 4 del eval toma forma de **matriz de confusión**: las cuatro combinaciones posibles entre lo que el agente dijo y lo que era.

```ascii
                        ERA SI            ERA NO
                 +-----------------+-----------------+
        DIJO SI  |   ACERTO        |  FALSA ALARMA   |
                 |   verdadero     |  lo marco y     |
                 |   positivo      |  no era         |
                 +-----------------+-----------------+
        DIJO NO  |  SE LE ESCAPO   |   ACERTO        |
                 |  era y no lo    |   verdadero     |
                 |  marco          |   negativo      |
                 +-----------------+-----------------+
```
<!-- ascii-note:
intent: mostrar las cuatro casillas y destacar que las dos de error son cualitativamente distintas
emphasize: FALSA ALARMA y SE LE ESCAPO como las dos casillas que importan, en color de alerta; las dos ACERTO en neutro
labels: ERA SI, ERA NO, DIJO SI, DIJO NO, ACERTO, FALSA ALARMA, SE LE ESCAPO
-->

En Faro, una falsa alarma cuesta cinco minutos de revisión. Una que se escapa puede costar un reporte mal enviado. Ese desbalance define dónde va el umbral y dónde va el humano.

### Sources

- `corpus/clase-4-agent-fundamentals-v3.pptx.md`

### Speaker notes

3 minutos (96–99). Las dos casillas de error son las dos maneras de equivocarse, y cuál duele más es lo que define el umbral.

El desbalance de Faro es lo que hace concreta la idea: cinco minutos contra un reporte mal enviado no son comparables, y por eso el umbral no se pone en el medio.

Si la tarea no es de sí o no sino trabajo en varios pasos, la forma de contar es otra: bien solo, bien con corrección, mal.

Cerrá con la prueba barata que casi nadie corre: pasar el mismo caso tres veces. Un agente que acierta 8 de 10 pero distinto cada vez es más difícil de gestionar que uno que acierta 7 y siempre los mismos. La consistencia se gestiona; la suerte no.

### Presenter feedback

---

## 8. Las tres preguntas de riesgo

### Content

Van al lado de las cuatro métricas, no después.

- **1 · ¿El error es reversible?** Un borrador de mail, sí. Un pago, no. Eso define dónde va la aprobación humana: ahí, y no en todos lados.
- **2 · ¿Quién firma?** Toda salida tiene un dueño humano con nombre. Sin ese nombre, el agente está en piloto, no en producción.
- **3 · ¿Qué queda auditado?** Permisos de carpeta · conectores de solo lectura primero · revisión humana antes de compartir.

### Sources

- `corpus/clase-4-agent-fundamentals-v3.pptx.md`

### Speaker notes

1 minuto (99–100). Es el puente con la clase de seguridad y gobierno del sábado: la tercera pregunta es exactamente lo que vieron ahí.

La segunda es la que más cuesta en la práctica, porque poner un nombre convierte un experimento en una responsabilidad. Esa fricción es deseable: es el filtro que separa piloto de producción.

Las tres van a la Ficha de Decisión, así que pedí que las anoten.

### Presenter feedback

---

## 9. Cierre: Métricas

<!-- template: quote -->

### Content

**Sin nombrar la métrica y el umbral antes de construir, no hay delegación. Hay un experimento. Y los experimentos sin métrica son ese 40 % que se cancela.**

[Gartner 2025](https://www.gartner.com/en/newsroom/press-releases/2025-06-25-gartner-predicts-over-40-percent-of-agentic-ai-projects-will-be-canceled-by-end-of-2027)

### Sources

- `corpus/clase-4-agent-fundamentals-v3.pptx.md`

### Speaker notes

1 minuto (100–101). Leela y pasá.

Cierra el arco que abrió el 95 % de la primera lámina: la cifra del principio y esta frase dicen lo mismo desde los dos extremos de la clase.

### Presenter feedback

---

# 6. Decidir

**Goal of this section:** Entregar la Ficha de Decisión como instrumento de una página y declarar la rúbrica con la que se va a corregir.

**Presenter feedback:**

---

## 1. La Ficha de Decisión

### Content

Una página, seis campos. Se completa en vivo sobre Faro; cada uno la hace después de clase sobre una tarea propia.

- **1 · La tarea** Una frase: qué entra, qué sale
- **2 · Volumen y costo actual** Veces/mes × minutos = horas al mes
- **3 · La métrica principal** Cuál de las cuatro familias manda acá
- **4 · Los dos umbrales** Con qué número se escala · con qué número se mata
- **5 · Quién firma** Nombre y puesto del responsable de la salida
- **6 · Los 10 casos** De dónde salen y quién sabe la respuesta correcta

El campo 4 es el que más cuesta y el más importante. El umbral para matarlo es el que nadie escribe, y el que evita que un proyecto muerto consuma presupuesto un año entero.

### Sources

- `corpus/clase-4-agent-fundamentals-v3.pptx.md`

### Speaker notes

7 minutos (101–108). Completala en vivo sobre Faro, campo por campo, con la ficha en pantalla y escribiendo de verdad.

Bajá la velocidad en el campo 4 y escribí los dos números en pantalla. Es el único momento de la clase donde ven un umbral concreto en vez de la idea de umbral.

No pidas que la completen ahora. La consigna es que la hagan después, sobre una tarea propia, y que la suban al portafolio del grupo.

Los campos 3 y 6 remiten a láminas concretas del bloque anterior. Si alguien se pierde, mandalos ahí en vez de reexplicar.

### Presenter feedback

---

## 2. Cómo se corrige la ficha

### Content

Se entrega después de clase. Al leerla se miran exactamente estas tres cosas:

- **1** ¿El umbral está escrito con un número, o dice «que ande bien»?
- **2** ¿Los 10 casos existen de verdad, o son hipotéticos?
- **3** ¿La persona que firma tiene nombre?

La primera presencial arranca leyendo tres fichas en voz alta.

### Sources

- `corpus/clase-4-agent-fundamentals-v3.pptx.md`

### Speaker notes

4 minutos (108–112). Es la rúbrica, así que decila como tal: con esas tres preguntas se corrige, y no hay una cuarta.

Las tres son las tres cosas que los estudios señalan como causa de fracaso, convertidas en criterio de corrección. Decilo: la rúbrica no es arbitraria, sale de la evidencia del bloque de Adopción.

Avisá que la primera presencial abre leyendo tres fichas en voz alta y que puede tocarle a cualquiera. Es lo que hace que se entregue en serio.

### Presenter feedback

---

# Conclusions

## 1. Los cinco takeaways

### Content

- **1** Un agente decide el paso siguiente, toca algo y mira si le salió bien. Si falta una de las tres, es otra cosa.
- **2** El cuello de botella está en el proceso que nadie rediseñó y en la métrica que nadie definió.
- **3** El modelo ganó manos, memoria y un estándar. La cadena larga se sigue rompiendo.
- **4** «Funciona bien» no es una métrica. Tareas completadas, intervención humana, costo por tarea exitosa y tiempo, sí.
- **5** Sin métrica y umbral antes de construir, no hay delegación. Hay un experimento.

### Sources

- `corpus/clase-4-agent-fundamentals-v3.pptx.md`

### Speaker notes

4 minutos (112–116). Leé los cinco seguidos, sin comentar ninguno.

Después hacé la pausa: si alguno no quedó claro, al chat ahora. Esperá de verdad los treinta segundos. Es el único control de comprensión de la clase entera y se arruina si lo apurás.

El cierre hablado es la bisagra del curso: las dos clases anteriores enseñaron a construir un agente, esta enseñó a decidir si vale la pena.

### Presenter feedback

---

## 2. Antes de la próxima sesión

### Content

- **1 · La Ficha de Decisión, sobre una tarea propia** Una página, seis campos, los dos umbrales con número. El handout está en la plataforma. Se sube al portafolio del grupo.
- **2 · La primera presencial arranca leyendo tres fichas** En voz alta, con las tres preguntas de la rúbrica. Puede tocarle a cualquiera.
- **3 · El parking lot de hoy** Lo que quedó sin responder se contesta al inicio de la próxima clase.

**Preguntas.**

### Sources

- `corpus/clase-4-agent-fundamentals-v3.pptx.md`

### Speaker notes

4 minutos (116–120), contando las preguntas.

Leé en voz alta lo que quedó anotado sin responder antes de abrir el micrófono. Es la regla de la materia funcionando en vivo: lo que no se contesta hoy se contesta al arrancar la próxima.

Dejá el resto del tiempo para preguntas abiertas. Lo que no llegue a contestarse va al parking lot de la próxima.

### Presenter feedback

---

# Open questions

- Verificación contra fuentes primarias (2026-08-11) — se ingestaron las siete fuentes citadas y se corrigieron seis cifras: unidad del 95 % (organizaciones, no pilotos), metodología del MIT (52 entrevistas / 153 líderes / 300+ iniciativas), atribución y fecha del reporte (MIT · Project NANDA, julio 2025), la muestra que el deck original colgaba del 40 % de Gartner (el comunicado no da ninguna), la cronología de MCP (97 M de descargas y +10.000 servidores son de dic 2025, no mar 2026) y los pares del Anthropic Economic Index (50/50 personal y 12/77 empresarial, edición V3 de septiembre 2025).
- El **31 % atribuido a S&P Global / McKinsey** en la tabla de adopción de 3.1 no se pudo verificar. La edición de McKinsey capturada reporta 88 % de uso en al menos una función y cerca de un tercio en fase de escalado; ninguno da 31 %. Hay que confirmar de qué informe salió o reemplazar la fila.
- Tres capturas web (Gartner, McKinsey, GitHub) no tienen `original.html`: el fetcher directo fue rechazado y se capturaron por otra vía. Las citas son de alta confianza pero no verificables byte a byte desde el repo.

- Registro — el deck original tutea a la audiencia («Hoy no aprendés a construir»); este draft usa registro impersonal en láminas y títulos, según la regla del repo, y conserva el voseo en Speaker notes. Revertir a voseo en láminas es una pasada de grep si se prefiere el registro original.
- Estructura — la apertura (slides 1.1–1.4) quedó como sección propia, así que el render va a generarle una lámina divisora que el deck original no tiene. Confirmar si se acepta o si esas láminas pasan a otro lado.
- Numeración — las láminas de cierre se rotulan por nombre de bloque («Cierre: Fundamentos») en vez de por número, porque las secciones de Talksmith son seis y los bloques del deck original son cinco. Si se prefiere el rótulo numérico, hay que decidir qué número lleva Apertura.
- El umbral del «80 % más barato» circula sin estudio detrás. Bajó a Speaker notes de 5.4 como respuesta preparada; si aparece una fuente firme, puede volver a lámina.

# Cut material

- Slide «Lo que quedó abierto» (era 1.1, apertura). Pedido del presenter: «Borrar antes "lo que quedo abierto"». Archivo verbatim:

  > **Content** — Regla nueva de la materia: lo que queda sin responder se anota y se contesta al inicio de la clase siguiente.
  > - **Pregunta abierta 1** [completar antes de la clase]
  > - **Pregunta abierta 2** [completar antes de la clase]
  > - **Pregunta abierta 3** [completar antes de la clase]
  >
  > **Speaker notes** — 3 minutos (00–03). Es el gesto de mayor retorno de toda la clase: demuestra que el parking lot no es decorativo. Leé las tres preguntas tal como quedaron anotadas y contestá corto. Si de verdad no quedó nada abierto, decilo explícitamente y abrí el micrófono treinta segundos en vez de saltear la lámina. Antes de arrancar: compartir pantalla diez minutos antes, cronómetro visible.
  >
  > **Hints** — `<!-- template: concept-breakdown -->` · `<!-- format: list -->`

  La regla del parking lot sigue enunciada en la lámina de cierre (Conclusions 2, ítem 3), así que la materia no la pierde: solo desaparece la lámina que la abría.

- Slide «Automatizar o aumentar» (Anthropic Economic Index 2026: las empresas automatizan lo acotado y verificable, las personas se aumentan en lo ambiguo; cerca de la mitad de los puestos ya tiene al menos un cuarto de sus tareas tocadas por el modelo). Cortada del bloque Historia por presupuesto de tiempo: el bloque está fijado en 17 minutos y las ocho láminas restantes lo consumen entero. Era la lámina con vínculo más débil a la tesis y sin cifras concretas en el corpus. Se recupera si se estira el bloque o si se cambia por otra.
- Rail de los cinco bloques en cada lámina divisora — el deck original lo dibuja a mano en las slides 7, 13, 22, 33 y 43. El render de Talksmith genera sus propias divisoras, así que el rail se pierde. Se recupera con una imagen o un diagrama ASCII por divisora si se lo quiere conservar.
- Slide 6 del original repetía en pantalla las reglas de la sesión online (cámara, chat, votaciones, break). Bajaron a Speaker notes de la lámina 1.2, donde el presentador las dice en vivo.
- Línea «Si no quedó nada abierto, corresponde decirlo y abrir el micrófono treinta segundos» en 1.1 — era una indicación al presentador proyectada a la audiencia. Vive en Speaker notes.
