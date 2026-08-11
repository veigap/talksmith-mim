# memory.md — agent-fundamentals

**Current step:** 8 — Learnings complete
**Topic:** Agent Fundamentals: adopción, historia y métricas (Clase 4 del MiM)
**Folder:** talks/agent-fundamentals/
**Started:** 2026-08-11

---

## Talk briefing

El presenter trajo el deck terminado de la Clase 4 (`Clase 4  Agent Fundamentals template IAE v3.pptx`, 47 slides) y pidió convertirlo a un Talk de Talksmith: «Toma esta presentacion y conviramosla a un talk. Tenemos un skill para hacer esto. La idea es que contrullas de esto el draft.md y sources.»

Decisiones de encuadre tomadas en el chat:

- El deck es **fuente**, no molde: redraft desde cero («El deck como fuente, redraft desde cero»).
- **Estructura fija, contenido libre**, sin cambios mayores: «Estructura fija, contenido libre pero no introduscas cambios mayores. Busco similar cantidad de slides.»
- Carpeta: `agent-fundamentals`.

---

## 2026-08-11 — Step 1 (Frame)
- Status: complete
- Asks log:
  - 2026-08-11 — "¿Presentación nueva o retomamos una existente?" → "Nueva"
  - 2026-08-11 — "Nombre de la carpeta (agent-fundamentals / agent-fundamentals-metricas / clase-4-agent-fundamentals)" → "agent-fundamentals"
  - 2026-08-11 — "Cómo trato el pptx: reconstrucción fiel / deck como fuente y redraft / fiel + pasada crítica" → "El deck como fuente, redraft desde cero"
  - 2026-08-11 — "Qué tan libre es el redraft: estructura abierta / estructura fija contenido libre / abierto salvo el ancla" → "Estructura fija, contenido libre pero no introduscas cambios mayores. Busco similar cantidad de slides"
  - 2026-08-11 — "¿La clase es hoy? ¿Sumamos más fuentes antes del corpus?" → sin respuesta; se asumió fecha 2026-08-11, clase «Clase 4 — Agent Fundamentals: adopción, historia y métricas» y el deck como única fuente. Asunción declarada en chat.
- What was decided: Talk nuevo en `talks/agent-fundamentals/`. El pptx entra como fuente única en `research/articles/`. Redraft completo respetando los cinco bloques y los timings del original.
- Key inputs: `profile.md` completo (no hizo falta Step 0.5). Deck de 47 slides con notas del orador y timings.
- Files created/modified: árbol completo de `talks/agent-fundamentals/`, `research/articles/clase-4-agent-fundamentals-v3.pptx`
- Pending open questions: confirmar fecha de dictado; decidir si se suman fuentes primarias (MIT NANDA, Gartner, McKinsey, S&P, Anthropic Economic Index) para verificar cifras en vez de heredarlas.

## 2026-08-11 — Step 2 (Collect)
- Status: complete
- Asks log:
  - 2026-08-11 — "¿Querés sumar más fuentes antes del corpus?" → sin respuesta; se procedió con el deck como única fuente.
- What was decided: una sola fuente, el pptx original. Las cifras de MIT/Gartner/McKinsey/S&P/Anthropic se heredan del deck sin re-verificar contra los papers.
- Key inputs: `research/articles/clase-4-agent-fundamentals-v3.pptx`
- Files created/modified: ninguno nuevo
- Pending open questions: la verificación de cifras contra fuentes primarias queda abierta para una ronda futura.

## 2026-08-11 — Step 3 (Corpus)
- Status: complete
- Asks log: ninguno (una sola fuente, sin imágenes pendientes)
- What was decided: un registro de corpus lossless con las 47 slides, timings, las 4 votaciones con su respuesta correcta, las 22 notas del orador verbatim, la tabla de cifras con su fuente, 22 frases-ancla candidatas a conservar y 10 candidatos a diagrama.
- Key inputs: extracción del pptx con python-pptx (texto de formas + notas + media)
- Files created/modified: `research/corpus/clase-4-agent-fundamentals-v3.pptx.md`, `research/corpus/clase-4-agent-fundamentals-v3.pptx/images/logo-iae.png`
- Pending open questions: cinco inconsistencias registradas en el corpus, entre ellas los tres placeholders del parking lot sin completar (slide 2 del original), la cifra de MCP sin atribución y el «80 % más barato» sin estudio detrás.

## 2026-08-11 — Step 4 (Draft)
- Status: complete
- Asks log:
  - 2026-08-11 — "Modo de draft" → no se preguntó: Modo B (Agent Draft) quedó determinado por el alcance que el presenter ya había fijado. Registrado acá para el resume.
- What was decided: `draft.md` completo en Modo B. 6 secciones (Apertura + los 5 bloques originales), 42 láminas de contenido, 7 diagramas ASCII, 3 asides generados. El Composer corrió a `scope=full` y devolvió 3 blockers, 8 majors y 3 minors; se aplicaron todos.
- Key inputs: `research/corpus/clase-4-agent-fundamentals-v3.pptx.md`, `config/profile.md`, `config/learnings.md` (6 entradas), `principles.md`, estándar anti-slop `talksmith:desrobotizar` + `reglas-propias.md`
- Files created/modified: `draft.md`
- Correcciones del Composer aplicadas:
  - [blocker] Presupuesto de tiempo: las notas sumaban ~145 min contra 120. Se reasignaron minutos lámina por lámina contra los rangos congelados (Apertura 15, Fundamentos 18, Adopción 20, Historia 17, break 7, Métricas 24, Decidir 12, cierre 7 = 120). Toda lámina lleva ahora su minuto de inicio y fin.
  - [blocker] Doble numeración: las secciones de Talksmith son 6 y los bloques del original 5. Las láminas de cierre pasaron a rótulo por nombre («Cierre: Fundamentos») y se barrieron todas las referencias cruzadas a «bloque NN».
  - [blocker] MCP se usaba sin definir. Se agregó la lámina 4.4 «Qué es MCP» antes del cerrojo 2. «Eval» y «matriz de confusión» quedaron glosados en lámina (patrón RPA de 2.3).
  - [major] 3.1: el 80 %/33 % de contexto bajó a Speaker notes; la lámina quedó con la tabla, la regla de criterio y la fuente.
  - [major] 5.1 y 5.9: se atribuyó el 40 % («Gartner 2025») en ambas láminas.
  - [major] 4.8: el `emphasize` del `ascii-note` pedía una caída acelerada que 0,95^n no produce. Reescrito sobre la brecha 95 %/60 %.
  - [major] 5.6 y 3.7: segunda persona en superficie proyectada, corregida a registro impersonal.
  - [major] 1.1: se sacó de Content la indicación al presentador.
  - [major] 2.1: se partió en 2.1 (analogía) y 2.2 (el test de las tres preguntas).
  - [major] 5.4: el umbral del 80 % bajó a Speaker notes.
  - [major] 3.2 notas: «casi todos» → «la mayoría»; se sacó «del EBIT», que el corpus no dice.
  - [major] 5.7: se sacó el caption embebido en el ASCII y la regla de conteo multi-paso bajó a notas.
  - [minor] 2.4 y 3.7: líneas de entrada que recitaban el diagrama, bajadas a notas.
  - [minor] 1.3 y 3.1: epigramas balanceados inventados para este draft, reescritos planos.
  - [minor] «Automatizar o aumentar» (Anthropic Economic Index) cortada a `Cut material` para cerrar el presupuesto de Historia.
- Pending open questions: seis, registradas en `# Open questions` del draft. Las dos que gatillan trabajo del presenter son los placeholders del parking lot y la decisión de registro (impersonal vs. voseo en láminas).

## 2026-08-11 — Step 5 (Review)
- Status: complete
- Asks log:
  - 2026-08-11 — "Abrí draft.md y dejá bullets `- \"...\"` en los campos Presenter feedback" → una ronda, un bullet, dado en chat: "Borrar antes «lo que quedo abierto»"
- What was decided: una sola ronda de review. Se eliminó la lámina de apertura «Lo que quedó abierto» (los tres placeholders del parking lot).
- Key inputs: pedido del presenter en chat.
- Files created/modified: `draft.md`
- Barrido posterior al borrado (regla «Borrar es borrar entero»): lámina eliminada completa y archivada verbatim en `Cut material`; sección 1 renumerada de 5 a 4 láminas; los 3 minutos reasignados para cubrir 00–15 contiguo (votación 5, el 95 % 3, contrato 3, agenda 4); goal de la sección reescrito; ítem de `Open questions` sobre los placeholders eliminado; callback de Conclusions 2 corregido, que remitía a la lámina borrada. La regla del parking lot sobrevive enunciada en Conclusions 2, ítem 3.
- Pending open questions: cinco, en `# Open questions` del draft.

## 2026-08-11 — Step 6 (Polish)
- Status: complete
- Asks log: ninguno (Polish corre desatendido)
- What was decided: `final.md` derivado de `draft.md`. 7 diagramas ASCII renderizados a SVG con companion PNG; 3 directivas de aside quedaron sin cumplir por falta de capacidad de generación de imágenes en la sesión.
- Key inputs: `draft.md` congelado
- Files created/modified: `final.md`, `images/*.svg` (7), `images/*.png` (7), `images/*.ascii` (7 sidecars), `images/.critique/*` (logs + PNGs de crítica)
- Detalle de los renders: los sub-agentes de bloque no pudieron despachar al crítico ciego (sin herramienta de spawn a esa profundidad de anidamiento), así que las siete críticas se despacharon desde el orquestador sobre los PNG de crítica. Seis limpias en la primera pasada. `s4-5-1-cronologia-de-mcp` volvió con dos defectos (caption en gris demasiado claro; el texto del quinto panel medio renglón por debajo de la línea de base compartida); corregidos en la iteración 2 y limpio en la re-crítica. `aspect_audit` y `svg_validation` en ok para los siete.
- Transformaciones de limpieza: 7 fences reescritas a referencias de imagen; 0 bullets `[open]` para rescatar; 41 campos `### Presenter feedback` y 8 etiquetas de párrafo eliminados; auditoría de extensiones Keynote-safe aplicada (las 7 referencias pasaron de `.svg` a `.png`, con el `.svg` en disco como fuente).
- Pending open questions: los 3 asides atmosféricos (1.2, 2.6, 4.10) siguen como directivas en `final.md`. Re-correr Step 6 en una sesión con generación de imágenes los produce sin tocar nada más.

## 2026-08-11 — Step 7 (Render)
- Status: complete
- Asks log:
  - 2026-08-11 — "Estilo de render" → el presenter pidió HTML directo: "Move to polish and generate the HTML" → `html-strict`
- What was decided: render `html-strict` (Reveal.js, autocontenido, Cowork-independiente). 48 slides: portada + 6 divisoras de sección + 41 de contenido + 1 divisora de Conclusions.
- Key inputs: `final.md`, `config/profile.md`, `config/logo.png`
- Files created/modified: `output/slide-model.json`, `output/html/index.html` (584 KB)
- Auditorías del modelo: `degenerate_enum` ok (falló en la primera pasada por «El 95 %» como `stat` de un solo ítem; reclasificado a `big-number`), `field_coverage` ok, `image_coverage` ok.
- Hints de template no honrados y por qué: `stat` en 1.2 «El 95 %» → `big-number` (el piso determinista rechaza un `stat` de un ítem); `stat` en 3.5 «Agent washing» → `process`, porque la lámina lleva el ~130 más las tres preguntas y filtrarla como `stat` habría descartado las preguntas; `quote` en 4.9 y 4.10 → `statement`, porque ambas llevan una segunda línea que `quote` no renderiza. Los otros tres `quote` (2.6, 3.8, 5.9) se honraron.
- Nota de render: `build_html.py` detecta los `.svg` al lado de los `.png` y los inlinea como vector, así que los diagramas quedan nítidos. No borrar los `.svg`.
- Pending open questions: una advertencia cosmética de ícono (`help_outline` fuera del catálogo, se dibujó `info`).

## 2026-08-11 — Step 8 (Learnings)
- Status: complete
- Asks log:
  - 2026-08-11 — "¿Qué promuevo a learnings.md?" → "Verificar cifras contra la fuente primaria" + "Ampliar la regla del visual"
  - 2026-08-11 — "¿Promuevo los Talks a la biblioteca compartida?" → "Sí, todos"
- What was decided: cierre del workflow. Promoción cross-Talk a `knowledge-library/`: 13 temas nuevos y 4 extendidos, sobre los 9 que ya existían, con 57 imágenes curadas. En `config/learnings.md` se promovieron dos reglas: «Toda cifra de terceros se verifica contra la fuente primaria antes de ir a lámina» (nueva) y la ampliación de «Lo que ya muestra el visual no se repite en Content» al caso inverso, el SVG que hornea la prosa de la lámina.
- Key inputs: `research/corpus/**`, `final.md`, `images/`, los 9 índices previos de `knowledge-library/`
- Files created/modified: `knowledge-library/**` (17 index.md tocados), `config/learnings.md`, `config/feedback-backlog.md` → `config/feedback-processed.md` (22 filas con tag accuracy movidas)
- Pending open questions: none
