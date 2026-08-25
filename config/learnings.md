# Learnings

> Format spec, loading semantics, and promotion rules live in [`${CLAUDE_PLUGIN_ROOT}/schemas/learnings.md`](${CLAUDE_PLUGIN_ROOT}/schemas/learnings.md).

## Entries

<!-- Editor role appends promoted learnings below this line during the Step 7 Promote pass. -->

### Fuente visible en lámina para toda estadística

**Rule:** Toda estadística que aparece en una lámina lleva su referencia de fuente visible en la lámina, en forma corta (p. ej. "IBM 2025", "LayerX 2025").

**Why:** Pedido explícito del presenter ("Cada una de estas tiene que tener referencia a las fuentas"), adoptado como requisito permanente y aplicado deck-wide en este Talk: al agregar el slide de números de la apertura (1.9) se auditó el deck completo y se atribuyeron las cifras que faltaban (el 10,22M de 5.3 y el dato LayerX de 6.1).

**Where it applies:** Slide content — todo slide con cifras o estadísticas (los datos legales fijos, como plazos o topes de multa de una norma, no requieren atribución en lámina).

**Evidence:** seguridad-governance-ai:2026-07-06 (backlog: grupo Samsung/números — Slide "3. Qué hicieron: tres usos cotidianos", tags [slide-content, missing-evidence, add-source, split]; la auditoría deck-wide quedó registrada en la resolution de esa fila, movida a feedback-processed.md)

**Added:** 2026-07-06

### Lo que ya muestra el visual no se repite en Content

**Rule:** Si una línea de Content ya está dibujada en el bloque ASCII o en la imagen de la lámina, o nombrada en el `emphasize` de su `ascii-note`, no se escribe como bullet: baja a Speaker notes.

**Why:** Es el pedido que más veces volvió y el único que el presenter marcó como tal: "Slides has too much text. Mix de compactar sin perder el objetivo de la slide y partir en 2 slides. Uno de los feedbacks mas importantes del draft." El mismo diagnóstico llegó con otras palabras en cada ronda ("Mucho texto, raro que quedo tan verborragico.") y, ya sobre una lámina con diagrama, en su forma más directa: "Pongamos solo la imagen y una nota arriba con sun summary chico." En las auditorías del Composer el patrón aparece siempre igual: los bullets transcriben el ASCII línea por línea, la audiencia lee dos veces lo mismo y el tiempo objetivo de la lámina se dispara.

**Where it applies:** Campo Content de toda lámina con visual (ASCII, imagen o tabla). Lo desplazado va a Speaker notes, no a Cut material: la información no se pierde, cambia de canal.

**Ampliación (2026-08-11) — la simetría vale al revés: el dibujo tampoco hornea la prosa de la lámina.** El SVG lleva solo lo que es dibujo: ejes, rótulos, valores, leyenda y las etiquetas de sus propias cajas. La bajada, el remate y la línea de fuente las pone la lámina. Un caption horneado adentro del SVG produce el mismo defecto que el bullet que transcribe el ASCII — la audiencia lee dos veces — y además rompe el layout, porque el render dimensiona la imagen sin saber que trae texto de más. En agent-fundamentals apareció en 4 de 8 diagramas; en dos de ellos la banda de contenido de la lámina terminó montada sobre la imagen y cortando su propio texto. Al limpiar el SVG hay que recortar también el viewBox, o queda un margen inferior muerto donde estaba el caption.

**Evidence:** 14 filas de backlog en 3 Talks — claude-cowork:2026-07-09 (Content fields, documento completo), claude-cowork:2026-07-15 ×7 (una fila por sección), claude-cowork:2026-07-31 (láminas "3. El mapa: piezas que se apilan", 6.4 "El mapa: piezas que se apilan", 7.3 "Trabajar en .md, exportar al final"), intro-curso-mim:2026-07-30 ("1. Cómo se construye la nota"), claude-desktop-chat:2026-07-31 ("4. Las cuatro herramientas de Claude", "1. La misión, parte 1: Faro en el chat")

**Added:** 2026-08-04

### Borrar es borrar entero: archivo verbatim y barrido de referencias

**Rule:** Cuando el presenter pide borrar, la lámina o la sección se elimina completa (Content, Sources, Speaker notes, bloques ASCII y referencias a imágenes), se archiva verbatim en `Cut material` y se corre un barrido de referencias colgantes, numeración y callbacks antes de cerrar la ronda.

**Why:** El pedido llega siempre en tres palabras ("Borrar este slide. No lo voy a usar.", "Borrar este slide. Ya voy a hablar del mismo.", "Borrar este slide y seccion.") y el trabajo real está en todo lo que queda apuntando a lo borrado: el bullet de la Agenda, el goal de la sección, el arco narrativo, la caja del diagrama del mapa, la numeración de las láminas siguientes y el callback de una lámina posterior. Las rondas donde solo se sacó la lámina dejaron referencias rotas que volvieron como feedback nuevo en la ronda siguiente.

**Where it applies:** Estructura y contenido de lámina, más las referencias cruzadas: Agenda, arco narrativo, goals de sección, ASCII de mapas, Open questions y numeración.

**Evidence:** 13 filas de backlog en 4 Talks — seguridad-governance-ai:2026-07-07 ×4, intro-curso-mim:2026-07-30 ×5 e intro-curso-mim:2026-07-16 (Section "3. Cronograma"), claude-desktop-chat:2026-07-31 (Section "5. Claude in Chrome"), claude-cowork:2026-07-30 (documento completo) y claude-cowork:2026-07-31 (Conclusions "1. El loop completo de Faro")

**Added:** 2026-08-04

### Todo término técnico estrena su propia lámina antes del primer uso

**Rule:** Ningún término técnico se usa antes de estar definido: lleva su propia lámina «Qué es X» inmediatamente antes (o inmediatamente después) de la lámina que lo aplica, con la sigla desplegada y la definición en lenguaje de manager, no de ingeniería.

**Why:** "Agregar un slide que introdusca cual y define que es prompt injection." / "Falta un slide que introdusca que es un MD." / "Expanding que significa GRPR.," Es el reclamo más parejo entre Talks: la audiencia es de management y cada sigla sin desplegar (MCP, GDPR, PII, in-context learning, .md, Skill, Artifact) corta la atención justo cuando arranca el argumento que la usa. El pedido nunca fue "explicá un poco más en la misma lámina" sino una lámina propia, y en varias rondas vino acompañado de un pedido de ejemplo concreto en la lámina siguiente. La inserción arrastra renumeración, goal de sección y arco narrativo, así que se resuelve en la misma pasada.

**Where it applies:** Estructura y orden (inserción de la lámina y renumeración) más contenido de lámina; arrastra actualización del goal de la sección y del arco narrativo.

**Evidence:** 12 filas de backlog en 4 Talks — seguridad-governance-ai:2026-07-06/07 ×6 (MCP, GDPR ×2, inyección de prompts ×2, PII vs. Personal Data), claude-cowork:2026-07-31 ×4 (.md ×2, uso de una Skill, "¿Los lee todos?"), claude-cowork-part2:2026-08-03 ("4. Dos tipos de Artifact"), claude-desktop-chat:2026-07-31 (in-context learning)

**Added:** 2026-08-04

### El nombre del producto manda, y el rename se aplica en todo el deck

**Rule:** Los conceptos de producto se nombran con la etiqueta en inglés tal como la rotula la herramienta (Connectors, Schedule, Thinking / Deep Thinking, PII / Personal Data), con la prosa en español; todo rename se aplica deck-wide por grep (H1, Agenda, arco narrativo, goals, títulos, Content, labels de ASCII, `ascii-note`, Sources y Speaker notes), distinguiendo el nombre de la categoría de los homónimos que no se tocan.

**Why:** "Usemos Connectors en vez de Conectores en toda la presentacion." / "Automatización deberia ser Schedule. Usemos schedule en toda la presentation." / "Si es asi, dejar todo en ingles por ahora." Traducir el nombre inventa una etiqueta que la audiencia no va a encontrar en la pantalla del producto. Y el pedido nunca es local: cada vez que se aplicó solo en la lámina señalada, el término viejo sobrevivió en la Agenda, en los labels del ASCII o en las Speaker notes y volvió como feedback.

**Where it applies:** Terminología y naming, transversal a todo el deck.

**Evidence:** 9 filas de backlog en 5 Talks — claude-desktop-chat:2026-07-31 ×2 (Connectors, Context augmentation), claude-cowork:2026-07-30 ×4 (Claude Chat (Desktop), Schedule ×2, external connectors), intro-curso-mim:2026-07-16, seguridad-governance-ai:2026-07-06 (PII / Personal Data), hiperparametros-ai:2026-07-07 (Thinking / Deep Thinking)

**Added:** 2026-08-04

### Lámina de captura: la imagen sola, el recorrido hablado

**Rule:** Cuando una lámina muestra una pantalla del producto va la captura propia como contenido principal y el texto que la describe baja a Speaker notes; si quedan bullets, se usa el patrón de casa: un bullet de entrada antes de la captura y los que nombran lo circulado después. Nunca se describe en prosa una UI de la que existe captura, ni se promete demo en vivo donde alcanza un screenshot.

**Why:** "Agregar un slide que muestre webseaerch.png solamente que es un screenshot." / "Esot no va a ser demo en vivo sino un screenshot es cowork.png. Mira como hacemos lo mismo en la presentacion con otros screenshots" / "solo deja la imagen, no pongas el texto." La captura ya muestra dónde está el botón; el bullet que lo repite compite con la imagen y obliga a elegir qué mirar. La demo en vivo, además, agrega riesgo de sala sin agregar información que el screenshot no dé.

**Where it applies:** Visuales y contenido de lámina, en láminas de producto o de UI.

**Evidence:** 9 filas de backlog en 2 Talks — claude-desktop-chat:2026-07-31 ×5 (chat-home.png, websearch.png, custom-connector.png, schedule.png, directorio de Connectors), claude-cowork:2026-07-31 ×3 (cowork.png, instructions.png, "4. Donde se empieza en Cowork") y claude-cowork:2026-07-21 (panel Configuración > Habilidades). Dispersión menor que la de los otros cuatro patrones: se concentra en 2 Talks, ambos de la familia Claude Desktop / Cowork, así que conviene revalidarla la primera vez que se aplique a un Talk de otro dominio.

**Added:** 2026-08-04

### Toda cifra de terceros se verifica contra la fuente primaria antes de ir a lámina

**Rule:** Ninguna cifra de terceros llega a una lámina citada solo por nombre. Se ingesta la fuente con `/talksmith:ingest` (o se baja el PDF a `research/articles/`), el Librarian la vuelve registro de corpus, y recién entonces la cifra se escribe con su unidad, su fecha, su muestra y su atribución exactas. Lo que la fuente no sostiene, se corrige o se saca.

**Why:** Al migrar la Clase 4 se heredaron nueve cifras del deck original citadas por nombre. Al ingestar las siete fuentes, **seis estaban mal**: la metodología del MIT (el deck decía 150 entrevistas y 350 empleados; el reporte dice 52 organizaciones y 153 líderes), la atribución (MIT Media Lab en vez de Project NANDA) y la fecha (agosto en vez de julio), la unidad del titular (95 % «de los pilotos» cuando el reporte dice «de las organizaciones»), una muestra colgada del pronóstico equivocado (los 3.412 casos de Gartner miden postura de inversión, no cancelaciones, y el 40 % se publica sin muestra), la cronología de MCP (97 M de descargas y +10.000 servidores son de dic 2025, no mar 2026, y el deck decía 5.800) y los pares del Anthropic Economic Index (50/50 y 12/77, no 52/45 y 24/75). Ninguna se habría detectado leyendo el deck: todas sonaban plausibles y todas tenían nombre de fuente al pie.

**Where it applies:** Toda lámina con cifras de terceros, en Step 2 (Collect) y Step 3 (Corpus). Complementa la regla de fuente visible en lámina: esa exige que la referencia se vea; esta exige que además sea cierta. Cuando el fetcher directo rebota por protección anti-bot, la captura por otra vía es válida pero se anota en el registro, porque queda sin `original.html` verificable byte a byte.

**Evidence:** 24 filas de backlog con tag accuracy en 3 Talks — claude-cowork ×22, intro-curso-mim, claude-desktop-chat — más agent-fundamentals:2026-08-11, donde la verificación contra las siete fuentes primarias corrigió seis cifras y dejó una sin verificar (el 31 % atribuido a S&P Global, que no aparece en ninguna fuente capturada).

**Added:** 2026-08-11

### Un daño silencioso solo se detecta con censo y hash de línea base

**Rule:** Antes y después de toda transformación mecánica que barre un archivo entero (el `strip_feedback.py` de Step 6 es el caso testigo), se corre un censo del bloque que la transformación **no** debería tocar y se compara contra un sha1 de línea base guardado. Si el hash no coincide, se para y se avisa; no se repara a mano sin decirlo.

**Why:** El bug de `strip_feedback.py` (`_HR` sin tolerancia de indentación) se comía subsecciones archivadas de `# Cut material` en cada corrida de Polish, y se comió cuatro corridas seguidas antes de quedar arreglado en 0.85.0. Lo que lo hizo detectable no fue leer el archivo — el resultado se veía perfectamente bien, con Cut material entero salvo por los registros que faltaban — sino contar: 20 bullets de nivel 0 que bajaban a 1, 666 líneas que bajaban a 572. El censo convirtió un borrado silencioso en un número que no cerraba, y el sha1 del bloque superviviente convirtió cada reparación manual en algo verificable contra la anterior. Sin ese hash, las cuatro reparaciones habrían sido cuatro reconstrucciones distintas que nadie podía comparar.

**Where it applies:** Step 6 (Polish), acción (d), sobre `# Cut material`. El patrón se generaliza a cualquier paso destructivo del pipeline: `polish_ascii.py cleanup` sobre los fences, `polish_ascii.py gc` sobre `images/`, y el barrido de renumeración sobre las referencias cruzadas. La regla operativa: si un script toca un archivo entero, el operador tiene que poder decir en números qué quedó igual.

**Evidence:** orquestacion-de-agentes, cuatro corridas de Polish (2026-08-24) con reparación manual de Cut material documentada en `memory.md`, y la quinta (2026-08-25) donde el mismo censo confirmó el arreglo sin tocar nada: 20 bullets de nivel 0, 9 `---` indentados, 11 láminas + 1 sección archivadas, 19/19/19 campos Content/Sources/Speaker notes, 0 Presenter feedback, 0 `[closed]`, y sha1 del bloque `5cb912ef100844b552381b5d27c550af3f5da695`, idéntico al que producían las reparaciones a mano. El arreglo del plugin (0.85.0) quedó verificado por ese hash, no por leer el diff.

**Added:** 2026-08-25
