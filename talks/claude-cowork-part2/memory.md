# memory.md — cowork-part2

**Current step:** 8 — Learnings complete
**Topic:** Profundización de Cowork e introducción a Claude Code.
**Folder:** talks/cowork-part2/
**Started:** 2026-08-03

---

## Talk briefing

El objetico es profundizar cowork y una introduccion a Clade Code. Los 3 pilares de cowork que extienden lo que se presento en co-work y chat. Los temas a tocar es Artifacts, Conocimiento: Memoria vs Instructions vs Files , Uso de Plugins + un quiz al principio para confirmar revisar lo aprendido. Antes de empezar, mostrame en el prompt que entendiste.

---

## 2026-08-03 — Step 1 (Frame)
- Status: complete
- Asks log:
  - 2026-08-03 11:53 — "¿Qué querés que cubra esta continuación? Contame objetivo, ideas centrales, casos o ejercicios que querés sumar, y cualquier cierre que tengas en mente." → "El objetico es profundizar cowork y una introduccion a Clade Code. Los 3 pilares de cowork que extienden lo que se presento en co-work y chat. Los temas a tocar es Artifacts, Conocimiento: Memoria vs Instructions vs Files , Uso de Plugins + un quiz al principio para confirmar revisar lo aprendido. Antes de empezar, mostrame en el prompt que entendiste."
  - 2026-08-03 11:54 — "¿Cuál carpeta elegís?" → "cowork-part2"
- What was decided: Nueva clase como continuación de Cowork y chat; se creó la carpeta `cowork-part2`.
- Key inputs: Orden confirmado: review inicial; profundización en los tres pilares de Cowork (Artifacts, conocimiento y plugins); introducción a Claude Code.
- Files created/modified: `talks/cowork-part2/memory.md`; estructura de `research/`, `images/` y `output/`.
- Pending open questions: Materiales adicionales y alcance específico de la introducción a Claude Code.

## 2026-08-03 — Step 2 (Collect)
- Status: complete
- Asks log:
  - 2026-08-03 11:54 — "¿Cómo querés aportar el material de referencia para esta clase?" → "Listo. Ahi subi el contenido del LLM. El mismo tiene una disertacion de que deberia contener a alto nivel."
- What was decided: Usar el contenido del LLM subido como fuente principal de la clase.
- Key inputs: Archivo `research/llm-chats/chat-export-2026-08-03.zip`.
- Files created/modified: `talks/cowork-part2/research/llm-chats/chat-export-2026-08-03.zip`.
- Pending open questions: Confirmar si también se integrarán explícitamente las presentaciones previas como fuentes.

## 2026-08-03 — Step 3 (Corpus)
- Status: complete
- Asks log:
  - 2026-08-03 11:57 — "¿Confirmás que avancemos al armado del borrador?" → "si, avancemos en borrado."
- What was decided: Se estructuró la conversación de planificación como fuente canónica para el borrador.
- Key inputs: Una exportación de LLM con la secuencia, los conceptos, ejemplos y correcciones para la clase.
- Files created/modified: `talks/cowork-part2/research/corpus/chat-export-2026-08-03.zip.md`; `talks/cowork-part2/research/corpus/chat-export-2026-08-03.zip/images/`.
- Pending open questions: Verificar contra documentación oficial cualquier afirmación cambiante sobre funcionalidades de producto antes de fijarla en las diapositivas.

## 2026-08-03 — Step 4 (Draft)
- Status: awaiting_presenter
- Asks log:
  - 2026-08-03 11:58 — "¿Cómo querés llamar a esta clase?" → "2. Cowork: Artifacts, conocimiento y extensiones"
  - 2026-08-03 12:00 — "¿Cuándo se presenta esta clase?" → "Seria Aug 4, 2026"
  - 2026-08-03 12:02 — "¿Qué modo preferís para construir el borrador?" → "Quiero 1. El order es el quiz con las preguntas aprobadas el el chat, conocimiento, plugins, artifacts y Claude Code."
  - 2026-08-03 12:13 — "Revisá draft.md y confirmá si querés aplicar cambios o pasar a Review." → "Hacer que las respuestas del quiz sean mas desafiantes."
  - 2026-08-03 12:16 — "Revisá el quiz actualizado y confirmá si querés más cambios o pasar a Review." → "Fijate de un grafico al la derecha que sea el numero de la pregunta. La seccion deberia llarse Quiz"
  - 2026-08-03 12:18 — "Revisá las placas numéricas y confirmá si querés más cambios o pasar a Review." → pending
- What was decided: Modo B, borrador completo del agente. Orden: quiz, conocimiento, plugins, Artifacts y Claude Code.
- Key inputs: Título de clase: "Cowork: Artifacts, conocimiento y extensiones". Fecha: 2026-08-04.
- Files created/modified: `talks/cowork-part2/draft.md`; `talks/cowork-part2/images/quiz-pregunta-1.svg` a `quiz-pregunta-5.svg`; `talks/cowork-part2/output/slide-model.draft.json`; `talks/cowork-part2/output/html/index.html`.
- Pending open questions: Elegir el plugin de la demo, decidir si el Live Artifact se construye en vivo y definir el proyecto mínimo para Claude Code.

## 2026-08-03 — Step 2 (Collect — reabierto)
- Status: complete
- Asks log:
  - 2026-08-03 — Presenter retomó la sesión y pidió volver al paso de recolección de información.
  - 2026-08-03 — "¿Cómo querés sumar el material nuevo?" → "No, vamos a siguiente paso."
- What was decided: No se agregó material nuevo; el corpus queda como estaba (una fuente: la exportación del chat de planificación). Step 3 sin trabajo pendiente — `articles/` y `web/` vacíos.
- Note: existe `draft-old.md` en la carpeta (el `draft.md` previo fue renombrado); al retomar Draft hay que decidir si se restaura ese borrador o se redacta uno nuevo. La pregunta pendiente sobre las placas numéricas del quiz aplica solo si se restaura el borrador previo.

## 2026-08-03 — Step 4 (Draft — segunda ronda, borrador nuevo)
- Status: awaiting_presenter
- Asks log:
  - 2026-08-03 — "¿Retomamos el borrador existente (draft-old.md) o redactamos uno nuevo desde el corpus?" → "Redactar uno nuevo desde el corpus"
  - 2026-08-03 — "Revisá el nuevo draft.md y confirmá si querés cambios o pasar a Review." → pending
- What was decided: Draft v2 redactado desde cero a partir del corpus (Modo B); `draft-old.md` se conservó como referencia, sin tocar. El quiz aprobado se reusó casi verbatim con sus SVG numéricos.
- Key inputs: Corpus (chat de planificación); quiz y feedback ya aprobados de draft-old.md; learnings (fuente visible para estadísticas — sin cifras externas en este deck).
- Estructura: 1. Quiz (6) · 2. Conocimiento (8) · 3. Plugins (5) · 4. Artifacts (7) · 5. Claude Code (7) · Conclusions (2) — 35 láminas.
- Revisión (Composer, scope=full): 1 blocker + 1 major + 3 minors, todos aplicados: claims de producto de Plugins marcados "a confirmar contra doc oficial" y sumados a Open questions (3.1/3.2/3.4, notas 5.2/5.5, 2.5, 4.3/4.4/4.6); H1 de secciones 2 y 5 acortados ("2. Conocimiento", "5. Claude Code"); 2.2+2.3 fusionadas en lámina ancla (ejemplos preservados en notas).
- Files created/modified: `talks/claude-cowork-part2/draft.md` (nuevo, v2).
- Pending open questions: Elegir plugin de la demo; Live Artifact en vivo o no; proyecto mínimo para Claude Code; verificación de claims de producto contra documentación oficial. El output/html/index.html existente corresponde al draft viejo (stale) — se regenerará al pasar a Review.

## 2026-08-03 — Step 5 (Review — ronda 1)
- Status: awaiting_presenter
- Asks log:
  - 2026-08-03 — "¿Está completo el comentario sobre el ciclo de vida de Artifacts y los permisos de Live?" → Se verificó: compartir y permisos están cubiertos, pero falta una lámina explícita de ciclo de vida; pendiente de decisión del presenter.
  - 2026-08-03 — "El ciclo de vida no está completo como lámina explícita: ¿lo agregamos antes de cerrar Review?" → "Quiero que hagas el research y completes el slide"
  - 2026-08-03 — "Revisá la lámina nueva sobre el ciclo de vida de Artifacts. ¿Querés otros cambios o cerramos Review?" → pending
  - 2026-08-03 — Presenter pidió preview → se generó la vista html-strict --draft (41 láminas, luego 43).
  - 2026-08-03 — "Revisar el feedback" → 12 bullets en draft.md aplicados (11 closed, 1 [open] por texto truncado en 3.4 "Dos tipos de Artifact": «No veo nigun slide sbore»).
  - 2026-08-03 — Feedback por chat: conceptos básicos en "Software hecho de archivos"; nueva lámina Claude Code "para quién / resultado final"; directiva deck-wide "más contenido y visuales" → aplicados.
- What was decided: Secciones reordenadas — Artifacts antes que Plugins. Eliminados: El Project delimita, Caso Faro (sweep completo), Caso informe comercial, Tracker de competidores, Demo de Live Artifact (todo a Cut material). Nuevas: Memory ×3 (qué es / cómo se usa / cómo se administra), Datos o procedimiento, Ciclo de vida de Artifacts, Compartir Artifacts, Credenciales de conexión, Plugins de Anthropic, Claude Code "Para quién y qué produce". Pasada de enriquecimiento deck-wide (tablas, cards, 7 ASCII, 4 generate-image).
- Research: 8 registros web nuevos en research/corpus/ (live artifacts, publicar/compartir, plugins docs/blog/directorio/uso/administración, Claude Code Desktop). Claims "a confirmar" de Plugins y UI de Claude Code resueltos contra doc oficial.
- Estructura: 1. Quiz (7) · 2. Conocimiento Persistente (9) · 3. Artifacts (9) · 4. Plugins (7) · 5. Claude Code (8, incluida la demo) · Conclusions (2) — 42 láminas.
- Files created/modified: draft.md; research/corpus/*.web.md ×8; output/slide-model.draft.json; output/html/index.html (vista en vivo refrescada, con guard de hash para iframe).
- Pending open questions: alcance de memoria por Project sin confirmar contra doc; plugin para ejercicio de auditoría (4.4); proyecto mínimo demo Claude Code; preparación del ejemplo real de Live Artifact. Lámina 4.5 con 11 cards excede el envelope (~6) — candidata a split en próxima ronda.

## 2026-08-04 — Step 4 (Draft — reabierto)
- Status: awaiting_presenter
- Asks log:
  - 2026-08-04 — Presenter: "Volvamos a draft la charla de cowork-part2" -> se reabre Step 4 sobre `draft.md`.
  - 2026-08-04 — "Que queres cambiar del borrador?" -> pending
- Note: el Talk estaba en Step 7 (render html-strict completo). `draft.md` se descongela; `final.md` y `output/` quedan stale hasta que se vuelva a correr Polish/Render.

## 2026-08-04 — Step 6 (Polish)
- Status: complete
- Asks log:
- What was decided: `final.md` derivado de `draft.md` (copia verbatim) y limpiado en las cinco etapas. (a) Los 7 bloques ASCII render-driving se reemplazaron por refs de imagen con eco `ascii-source`. (a′) Las 2 directivas `generate-image` pasaron a refs `aside` con eco `generate-source`; el plan de imágenes se volvió a escanear después de (a) porque el cleanup de ASCII corrió las líneas (la directiva de Conclusiones 2 se movió de 1210 a 1217) y un plan viejo habría abortado por stale. (b) Se reescribieron 12 refs `.svg` a sus companions `.png` (5 del quiz + 7 diagramas); los `.svg` quedan en disco como fuente de verdad. No hubo refs a `research/corpus/` que consolidar: todas ya apuntaban a `images/`. (c) Sin bullets `[open]` que rescatar — Step 5 los cerró todos. (d) Se quitaron 48 bloques de Presenter feedback (41 H3 + 7 párrafo). `draft.md` no se tocó en ninguna etapa y conserva el log de feedback completo.
- Decisión sobre extensiones: `images/memory-demo.gif` se mantiene como ref. El set prohibido que aplica el pre-flight de Step 7 es exactamente `.svg/.webp/.avif/.heic`; `.gif` no está en él y la lámina "Memoria en la interfaz" usa la demostración completa por decisión del presenter. Los dos `.webm` (`plugins.webm`, `artifact-create.webm`) no son refs de imagen sino tags `<video>` embebidos: sobreviven al render HTML pero no tienen equivalente en `.pptx`.
- Re-corrida de verificación (2026-08-04, misma fecha): se rehizo la acción 0 (`cp draft.md final.md`) y se repitió la secuencia completa (a) → (a′) → (b) → (c) → (d) desde cero, porque los rangos de línea de los planes apuntan al archivo pre-cleanup y volver a correr `cleanup` sobre un `final.md` ya limpio lo habría corrompido. El resultado es **byte-idéntico** al de la pasada anterior (55738 bytes, 1117 líneas): Step 6 queda probado como reproducible. Se confirmó también que los contadores de campos de `final.md` coinciden exactamente con `draft.md` (46 láminas, 44 `### Content`, 41 `### Sources`, 43 `### Speaker notes`), o sea que (d) sólo sacó bloques de feedback y nada más.
- Key inputs: plan ASCII anotado por el Diagram-Illustrator (`/tmp/ts6/plan.annotated.json`, 7 bloques); plan de imágenes anotado por el Image-Illustrator (`/tmp/ts6/img-plan.annotated.json`, 2 directivas, líneas 237 y 1217 relativas al archivo post-(a)); companions `.png` ya rasterizados por el Diagram-Illustrator (7 diagramas + 5 SVG externos del quiz).
- Files created/modified: `talks/claude-cowork-part2/final.md` (1117 líneas, 20 refs de imagen, todas resueltas en disco, 0 refs con extensión prohibida); `talks/claude-cowork-part2/memory.md`. `draft.md` no se tocó (read-only desde Step 6). Huérfanos borrados por `gc` durante Step 6: `images/s5-1-1-aside.png` + `.imgprompt` + `.imgstamp` (eliminados en la primera pasada; en la re-corrida ambos `gc` reportan `images/ is clean` y no borraron nada). Los 5 PNG de demo del presenter sin referencia (`demo-claude-code`, `demo-live-artifact`, `demo-plugin`, `demo-project-contexto`, `demo-regla-contexto`) quedan intactos: `gc` sólo toca assets generados.
- Pending open questions: `images/sc-2-1-aside.png` es byte-idéntico a `s2-1-1-aside.png` (duplicado heredado) y esta sesión no tiene capacidad de generación de imágenes, así que no se pudo regenerar — la ref queda válida pero Conclusiones 2 y la lámina 2.1 muestran la misma ilustración. Su `.imgstamp` fue removido a propósito, de modo que la próxima pasada de Polish con capacidad de generación la regenere sola sin intervención manual. Además, la lámina 5.2 ("Qué es Claude Code") usa `s5-2-1-aside.png` como imagen de cuerpo y no como aside: es una imagen atmosférica generada ocupando un slot informativo; decisión de autoría heredada de `draft.md`, no introducida por Polish. Siguen abiertas las cuatro entradas de `# Open questions` de `final.md`.

## 2026-08-04 — Step 8 (Learnings)
- Status: complete
- Asks log:
- What was decided: El presenter aprobó los cinco patrones candidatos y se corrieron las dos pasadas del Editor. **Promote:** cinco entradas nuevas en `config/learnings.md`, escritas en español y con la misma forma que la entrada existente de 2026-07-06 (que quedó intacta) — «Lo que ya muestra el visual no se repite en Content», «Borrar es borrar entero: archivo verbatim y barrido de referencias», «Todo término técnico estrena su propia lámina antes del primer uso», «El nombre del producto manda, y el rename se aplica en todo el deck» y «Lámina de captura: la imagen sola, el recorrido hablado». El id de cada entrada es su título, que es la convención que ya usaba el campo `promoted_to:` del archivo. **Move:** 57 filas de backlog se movieron verbatim a `config/feedback-processed.md` estampadas con `promoted_to:` y `promoted_at: 2026-08-04`; el backlog pasó de 190 a 133 filas.
- Reparto de evidencia: 14 filas al patrón de Content redundante (3 Talks), 13 al de borrado completo (4 Talks), 12 al de término técnico (4 Talks), 9 al de naming de producto (5 Talks) y 9 al de lámina de captura (2 Talks). La quinta entrada deja anotada en su propio texto que se concentra en dos Talks de la misma familia de producto, o sea que tiene menos dispersión que las otras cuatro y conviene revalidarla la primera vez que se aplique a un Talk de otro dominio.
- Diferencias con el dispatch, resueltas sin adivinar: la fila «1. Cómo se construye la nota» de intro-curso-mim está fechada 2026-07-30 en el backlog y no 2026-07-16; la ubicación es única en el archivo, así que se movió y la entrada cita la fecha real. El patrón de término técnico enumera doce filas aunque el dispatch decía once: se movieron las doce enumeradas y la entrada dice 12.
- Key inputs: `${CLAUDE_PLUGIN_ROOT}/schemas/learnings.md` y `${CLAUDE_PLUGIN_ROOT}/schemas/feedback-processed.md` (formato de entrada y de fila); `config/learnings.md` (entrada de 2026-07-06 como molde); `config/feedback-backlog.md` (190 filas parseadas y ubicadas por talk + fecha + location); `config/profile.md` (idioma de presentación: español).
- Files created/modified: `config/learnings.md` (19 → 79 líneas, append-only), `config/feedback-processed.md` (15 → 482 líneas, append-only), `config/feedback-backlog.md` (1215 → 862 líneas, única borrada del flujo), `talks/claude-cowork-part2/memory.md`. No se tocaron `draft.md`, `final.md` ni nada bajo `output/`.
- Pending open questions: Falta la decisión del presenter sobre la promoción a `knowledge-library`. Las cinco filas del backlog que arrancan con `- date:` en vez de `- talk:` (claude-cowork, 2026-08-01, slides 4.3 a 4.6) quedan con el orden de campos invertido respecto del schema; no entraban en ninguno de los cinco patrones, así que se dejaron como estaban. Siguen abiertas las cuatro entradas de `# Open questions` de `final.md` y el duplicado `images/sc-2-1-aside.png` de Step 6.

## 2026-08-04 — Step 7 (Render — correcciones post-revisión del presenter)
- Status: complete
- Asks log:
  - 2026-08-04 — Presenter: "Slide 3 parece tener problemas. El contenido no es el correcto." / "Aparece texto como 'Conocimiento Persistente'" -> se auditaron las 53 láminas renderizadas; dos defectos reales encontrados y corregidos.
- Defecto 1 — markdown literal. Lámina 1.1 "Votación en vivo": el lead de `final.md` es `**Abrí `code` y votá…**`. El resolver inline de `html_style.py` no cierra el `**` cuando envuelve un code span, así que los asteriscos salían impresos. Se quitó el `**` redundante del lead en `slide-model.json` (la clase `.lead` ya va en negrita por CSS). Barrido: es el único lead del deck con `**` + code span. Sweep de markdown literal sobre las 53 láminas: 0.
- Defecto 2 — placa del quiz encima del título. Las 5 láminas de quiz montaban su media 13 px sobre el `.shead`, cortando los descendentes del título ("Quiz 1 - Delegar" y sus 4 hermanas). Causa: `theme.css` topea la media de un `d-split` en `max-height:44cqw`; la placa del quiz es vertical 4:5 y a ese tamaño la caja más el encabezado exceden el alto del escenario, y el `align-items:center` del grid la derrama hacia arriba.
- Fix: `output/postrender-fixes.py` (nuevo, idempotente) inyecta un `<style>` acotado por `:has(.quiz-body)` que baja ese tope a 38cqw. No se tocó el theme del plugin (se perdería en el próximo `/plugin update`) ni se hand-rolleó el renderer. **Hay que correrlo después de cada `build_html.py`, igual que `postrender-media.py`.**
- Nota: los "solapes" que quedan en el sweep (láminas 9, 11, 12, 13, 20, 40, 51) son los diseños `column-left`/`column-right` — la franja de imagen va a sangre por diseño y pasa al lado del encabezado. Verificado visualmente: correctos.
- Secuencia de render completa a partir de ahora: `build_html.py` -> `postrender-media.py` -> `postrender-fixes.py`.

## 2026-08-11 — Step 8 (Learnings) · decisión pendiente resuelta
- Status: complete
- What was decided: la promoción a `knowledge-library/` que había quedado sin responder se ejecutó en la pasada cross-Talk del 2026-08-11. Este Talk contribuyó a `claude-cowork`, `artifacts-en-claude`, `plugins-y-extensiones-de-claude`, `claude-code-y-construccion-de-software`, `diseno-del-curso-agentes-inteligentes` y `amenazas-era-agentes`.
- Files created/modified: `knowledge-library/**`. También se corrigió «Riguetti» → «Righetti» en `draft.md`, `final.md`, los dos modelos y el `index.html` renderizado, con el stamp de frescura re-sellado.
- Pending open questions: none
