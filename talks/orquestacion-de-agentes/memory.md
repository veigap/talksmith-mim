# memory.md — orquestacion-de-agentes

**Current step:** 6 — Polish complete (cuarta corrida)
**Awaiting:** 2026-08-24 13:35 — "Imágenes (66 pendientes) + modo de draft (A/B/C) + nombre de clase y fecha"
**Topic:** Orquestación de Agentes — cómo se organiza, dirige y gobierna un equipo de agentes AI; Paperclip (https://paperclip.ing) es el instrumento con el que se hace
**Folder:** talks/orquestacion-de-agentes/
**Started:** 2026-08-24

---

## Talk briefing

> Respuestas verbatim del presenter al prompt libre de Step 1.

**2026-08-24 — mensaje de apertura:**
"Querio crea una presentacion nueva sobre https://paperclip.ing."

**2026-08-24 — encuadre del tema:**
"Me gustaria que le presentacion sea Orquestracion de Agentes"

**2026-08-24 — el instrumento:**
"Y la forma es en verdad usando \"https://paperclip.ing\""

**2026-08-24 — el talk track:**
"Perfecto, dado esto como porpus. La idea del talk track es hablar de introducir en forma abtracta la cordinacion y tickets como forma de governanza y audidoria + todo lo que aprendiste. Luego, introducir en particular los conceptos de paper clipping."

---

## 2026-08-24 — Step 1 (Frame)
- Status: complete
- Asks log:
  - 2026-08-24 12:48 — "¿De qué se trata esta clase? (objetivo, rol de Paperclip, ubicación en el curso, duración, demo)" → "Me gustaria que le presentacion sea Orquestracion de Agentes"
  - 2026-08-24 12:48 — "Nombre de carpeta: paperclip-agentes / paperclip-org-agentes / gobernanza-agentes-paperclip" → resuelto por el tema: orquestacion-de-agentes
  - 2026-08-24 12:48 — "Objetivo de aprendizaje, ubicación/duración, demo sí/no" → pendiente; el presenter redirigió a buscar fuentes primero
- What was decided: Tema = Orquestación de Agentes; Paperclip (https://paperclip.ing) es el instrumento con el que se hace, no el tema. Carpeta: talks/orquestacion-de-agentes/.
- Key inputs: tres mensajes verbatim del presenter (ver Talk briefing). Perfil del repo ya completo — MiM IAE, español, 2h.
- Files created/modified: talks/orquestacion-de-agentes/ (árbol completo), memory.md
- Pending open questions: objetivo de aprendizaje; duración y ubicación en el curso; demo vs. screenshots.

## 2026-08-24 — Step 2 (Collect)
- Status: complete
- Asks log:
  - 2026-08-24 13:00 — "Buscá en internet fuentes sobre orquestación de agentes y su conexión con Paperclip" (pedido del presenter) → 17 páginas capturadas en research/web/
  - 2026-08-24 13:02 — "Ingestar https://paperclip.ing/product/ y sus imágenes" (pedido del presenter) → página capturada; SIN imágenes: el sitio dibuja sus visuales en HTML/CSS, no hay bitmaps
  - 2026-08-24 13:05 — "¿De dónde salen las imágenes de producto? (Chrome del presenter / install local / redibujar como SVG)" → sin responder; se re-pregunta en Step 6 (Polish)
- What was decided: El presenter acepta las 17 capturas como corpus y fija el talk track en dos movimientos: (1) abstracto — coordinación y tickets como forma de gobernanza y auditoría, más el marco conceptual investigado; (2) particular — los conceptos de Paperclip.
- Key inputs: 4 barridos de búsqueda + 17 páginas capturadas; talk track verbatim del presenter (ver Talk briefing).
- Files created/modified: research/web/ — 17 capturas (115 archivos, 11 MB)
  - Paperclip producto (11): paperclip-home, paperclip-product, paperclip-org-chart, paperclip-tasks, paperclip-governance, paperclip-heartbeats, paperclip-budgets, paperclip-bring-your-own-agent, paperclip-security, paperclip-open-source, paperclip-extensions
  - Paperclip terceros (3): github-paperclip-repo (hand-written, 403), rywalker-paperclip-research (hand-written, reset), aienterprise-run-company-agents
  - Orquestación, marco conceptual (3): anthropic-multi-agent-research, cognition-dont-build-multi-agents (contrapunto), koreai-orchestration-patterns
- Pending open questions: origen de las imágenes de producto (no hay bitmaps en paperclip.ing) — se decide en Step 6. Duración: se asume el default del perfil, 2 horas.

## 2026-08-24 — Step 3 (Corpus)
- Status: complete
- Asks log:
  - (sin asks — paso automático)
- What was decided: 17 registros de corpus, uno por fuente. Fase 1 (texto + extracción de imágenes) completa; fase 2 (transcripción de imágenes) NO corrida.
- Key inputs: research/web/ (17 fuentes) → research/corpus/ (17 .md, 246 KB, 83 archivos con companions)
- Files created/modified: research/corpus/ — 17 registros + 5 carpetas de imágenes (66 archivos)
- Hallazgos del Librarian que condicionan el draft:
  1. Cognition vs. Anthropic de frente: Cognition descarta subagentes paralelos por principio; Anthropic mide +90,2% con esa misma forma. Variable que reconcilia: dominio (research de solo lectura vs. código que muta estado). Mejor material del corpus para la mitad abstracta.
  2. Budget caps: "overruns are impossible" (marketing ago-2026) vs. "monthly, not real-time... dentro de un heartbeat un agente todavía puede hacer llamadas caras" (abr-2026) vs. extensión "Cost Guardrails" sin shippear. La enforcement es en el borde de la tarea, no adentro de la llamada.
  3. Alcance de governance: "toda acción sensible puede parar en un gate humano" vs. el FAQ del propio Paperclip que limita governance a "lo que tus agentes pueden modificar de Paperclip". La lectura angosta es la correcta — riesgo de sobreventa nivel [blocker].
  4. "100% of your data stays on your infra" mientras el allow-list del sandbox del propio sitio muestra api.anthropic.com allow. Self-hosting protege de Paperclip, no del proveedor del modelo.
  5. Tres conteos de estrellas de GitHub (44k / 53,5k->70k / 74k+), tres fechas, dos de reconstrucciones no verificadas.
  6. Footer de paperclip-home: "(c) 2026 Paperclip Labs, Inc." — contradice la debilidad titular de Ry Walker ("sin entidad comercial", liderazgo seudónimo).
  7. Punto flaco: el area "Agent Employee Training" (evals, performance reviews de agentes) no tiene leaf page capturada. Para evaluación apoyarse en anthropic-multi-agent-research.
- Pending open questions: fase 2 de imágenes (66 pendientes; 12 valen la pena — 5 figuras Cognition, 3 Anthropic, 3 Kore.ai).

## 2026-08-24 — Step 4 (Draft)
- Status: awaiting_presenter
- Asks log:
  - 2026-08-24 13:35 — "Imágenes: procesar las 12 que importan / las 66 / saltear" -> pending
  - 2026-08-24 13:35 — "Modo de draft: A Interview / B Agent Draft / C Presenter Outline" -> pending
  - 2026-08-24 13:35 — "Nombre de clase (frontmatter class) y fecha" -> pending
- What was decided: Modo B (Agent Draft), draft escrito y despues corregido contra el punch-list del Composer (scope=full). Estructura de dos movimientos fijada por el presenter: (1) abstracto - coordinacion y el ticket como forma de gobernanza y auditoria; (2) particular - Paperclip, primero los controles del organigrama y despues la plataforma de abajo, cerrando con la auditoria critica de cuatro brechas. 60 laminas en 7 secciones mas Conclusions. 10 diagramas ASCII con ascii-note, 2 imagenes del corpus (figuras Kore.ai), 3 directivas generate-image.
  Punch-list aplicado completo (2 blockers, 10 majors, 7 minors): lamina nueva "Que es un token" (1.3) y desambiguacion de "tokenizados" -> "seudonimizados" en 3.6; atribucion `mock-up` en las seis laminas con cifras de maqueta; §5 partida en §5 Controles de Paperclip y §6 La capa de abajo, con la auditoria renumerada a §7; todos los H1 <= 25 y todos los H2 <= 40; lamina bisagra 4.1 (De elegir patron a rendir cuentas), simetrica a 1.7, por eleccion (a) del coordinador y sin mover §3; §7 aliviana 7.2/7.3 (Brecha 1 partida), 7.4 (solo FAQ + lectura correcta) y 7.6/7.7 (madurez corporativa separada de la serie de estrellas); lamina "Audit trail" eliminada a Cut material con el feed por compania fusionado en 5.10; 5.12 partida en "Que es MCP" + "Skills, Plugins y MCP"; 5.13 partida en "Que es un sandbox" + "Que protege el self-hosting"; 3.5 partida en descomposicion y gobierno; laminas nuevas "Que es un runtime" (5.2) y despliegue en linea de PII y eval; referencias colgantes de 4.5 y 5.6 redirigidas y pagadas en 5.7 y en la propia 5.6; primer bullet de 5.8 reanclado a paperclip-heartbeats (la formulacion del README 403 baja a notas); 1.1 y 1.2 intercambiadas (gancho primero); encuadre de la cita de Anthropic corregido a "define asi a un agente"; atribucion al README cortada de la lamina 5.3; relectura de los cinco eventos borrada de las notas de 5.7; figuras Kore.ai 3.1 y 3.2 ahora usan supervisor-pattern.webp y AA-network-pattern.webp del corpus, con el ASCII conservado solo en §2 donde el argumento de gramatica compartida lo justifica; fila 1 de 7.6 reescrita en forma condicional.
  Registro de prosa: espanol impersonal en lamina (regla propia de desrobotizar); terminos de producto en ingles tal como los rotula la herramienta.
- Key inputs: 17 registros de corpus (12 figuras transcriptas); config/profile.md; config/learnings.md; skill talksmith:desrobotizar mas references/reglas-propias.md; hallazgos del Librarian del Step 3; punch-list del Composer scope=full (2 blockers, 10 majors, 7 minors) y las dos decisiones de encuadre del coordinador.
- Files created/modified: draft.md (60 laminas), memory.md
- Pending open questions: precio por millon de tokens para la lamina 1.3 (no hay lista de precios en el corpus; hay que traerlo al dictado); fecha de dictado (date: TBD); re-verificar antes de dictar la fila 1 de 7.6 (liderazgo seudonimo / sin entidad comercial, unica captura fallida, ya redactada en forma condicional); dos citas atribuidas a "Brinsa" y la anecdota del fondo de cobertura no existen en el corpus, las laminas usan material capturado equivalente; dos listas incompatibles del ciclo de vida de tickets; tres listas distintas de adapters; las dos imagenes de Kore.ai son .webp y Step 6 (b) las rasteriza a PNG; 60 laminas para 2 horas dan ~2 min por lamina, con orden de recorte marcado (2.10, despues 7.9).

## 2026-08-24 — Step 6 (Polish)
- Status: complete
- Asks log:
- What was decided: final.md producido desde el draft.md congelado. polish-ascii cleanup reescribio los 10 bloques ASCII a referencias de imagen con eco ascii-source y ascii-note preservados. Consolidacion de imagenes: las dos figuras .webp de Kore.ai (3.1 y 3.2) copiadas a images/ y rasterizadas a PNG con Pillow; los 10 diagramas .svg reapuntados a sus companions .png. Auditoria de extensiones: 12 referencias, todas .png bajo images/, cero extensiones prohibidas. rescue-open no encontro bullets [open]. strip_feedback saco 60 campos H3 y 9 parrafos Presenter feedback (69 bloques).
  polish-images cleanup NO se corrio a proposito: esta sesion no tiene capacidad de generacion de imagenes, las 3 directivas generate-image volvieron unavailable y quedan sin estampar en final.md (lineas 45, 1117, 1925) para que una sesion con esa capacidad las regenere. Reescribirlas a aside: habria apuntado a tres archivos inexistentes.
  Lamina 2.7 reescrita en final.md para el diagrama redibujado: tras tres rondas de critica ciega el diagrama de secuencia UML se reemplazo por un grafo de comunicacion (4 nodos, 3 aristas, ninguna entre los dos subagentes). Se actualizaron Content, alt, eco ascii-source, ascii-note, Sources y Speaker notes; el orden de mensajes, el save plan, el loop de reentrada y las citas como pasada terminal bajaron a narracion hablada marcada como "lo que describe el paper", porque el dibujo ya no los muestra.
- Key inputs: draft.md congelado; plan.annotated.json del Diagram-Illustrator (10/10 renderizados y criticados); images/.critique/s2-7-1-secuencia-anthropic.md (historia del redibujo); skills polish-ascii y feedback-cycle.
- Files created/modified: final.md (60 laminas, 115.703 bytes), images/koreai-supervisor-pattern.{webp,png}, images/koreai-adaptive-network-pattern.{webp,png}, memory.md. draft.md NO modificado (byte-identico, 116.150 bytes).
- Pending open questions: la fuente ASCII de la lamina 2.7 en draft.md sigue siendo el diagrama de secuencia viejo mientras el render es un grafo de comunicacion; la proxima pasada de autoria tiene que reconciliarlo o Step 6 regenera desde la figura vieja (registrado tambien en Open questions de final.md). Las 3 directivas generate-image quedan sin cumplir hasta que corra una sesion con generacion de imagenes. Sigue pendiente el precio por millon de tokens de la lamina 1.3 y la re-verificacion de la fila 1 de 7.6 antes del dictado.

## 2026-08-24 — Step 5 (Review, ronda 1)
- Status: complete
- Asks log:
- What was decided: Tres bullets estampados, aplicados, cerrados y espejados a config/feedback-backlog.md; find-closed-unmirrored limpio.
  (1) "Borrar slide 5" -> lamina 1.3 "Que es un token" eliminada completa y archivada verbatim en Cut material con su bullet cerrado. Barrido: goal de la seccion 1 reescrito, laminas 1.4-1.7 renumeradas a 1.3-1.6, y cuatro referencias cruzadas actualizadas (notas de 2.8, notas de 3.6, notas de C.2 y el item de Open questions), mas la referencia a la escalera en 5.5 (1.5 -> 1.4). Mitigacion del blocker del Composer sin reintroducir lamina: la definicion de token entra como linea de lamina en 2.8, la primera que gasta el numero, con su fuente agregada; la nota de 3.6 que desambiguaba los dos sentidos de "token" se reescribio para valerse sola.
  (2) "pasar los quotes a espanol" -> 17 citas traducidas al espanol rioplatense en 16 laminas; cada original en ingles bajo a Speaker notes rotulado **Original:** con fuente y fecha; cada lamina conservo su atribucion corta visible. Nombres de producto en ingles por la regla de casa. Los dos veredictos de figura ("Almost Surely Unreliable" / "Still Unreliable") siguen en ingles en lamina porque estan renderizados dentro de los SVG de 2.2 y 2.5; donde la prosa los repite (2.4 y 2.5) se agrego glosa en espanol.
  (3) Deuda tecnica de 2.7 cerrada: el bloque ASCII pasa de diagrama de secuencia UML a grafo de comunicacion (4 nodos, 3 aristas, ninguna entre los dos subagentes, epigrafe al pie), con ascii-note reescrito que prohibe volver a la forma de secuencia y explica por que. Content, Sources y Speaker notes de 2.7 quedaron identicos a los de final.md; solo difiere el ascii-note, que es mas estricto en draft.md y se propaga en el proximo Polish.
- Key inputs: feedback verbatim del presenter via el coordinador; learnings.md (Borrar es borrar entero, El nombre del producto manda, Fuente visible en lamina); images/.critique/s2-7-1-secuencia-anthropic.md; CLI talksmith:feedback-cycle.
- Files created/modified: draft.md (59 laminas, 121.552 bytes), config/feedback-backlog.md (3 filas nuevas), memory.md. final.md NO tocado: lo regenera Polish.
- Pending open questions: el digest del bloque de 2.7 cambio, asi que Polish va a re-renderizar esa figura (esperado y correcto). Sigue pendiente el precio por millon de tokens, ahora anclado en la lamina 2.8. Sigue pendiente la re-verificacion de la fila 1 de 7.6 y la fecha de dictado. Las 3 directivas generate-image siguen sin cumplir hasta que corra una sesion con generacion de imagenes.

## 2026-08-24 — Step 5 (Review, ronda 2)
- Status: complete
- Asks log:
- What was decided: Cinco bullets estampados, aplicados, cerrados y espejados; find-closed-unmirrored limpio. Deck de 59 a 52 laminas, de 7 secciones a 6.
  (1)+(2)+(3) Reencuadre del primer movimiento: las secciones 2 (¿Conviene paralelizar?) y 3 (Formas de coordinar) se fusionaron en "2. Repartir el trabajo", 11 laminas contra 16, re-derivada como receta y no como desacuerdo. Cognition deja de ser personaje: cortadas 2.2 (veredicto) y 2.4 (par enfrentado). Tambien cortadas 2.6 (la regla del dominio pasa a la nueva 2.4 "Cuando repartir, y cuando no"), 2.7 (sin el desacuerdo duplicaba a 2.3), 2.9 (existia para motivar el hilo unico), 2.10 (reemplazada por "2.11 La receta, en cinco lineas") y 3.4 (el intercambio de la tabla pasa a ser el remate de 2.8). "Compartir el contexto no alcanza" conservada por pedido explicito y reescrita para sostenerse sin narrador. Las atribuciones a Cognition se conservan donde se usa su material.
  (4) Lamina "Radio de dano, en concreto" eliminada; los tres destinos y el deny por defecto pasaron al tercer bullet de "Que es blast radius" con etiqueta mock-up.
  (5) Lamina "Que es MCP" eliminada; antes se verifico que "Skills, Plugins y MCP" NO llevaba la definicion y se amplio ahi el bullet de MCP.
  Barrido completo: Agenda, arco narrativo, goals de las seis secciones, renumeracion de secciones 4-7 a 3-6 y 48 referencias cruzadas. Cero referencias rotas.
- Key inputs: cinco bullets verbatim del presenter via el coordinador; learnings.md (Borrar es borrar entero, Fuente visible en lamina, El nombre del producto manda); CLI talksmith:feedback-cycle.
- Files created/modified: draft.md (52 laminas, 134.9 KB), config/feedback-backlog.md (5 filas nuevas), memory.md. final.md NO tocado.
- Pending open questions: la renumeracion cambia el slide-id de los 7 diagramas ASCII vivos, asi que el proximo Polish los re-renderiza con nombre nuevo aunque su contenido no haya cambiado; tres figuras ya renderizadas (s2-2-1, s2-7-1, s2-9-1) quedan sin lamina y siguen en images/. Sigue pendiente el precio por millon de tokens (ahora anclado en la lamina 2.5), la re-verificacion de la fila 1 de 6.6 y la fecha de dictado.

## 2026-08-24 — Step 5 (Review, ronda 3)
- Status: complete
- Asks log:
- What was decided: Un bullet ("Borrar la seccion 7") estampado, aplicado, cerrado y espejado. Seccion "Promesa y evidencia" (la 7 del deck que vio el presenter, la 6 tras la fusion de la ronda 2) eliminada completa: 9 laminas mas su Goal, archivadas verbatim en Cut material. Deck de 52 a 43 laminas, de 6 secciones a 5.
  Barrido: tesis (Why it matters), arco narrativo, Agenda, goals de las secciones 4 y 5, y trece referencias que apuntaban adentro de la seccion cortada.
  Criterio para las salvedades: en vez de diferirlas a una seccion que ya no existe, se enunciaron en linea donde vive cada afirmacion. Al cuerpo de lamina subieron el alcance del runtime (4.2) y el limite del self-hosting (5.4). A notas del orador pasaron el destino del proveedor del modelo (3.6), el criterio de las tres preguntas aplicado en sala (3.8), el borde en que actua el tope de gasto (4.9) y el alcance real de Governance con la cita del FAQ (4.10). Conclusions 1 suma una quinta idea para que la mitad de Paperclip aterrice en el cierre.
- Key inputs: bullet verbatim del presenter; learnings.md (Borrar es borrar entero, Fuente visible en lamina); CLI talksmith:feedback-cycle.
- Files created/modified: draft.md (43 laminas), config/feedback-backlog.md (1 fila nueva, 9 en total para este Talk), memory.md. final.md NO tocado.
- Pending open questions: se pierden sin reemplazo el metodo de lectura critica de una pagina de producto y todo el material de madurez del proyecto (entidad comercial, estrellas de GitHub, issues abiertos). Riesgo nuevo: las salvedades sobre Paperclip viven ahora sobre todo en notas del orador, asi que dictar sin leerlas deja las promesas del sitio sin letra chica; queda como decision del presenter si alguna sube al cuerpo de su lamina. Sigue pendiente el precio por millon de tokens (lamina 2.5) y la fecha de dictado.

## 2026-08-24 — Step 6 (Polish, segunda corrida)
- Status: complete
- Asks log:
- What was decided: final.md producido desde el draft.md de 43 laminas. polish-ascii cleanup reescribio los 7 bloques ASCII vivos (7/7, 0 salteados) a referencias de imagen con eco ascii-source y ascii-note preservados. Consolidacion: las dos figuras .webp de Kore.ai copiadas a images/ y rasterizadas a PNG; los 7 diagramas .svg reapuntados a sus companions .png. Auditoria de extensiones: 9 referencias, todas .png bajo images/, cero prohibidas, todas resuelven en disco. rescue-open sin bullets. polish-images cleanup NO se corrio (sin capacidad de generacion de imagenes); las 3 directivas generate-image quedan sin estampar. polish_ascii.py gc NO se corrio.
  DEFECTO ENCONTRADO Y REPARADO: strip_feedback.py sobre-borro dentro de Cut material. Los archivos verbatim de laminas y secciones cortadas contienen subsecciones "### Presenter feedback" indentadas; el script las detecta pero su busqueda de limite no reconoce ni el "---" indentado ni el bullet de nivel 0 que sigue, asi que se comio 19 de los 20 bullets introductorios del Cut material (las descripciones de que se corto y por que) mas las entradas sueltas. Detectado al contar entradas antes y despues. Reparacion: se reconstruyo el bloque Cut material desde el draft congelado quitando solo las subsecciones de Presenter feedback archivadas, con deteccion de limite que reconoce headings indentados, "---" indentado y bullets de nivel 0. Resultado verificado contra la fuente: 20 bullets, 19 laminas archivadas, 57 campos, 0 Presenter feedback, 0 [closed].
- Key inputs: draft.md congelado (43 laminas); plan.annotated.json de di2 (7 stems verificados por el Diagram-Illustrator); skills polish-ascii y feedback-cycle.
- Files created/modified: final.md (43 laminas, 135.863 bytes), images/koreai-supervisor-pattern.{webp,png}, images/koreai-adaptive-network-pattern.{webp,png}, memory.md. draft.md NO modificado.
- Pending open questions: el bug de strip_feedback.py sobre archivos indentados vuelve a dispararse en cada Polish mientras Cut material conserve subsecciones "### Presenter feedback" archivadas; la proxima pasada de autoria deberia guardar los archivos sin ese campo (o renombrarlo en el archivo) para que Step 6 sea idempotente sin reparacion manual. Siguen pendientes las 3 directivas generate-image, el precio por millon de tokens (lamina 2.5) y la fecha de dictado.

## 2026-08-24 — Step 6 (Polish, tercera corrida)
- Status: complete
- Asks log:
- What was decided: final.md reproducido desde el draft.md congelado de 43 laminas (accion 0 ya hecha; final.md verificado byte-identico al draft antes de empezar). polish-ascii cleanup reescribio los 7 bloques ASCII vivos (7/7, 0 salteados) a referencias de imagen con eco ascii-source y ascii-note preservados; los 3 bloques ASCII archivados dentro de Cut material quedan indentados y por eso nunca entran al plan, que es lo correcto. Consolidacion: las dos figuras .webp de Kore.ai reapuntadas a sus companions images/koreai-*.png (ya consolidados en la corrida anterior, verificados pixel a pixel contra el .webp: mismo tamano, delta maximo 0); los 7 diagramas .svg reapuntados a sus companions .png. Auditoria de extensiones: 9 referencias, todas .png bajo images/, cero prohibidas, las 9 resuelven en disco. rescue-open: 0 bullets [open]. polish-images cleanup NO se corrio (sin capacidad de generacion de imagenes en esta sesion); las 3 directivas generate-image quedan sin estampar, sin aside ni generate-source. polish_ascii.py gc NO se corrio: los 9 tripletes huerfanos de la numeracion vieja siguen en disco intactos.
  DEFECTO CONOCIDO, REPRODUCIDO Y REPARADO POR TERCERA VEZ: strip_feedback.py volvio a sobre-borrar dentro de Cut material. Causa exacta en el codigo: _H3_FEEDBACK y _HEADING toleran hasta 3 espacios de indentacion, asi que los archivos indentados matchean, pero _HR es "^-{3,}\s*$" sin tolerancia de indentacion, de modo que un "---" indentado nunca corta el barrido y tampoco lo corta el desindentado a un bullet de nivel 0. Medido: los bullets de nivel 0 del Cut material cayeron de 20 a 1 y los "---" indentados de 9 a 0 (54 lineas perdidas). Open questions no fue afectado (15 bullets, identico). Reparacion: se reconstruyo Cut material desde el draft congelado quitando solo las subsecciones de Presenter feedback archivadas, con deteccion de limite que reconoce heading a cualquier indentacion, "---" a cualquier indentacion, bullet de nivel 0 y desindentado a columna 0. Verificado con diff estricto contra la fuente: se quitaron exactamente 24 lineas (19 "### Presenter feedback" + 1 "**Presenter feedback:**" + los 2 bullets [closed] archivados con sus 2 lineas Resolution), cero inserciones y cero borrados adicionales. Censo restaurado: 20 bullets de nivel 0, 19 laminas archivadas, 1 seccion archivada, 9 "---" indentados, 19+19+19 campos Content/Sources/Speaker notes, 0 Presenter feedback.
- Key inputs: draft.md congelado (43 laminas, 142.818 bytes); plan.annotated.json del Diagram-Illustrator (7 bloques, los 7 "unchanged" contra los renders estampados en disco, 0 renderizados, 0 sin resolver); skills polish-ascii y feedback-cycle; images/koreai-*.{webp,png} de la corrida anterior.
- Files created/modified: final.md (43 laminas, 135.518 bytes). memory.md. draft.md NO modificado (byte-identico). images/ sin altas ni bajas (55 archivos, igual que al empezar).
- Pending open questions: el bug de strip_feedback.py sobre archivos indentados se disparo de nuevo y se seguira disparando en cada Polish mientras Cut material conserve subsecciones "### Presenter feedback" archivadas; la reparacion manual ya va tres corridas, asi que conviene arreglarlo en la fuente (hacer _HR tolerante a indentacion y cortar el barrido H3 ante un desindentado) o guardar los archivos verbatim sin ese campo. Siguen pendientes las 3 directivas generate-image (lineas 43, 885 y 1419) hasta que corra una sesion con generacion de imagenes; los 9 tripletes huerfanos en images/ esperan una pasada de gc cuando se confirme que la numeracion vieja no vuelve; y siguen sin cerrar el precio por millon de tokens (lamina 2.5) y la fecha de dictado.

## 2026-08-24 — Step 5 (Review, ronda 4)
- Status: complete
- Asks log:
- What was decided: Un bullet, sobre la lamina 4.5 "Missions y linaje de objetivos", estampado, aplicado, cerrado y espejado. El presenter leyo la linea "El trabajo huerfano, el que no sirve a ningun objetivo, queda marcado." y dijo que le parecia mas material de subtitulo. Consultado que hacer con la linea que ocupaba ese slot, eligio reemplazar y borrar.
  Aplicado: la linea del trabajo huerfano sube a primera linea de prosa del Content, arriba del bloque ASCII, que es el slot que el render toma como lead/subtitulo de la lamina. La linea que estaba ahi, "Cada tarea remite a la mision de la compania por una cadena de cuatro niveles.", se elimino por decision explicita del presenter (redundante con el diagrama, que ya muestra los cuatro niveles con sus rotulos). No se movio a notas ni se convirtio en tarjeta.
  Decision de archivo: por pedido explicito ("no preservarla en prosa viva") y para no alterar el censo de Cut material que sirve de linea base a la reparacion de Step 6, la frase borrada NO se archivo como bullet nuevo en Cut material; queda registrada verbatim en la Resolution del bullet de draft.md y en la fila del backlog, que es donde se puede recuperar. Cut material sigue en 20 bullets de nivel 0.
  Sin cambios numericos: la lamina no lleva cifras, y ni el ASCII, ni su ascii-note, ni la atribucion `Paperclip, ago-2026 · mock-up`, ni Sources ni Speaker notes se tocaron. Sin prosa nueva de autor: la linea promovida es texto ya aprobado, movido tal cual, asi que no hubo superficie nueva para el estandar anti-slop.
- Key inputs: bullet verbatim del presenter sobre draft.md:1066; decision del presenter (reemplazar y borrar); CLI talksmith:feedback-cycle (find_open_notes, stamp, close, mirror-row, find-closed-unmirrored).
- Files created/modified: draft.md (43 laminas, 143.588 bytes), config/feedback-backlog.md (1 fila nueva, 10 en total para este Talk; tags slide-content, layout, redundancy, cut), memory.md. final.md NO tocado en este paso.
- Pending open questions: ninguna nueva. Siguen abiertas las 15 de Open questions, mas el precio por millon de tokens (lamina 2.5) y la fecha de dictado.

## 2026-08-24 — Step 6 (Polish, cuarta corrida)
- Status: complete
- Asks log:
- What was decided: final.md reproducido desde el draft.md de 43 laminas que salio de la ronda 4. Accion 0: cp draft.md final.md. polish-ascii scan devolvio los mismos 7 bloques con los mismos slide_id (s2-2-1, s2-3-1, s3-4-1, s4-4-1, s4-5-1, s4-10-1, sc-2-1); se verifico bloque por bloque que el payload ASCII sigue siendo identico al sidecar .ascii en disco y que existen .svg y .png para los 7, asi que no se llamo al Diagram-Illustrator ni se redibujo nada. El plan se rearmo con scan + annotate-renders sobre el mapa de renders de la corrida anterior. cleanup reescribio 7/7 fences, 0 salteados. Consolidacion: las dos .webp de Kore.ai reapuntadas a images/koreai-*.png y los 7 diagramas .svg a sus companions .png. Auditoria de extensiones: 9 referencias, todas .png bajo images/, cero prohibidas, las 9 resuelven en disco. rescue-open: 0 bullets [open]. polish-images cleanup NO se corrio (sin capacidad de generacion de imagenes); las 3 directivas generate-image (lineas 43, 885 y 1417 de final.md) quedan sin estampar. polish_ascii.py gc NO se corrio: los 9 tripletes huerfanos de la numeracion vieja siguen en disco (images/ sigue en 55 archivos).
  DEFECTO CONOCIDO, REPRODUCIDO Y REPARADO POR CUARTA VEZ: strip_feedback.py 0.84.1 sigue con _HR = "^-{3,}\s*$" sin tolerancia de indentacion (linea 36), mientras _HEADING y _H3_FEEDBACK si toleran indentacion, asi que dentro de Cut material el barrido de una subseccion "### Presenter feedback" archivada nunca corta ante el "---" indentado ni ante el desindentado a bullet de nivel 0, y se lleva puesto el registro archivado que sigue. Medido con censo antes/despues: bullets de nivel 0 de 20 a 1, "---" indentados de 9 a 0, lineas de Cut material de 666 a 572, survivor_sha1 distinto. Open questions no fue afectado (15 bullets). Reparacion: Cut material reconstruido desde el draft.md congelado quitando solo las 20 subsecciones de Presenter feedback archivadas (19 "### Presenter feedback" + 1 "**Presenter feedback:**"), con deteccion de limite que reconoce heading a cualquier indentacion, "---" a cualquier indentacion, bullet de nivel 0 y desindentado a columna 0. Censo restaurado exactamente a la linea base: 20 bullets de nivel 0, 9 "---" indentados, 19 laminas archivadas, 1 seccion archivada, 19+19+19 campos Content/Sources/Speaker notes, 0 Presenter feedback, 0 [closed]; survivor_sha1 5cb912ef100844b552381b5d27c550af3f5da695, identico al de la tercera corrida.
- Key inputs: draft.md congelado (43 laminas, 143.588 bytes); mapa de renders de la tercera corrida (7 stems); skills polish-ascii y feedback-cycle; scripts de censo y reparacion de la tercera corrida.
- Files created/modified: final.md (43 laminas, 135.435 bytes, 9 referencias de imagen). memory.md. draft.md NO modificado. images/ sin altas ni bajas (55 archivos).
- Pending open questions: el bug de strip_feedback.py no esta arreglado en 0.84.1 y se va a seguir disparando en cada Polish mientras Cut material conserve subsecciones "### Presenter feedback" archivadas; van cuatro reparaciones manuales, asi que el arreglo de fondo (hacer _HR tolerante a indentacion y cortar el barrido H3 ante un desindentado) o guardar los archivos verbatim sin ese campo ya deberia entrar como learning. Siguen pendientes las 3 directivas generate-image hasta que corra una sesion con generacion de imagenes; los 9 tripletes huerfanos en images/ esperan una pasada de gc; y siguen sin cerrar el precio por millon de tokens (lamina 2.5) y la fecha de dictado.
