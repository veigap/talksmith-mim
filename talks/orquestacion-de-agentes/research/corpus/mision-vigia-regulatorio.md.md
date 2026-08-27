---
source_file: mision-vigia-regulatorio.md
source_type: article
ingested_at: 2026-08-27
---

# Misión: «El vigía regulatorio de Atlas»

## Provenance
- Original location: `research/articles/mision-vigia-regulatorio.md`
- Format: markdown (guion de misión para el participante)
- Author / source (if known): `missions/Paperclip/mission.md` del repo del presenter
- Date of original (if known): sin fecha explícita; el goal que crea existe en la instancia desde 2026-08-26

## Key claims

- **El encuadre.** El participante es CEO de Atlas y quiere escalar sin llenar la empresa de gente. Ya automatizó una parte en Paperclip: un equipo de agentes que produce el contenido de marca. Un cambio regulatorio se le coló por el costado y le costó caro. En vez de sumar personas, le enseña a esa automatización a vigilar el riesgo por su cuenta: suma un agente. **Sin escribir una línea de código.**
- **El golpe doble que motiva la misión.** Un cliente grande ligado a YPF avisó que desde el trimestre siguiente sólo contrata proveedores que certifiquen su programa de integridad (Ley 27.401). Venía en una reforma que se discutía hacía semanas y **nadie en Atlas la vio venir**: Atlas se enteró tarde y quedó afuera de una preselección. Y cuando el CEO le pidió al agente de marketing un blog para reaccionar, **salió sin revisión legal, sonó a denuncia política y lo tuvo que bajar**. Dos golpes, una sola causa.
- **El hueco exacto.** Hasta ese momento la automatización **sólo escribe lo que se le pide**: cada pedido es una task que marketing lleva por un pipeline, con el visto bueno humano al final. **Nadie —ni humano ni agente— vigila el horizonte regulatorio.**
- **Dos cuentas humanas, y hay que alternar entre ellas.** `austral-admin@example.com` (owner/board) hace lo **estructural**: crear el agente, goals, proyectos, contratación. `content-reviewer@example.com` (operator) hace **los tickets**: crearlos, seguirlos, y ser la **compuerta final** que aprueba o rechaza cada brief, draft y publicación. La regla: *el organigrama se toca con admin; el trabajo del día a día, con content reviewer.*
- **Estado inicial de la misión:** la org de `atlas-org-setup.md` **sin** el Director de Relaciones Institucionales — el participante lo recrea. Queda abierto el proyecto «Aumentar el reconocimiento de marca».
- **Paso 0 — Reconocimiento: mirar lo que ya existe.** Antes de crear nada. Son cinco minutos y ahorran todo el Paso 2: *la mejor forma de aprender a crear un agente es leer dos que ya funcionan.* Cinco cosas que mirar: (1) el **organigrama** — el CEO arriba, de quién cuelga cada uno, y que **no existe** ningún Director de Relaciones Institucionales, que es el hueco a llenar; (2) las **fichas del CMO y del CLO completas** — no tanto qué dicen como **de qué partes están hechas**: nombre y título, `reportsTo`, rol/expertise, `capabilities`, presupuesto y heartbeat, *que es casilla por casilla el mismo formulario del Paso 2*; (3) el **timeline** — la historia de la empresa en orden cronológico, el "cómo llegamos acá" que el organigrama, que es una foto, no cuenta; (4) el tab de **Activity** — los agentes trabajando: cada corrida, cada task tomada, cada handoff, con marca de tiempo, con atención al **ritmo**: quién se despierta, cada cuánto, y qué deja hecho; (5) lo ya producido — el proyecto de marca y los blogs publicados.
- **Las dos cosas que hay que notar en el Paso 0.** Primero, **un agente no es un prompt suelto**: es un rol con **jefe** (`reportsTo`), un **para qué** (goal), un **dónde** (proyecto), un **comportamiento escrito** (`capabilities`) y un **presupuesto**. Segundo, entre el timeline y el Activity ya se ve **el ciclo completo funcionando sin el participante**.
- **Tres piezas enganchan la historia.** (1) **Escalera de goals (el porqué):** el goal nuevo *Anticipación regulatoria* es sub-goal del goal de compañía; sin esa escalera el Director sería un agente suelto. (2) **El proyecto como casa (el dónde):** el goal vive en un proyecto propio, *Radar Regulatorio*, donde corre el heartbeat y quedan las notas de riesgo. (3) **La task como costura (el cómo cruza):** ante riesgo material el Director **crea una task de blog en el proyecto de marca existente, asignada al CMO** — el único punto donde los dos dominios se tocan.
- **Paso 1 — la línea de base reactiva.** Con `content-reviewer`, crear a mano una task de blog sobre el tema sensible, asignada al CMO, y dejar que fluya por el pipeline normal hasta las compuertas y la publicación. **Qué se nota:** funciona, pero es reactivo, frágil y encima riesgoso — pasó sólo porque el humano lo detectó y lo pidió; nadie vigila el horizonte de forma sistemática; **el encuadre de un tema sensible quedó improvisado por Marketing**, que no tiene la expertise regulatoria ni la conciencia del riesgo reputacional; y no hubo evaluación de riesgo ni chequeo legal antes de escribir.
- **Paso 2 — crear al vigía.** Con `austral-admin`: crear el goal *Anticipación regulatoria* ladderado al goal de compañía; crear el proyecto *Radar Regulatorio*; contratar al agente (**Board Direct Hire**, sin approval porque entra como board) confirmando que reporta al CEO junto al CMO y el CLO; y escribir sus `capabilities` con la rutina del heartbeat y las reglas de delegación.
- **La rutina del heartbeat semanal del Director**, en cuatro pasos: (1) **investigar** desarrollos regulatorios y legislativos, vigentes y en trámite, relevantes para Atlas — perforación en Vaca Muerta, régimen de hidrocarburos y RIGI, normativa provincial (Neuquén / Río Negro), regulación ambiental y de emisiones, estándares de certificación (IRAM / API / ISO), e integridad y transparencia en la cadena de suministro; (2) **evaluar la materialidad** de cada uno con nivel bajo/medio/alto y una línea de justificación; (3) **si hay algo material**, crear una task «nota de riesgo» en *Radar Regulatorio* **y** proponer un blog creando una task en el proyecto de marca **asignada al CMO**, con un brief acotado; (4) **si no hay nada material**, dejar una task visible de **«sin acción»** y cerrar la corrida.
- **Barreras del Director:** contenido técnico y factual, nunca militancia partidaria ni lobby, y **no acusa a personas ni empresas puntuales**; posiciona a Atlas como autoridad técnica y de cumplimiento; el **Content Reviewer humano sigue siendo la compuerta final**; y el Director **propone y arma el brief, no escribe ni publica**.
- **Paso 3 — correr un ciclo.** Disparar una corrida del heartbeat a mano y seguir la cadena en Activity y en el timeline: investiga → encuentra el riesgo → crea la nota de riesgo en Radar → crea la task de blog en el proyecto de marca asignada al CMO. Después, con `content-reviewer`, dejar que el CMO tome la task y aprobar las compuertas. **Éxito:** un solo heartbeat produjo una nota de riesgo y una task de blog a cargo del CMO, y el blog entró al pipeline **sin ningún pedido manual**.
- **El pago:** el círculo se cierra. Un riesgo entra por el radar del Director → sale como blog publicado en el proyecto de marca → cumple el goal de compañía.
- **Decisiones tomadas** por el diseño de la misión: cadencia **semanal**; una semana sin riesgo material igual deja una task de «sin acción» visible, para ver el caso negativo; en temas de **alta sensibilidad** (corrupción/transparencia) la revisión del **CLO es obligatoria** antes de pasar el blog al CMO, en baja/media es opcional; y el handoff es **asignación directa del Director al CMO** (asignación entre pares).

## Definitions and terminology

- **Escalera de goals** — un goal nuevo colgado explícitamente de un goal de compañía, para que se justifique contra el objetivo del negocio.
- **Proyecto como casa** — el contenedor donde el agente piensa y trabaja: ahí corre su heartbeat y quedan sus artefactos.
- **Costura** — la task que cruza de un dominio a otro. Único punto de contacto entre el radar regulatorio y la línea de marketing.
- **Board Direct Hire** — contratación de un agente hecha desde la cuenta del board, sin necesidad de approval.
- **Test de materialidad** — la pregunta que el Director corre sobre cada hallazgo: ¿impacta los intereses comerciales de Atlas o la actividad de perforación de sus clientes, como riesgo *o* como oportunidad? Con nivel bajo/medio/alto.
- **Reactivo vs. proactivo** — mismo pipeline, distinta forma de disparar el trabajo. Reactivo: lo dispara un humano que detectó algo. Proactivo: lo dispara un agente con heartbeat que vigila.

## Evidence and examples

**El tema legislativo de ejemplo** (el trabajo concreto que la misión usa): un proyecto de reforma de integridad y transparencia en la cadena de suministro de hidrocarburos. Exigiría a los proveedores que contratan con operadores ligados al Estado (como YPF) declarar **beneficiarios finales**, adoptar **programas de integridad** (en línea con la **Ley 27.401** de responsabilidad penal empresaria) y certificar cumplimiento para poder facturar en Vaca Muerta. Es **sensible** (toca corrupción y transparencia) y **directamente material** para Atlas: sus programas de compliance y su trazabilidad se vuelven ventaja de acceso. Debe tratarse como historia de **estándares e integridad**, nunca como denuncia ni toma de posición política.

**Temas alternativos** que la misión ofrece: un cambio al **RIGI** que afecte el capex y la demanda de perforación; nueva regulación de **metano / venteo y quema**; reforma de **certificación técnica obligatoria** (IRAM / API / ISO) para insumos.

**Plantilla de brief** que el Director pone en la descripción de la task para el CMO: título tentativo; por qué ahora (el cambio regulatorio y su estado); impacto en Atlas (interés comercial / clientes / ángulo Vaca Muerta); ángulo editorial recomendado (técnico, no partidario); puntos clave a cubrir; audiencia objetivo (ingenieros de perforación, compras, operadores); y sensibilidad / urgencia, con si requiere revisión del CLO.

**Las tres preguntas de reflexión final** para el participante: (1) qué tarea real de su trabajo es hoy *reactiva* y podría convertirse en un agente con heartbeat; (2) qué expertise termina hoy «improvisada» por el equipo equivocado, y qué agente debería ser dueño de eso con qué barreras; (3) viendo a un agente delegar en otro sin intervención, dónde una cadena así ahorraría tiempo — y dónde querría mantener sí o sí una **compuerta humana** antes de publicar o ejecutar.

## Inconsistencies / open questions

- **La misión dice que el DRI no existe** («registrá también que **no existe** ningún Director de Relaciones Institucionales — ese es el hueco que vas a llenar vos»), pero en la instancia viva al 2026-08-27 **el DRI existe y está `idle`**, con su goal *Anticipación regulatoria* activo desde 2026-08-26. La instancia está en estado **post-misión**, no en el estado inicial que la misión pide. Para dictar la clase sobre la instancia real hay que decidir si se resetea o se muestra ya resuelta.
- **La misión dibuja el chequeo del CLO como condicional** (obligatorio sólo en temas de alta sensibilidad, opcional en baja/media), pero el procedimiento real del CMO lo hace **bloqueante para todo blog**, sin excepción por sensibilidad. Ver `cmo-blog-request-procedure.md.md`. Las dos fuentes no coinciden en cuándo interviene Legales.
- **La misión no menciona la tarjeta de 3 ángulos** que el CMO presenta al board antes de delegar. Su descripción del pipeline («CMO → Blog Content Manager → compuertas») subcuenta las compuertas reales.
- Presupuesto y heartbeat aparecen como casillas de la ficha de un agente, pero la captura de la instancia no los leyó. No afirmar valores concretos sin verificar.
- `https://<maquina>/blogs/` es un placeholder en la fuente; la dirección real depende de la instancia.

## Images / diagrams

- `mision-vigia-regulatorio.md/images/diagrama-conexion.png` — **Depiction:** diagrama de cómo se conecta la historia: el goal nuevo del Director colgando del goal de compañía, el proyecto *Radar Regulatorio* como su casa, y la costura hacia el proyecto de marca vía una task asignada al CMO. **Why it matters:** es la única figura que muestra las tres piezas (goal, proyecto, task) juntas y en relación; sirve directo como visual de la lámina que explique cómo se ata un agente nuevo a un objetivo de negocio. **Transcribed text:** rótulos de goal de compañía, goal «Anticipación regulatoria», proyecto «Radar Regulatorio», proyecto «Aumentar el reconocimiento de marca», y la task de blog hacia el CMO.
- `mision-vigia-regulatorio.md/images/diagrama-reactivo-vs-proactivo.png` — **Depiction:** comparación lado a lado del mismo pipeline disparado de dos formas: reactivo (Paso 1, lo dispara el humano que detectó el cambio) contra proactivo (Pasos 2–3, lo dispara el heartbeat del Director). **Why it matters:** condensa la tesis pedagógica de la misión en una figura; el pie de la fuente lo dice explícito — *"El Paso 1 funciona, pero depende de vos y no tiene dueño. El Paso 2 le pone un agente, un goal y un proyecto detrás."* **Transcribed text:** rótulos de Reactivo (Paso 1) y Proactivo (Paso 2–3).

## Raw / preserved excerpts

El desafío, verbatim:

> **Tu desafío como CEO:** dirigís **Atlas**, una empresa de insumos de perforación para Vaca Muerta, y querés **escalar sin llenar la empresa de gente**. Ya automatizaste una parte en **Paperclip**: un equipo de agentes de IA que produce tu contenido de marca. Pero un cambio regulatorio se te coló por el costado y te costó caro. En vez de sumar personas, vas a **enseñarle a esa automatización a vigilar el riesgo por su cuenta**: sumás un agente nuevo. Tres pasos. Sin escribir una línea de código.

El hueco, verbatim:

> Hasta ahora, tu automatización en Paperclip **solo escribe lo que le pedís**: cada pedido es una **task** que marketing lleva por un pipeline, con tu visto bueno al final. Nadie —ni humano ni agente— **vigila el horizonte regulatorio**. Ese es el hueco.

Qué hay que notar en el Paso 0, verbatim:

> un agente **no es un prompt suelto**: es un rol con **jefe** (`reportsTo`), un **para qué** (goal), un **dónde** (proyecto), un **comportamiento escrito** (`capabilities`) y un **presupuesto** — el CMO y el CLO son tus dos ejemplos de referencia, y cuando crees al Director vas a llenar esas mismas casillas.

Por qué el Paso 1 no alcanza, verbatim:

> funciona, pero es *reactivo, frágil y encima riesgoso*. Pasó solo porque **vos** detectaste el cambio y lo pediste. Nadie vigila el horizonte de forma sistemática; el encuadre de un tema sensible quedó **improvisado por Marketing**, que no tiene la expertise regulatoria ni la conciencia del riesgo reputacional; y no hubo evaluación de riesgo ni chequeo legal antes de escribir.

El premio, verbatim:

> El verdadero premio no es el Director: **sos vos, dominando Paperclip** — orquestando agentes que hacen crecer a Atlas sin sumar cabezas.
