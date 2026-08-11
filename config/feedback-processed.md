# Feedback — processed

> Format spec and audit-trail invariant live in [`${CLAUDE_PLUGIN_ROOT}/schemas/feedback-processed.md`](${CLAUDE_PLUGIN_ROOT}/schemas/feedback-processed.md).

## Entries

<!-- Editor role appends entries below this line during the Step 7 Move pass. -->
- talk: seguridad-governance-ai
  date: 2026-07-06
  location: Slide "3. Qué hicieron: tres usos cotidianos"
  feedback: "Est perfecto, creo que aca hay un 3 slides. Que muestre sin explicar el por que que estoy llevo a 3 incidentes que me imagino que tuvo multias y los numeros. Y un poco la idea es decir, ahora vamos a explicar el por que."
  resolution: Agregado slide 1.9 «No es solo Samsung: los números» — teaser con USD 4,44M (IBM Cost of a Data Breach 2025), +USD 670K shadow AI (IBM 2025) y ~18% / >50% (LayerX 2025), cada estadística con su fuente visible en lámina; sin multas atribuidas a Samsung (no las hubo — el daño fue la pérdida de control); cierra con el pivote «ahora vamos a explicar el porqué»; eco intencional anotado en 5.3/5.4/6.1 y auditoría de fuentes visibles en todo el deck (10,22M y LayerX ahora atribuidos).
  tags: [slide-content, missing-evidence, add-source, split]
  promoted_to: Fuente visible en lámina para toda estadística
  promoted_at: 2026-07-06
- talk: claude-cowork
  date: 2026-07-09
  location: Whole draft (Content fields, todas las secciones)
  origin: presenter-chat
  feedback: "Mucho texto, raro que quedo tan verborragico."
  resolution: Pasada de compactacion deck-wide sobre los campos Content: bullets cortos (una linea, una idea), sin sub-parrafos ni meta-comentario; 21 slides compactadas (las 6 nuevas de round 4 + 3.1 + 4.1-4.12 + 5.1-5.5 + Conclusions.1). El detalle bajo a Speaker notes (crecieron en 1.1, 2.1, 2.2, 2.3, 2.4, 3.1, 4.1, 4.3, 4.7, 4.9, 4.10, 4.12, 5.1, 5.4, Conclusions.1); nada borrado en silencio. Sin cambios en Sources, ascii, ascii-notes ni audit trail [closed]. Mismo estandar que el precedente 'compact' de round 3 en El superpoder.
  tags: [compact, too-dense, slide-content]
  promoted_to: Lo que ya muestra el visual no se repite en Content
  promoted_at: 2026-08-04
- talk: claude-cowork
  date: 2026-07-15
  location: Frontmatter + Sections 1-2 (H1s, Agenda) + Slides 1.1, 2.1, 2.2, 2.4, 2.5
  origin: presenter-chat
  feedback: "Slides has too much text. Mix de compactar sin perder el objetivo de la slide y partir en 2 slides. Uno de los feedbacks mas importantes del draft."
  resolution: Pasada de densidad sobre las secciones 1-2 con la regla que encontro el Composer: los bullets transcribian el ASCII de la misma lamina (redundancia de Mayer) — si una linea de Content ya esta en el bloque ASCII o nombrada en el `emphasize` de su ascii-note, baja a Speaker notes. Rounds 6 y 7 compactaron DENTRO de cada bullet; ninguno pregunto si el bullet debia existir. Titulos de seccion: "El chat que ya usas y sus limites" (33c) -> "El chat y sus limites" (21c); "Conectores: extender el chat" (28c) -> "Extender el chat" (15c); agenda sincronizada. COMPACTAR 1.1 (bullet de narracion + enumeracion "mails, calendario, archivos, apps" a notes), 2.1 (bullet "Chat solo -> ... Chat con conectores -> ..." era el diagrama en prosa), 2.2 (bloque "La distincion de la charla" + 2 sub-bullets = las dos columnas del ASCII). 2.3 (Conectores y MCP) evaluada y DEJADA: conforma. SPLIT de 2.4 "El directorio de conectores: mail, calendario y compania" (56c, dos ideas) en 2.4 "Busca, conecta, autoriza" (24c; mecanismo de registro + origen de los conectores + las dos capturas connectors_directory.png y connector_browser.png) y 2.5 "Mail y calendario, los ejemplos" (31c; preguntas guia, MT Newswires para Atlas, y el criterio de confianza promovido de notes al body); Sources y las 149w de notes repartidas, ~3 min cada mitad. COMPACTAR 2.6 (ex 2.5): titulo "Los conectores tambien actuan: del leer al hacer" (48c) -> "Los conectores tambien actuan" (29c, cae el arco "del leer al hacer"); 4 ejemplos -> 2 (mail y calendario, los unicos verificados firsthand 2026-07-09); tickets/Slack a notes CON el hedge de capacidad-del-ecosistema intacto (L002: la compactacion no convierte un claim hedgeado en uno plano); bullet de transicion "puede trabajar solo (seccion 3)" a notes. Todas las notes tocadas quedaron bajo ~120 palabras. Seccion 2 renumerada contigua 1..6; ref colgante "slide 2.5" en Open questions -> 2.6. Frontmatter: `presentation` restaurado al Subject verbatim de config/profile.md (dos puntos, no guion) y entre comillas para que parsee como YAML — verificado con yaml.safe_load. Sin tocar: ASCII, ascii-notes, image refs, claims verificados, atribuciones, audit trail [closed] previo, final.md.
  tags: [compact, too-dense, split, slide-content, redundancy]
  promoted_to: Lo que ya muestra el visual no se repite en Content
  promoted_at: 2026-08-04
- talk: claude-cowork
  date: 2026-07-15
  location: Section 3 (H1 + Agenda) + Slides 3.1, 3.2
  origin: presenter-chat
  feedback: "Slides has too much text. Mix de compactar sin perder el objetivo de la slide y partir en 2 slides. Uno de los feedbacks mas importantes del draft."
  resolution: Pasada de densidad sobre la seccion 3, misma regla que las secciones 1-2: si una linea de Content ya esta en el bloque ASCII o nombrada en el `emphasize` de su ascii-note, baja a Speaker notes. Titulo de seccion "Tareas programadas: el chat trabaja solo" (40c) -> "El chat trabaja solo" (20c); el titulo compuesto colapsa a la clausula derecha y el concepto "tareas programadas" lo sigue cargando el goal de la seccion; agenda sincronizada. COMPACTAR 3.1 (5 bullets -> 3): quitados "Tarea programada = UNA vez + cadencia -> corre sola y te avisa" (el ASCII lo titula y lo dibuja) y "usa tus conectores (mail, web, calendario)" (la caja del medio del diagrama); ambos ya vivian en notes, fue merge; quedan te-suscribis, el ejemplo de las 8:00 y donde existe (ChatGPT/Claude); notes 155w -> 117w. COMPACTAR 3.2 (PARTIR descartado por el Composer: una sola bifurcacion con guion largo, no dos ideas) — el caso mas puro del defecto: las 6 lineas de Content eran el diagrama LOCAL/NUBE transcripto; quedan 2 bullets, la pregunta previa ("sabe donde corre") y la excepcion que sobrevive al rollout de nube ("si la tarea necesita archivos o apps locales, corre local siempre", quote verificada de 13854387 re-fetcheado 2026-07-09, remate de la lamina); nube beta/Max, app abierta, "se saltea y corre al volver" y las notebooks ya estaban en ASCII + emphasize + notes, sin duplicar. Notes de 3.2 212w -> 171w, sobre las ~120 A PROPOSITO: L002 outranks la guia de palabras — intactos la fecha 2026-07-07, el hedge beta + rollout Max-first, la quote verificada de la excepcion local, y la atribucion completa de "se saltea y corre al volver" a la version anterior del articulo. Piso honesto ~145w (nucleo de claims + hedges); lo recortado fue andamiaje de guion. Cross-refs verificados: 4.11 -> "slide 3.2" (Content + notes) y 3.1 -> "proxima slide" siguen resolviendo, la numeracion 3.1/3.2 no cambio. Sin tocar: ASCII, ascii-notes, image refs, Sources, audit trail [closed] previo, final.md.
  tags: [compact, too-dense, slide-content, redundancy]
  promoted_to: Lo que ya muestra el visual no se repite en Content
  promoted_at: 2026-08-04
- talk: claude-cowork
  date: 2026-07-15
  location: Section 4 (H1 + goal + Agenda) + Slides 4.1-4.5 + nueva Section 5 (header) + renumeracion ex-Section 5 -> 7
  origin: presenter-chat
  feedback: "Slides has too much text. Mix de compactar sin perder el objetivo de la slide y partir en 2 slides. Uno de los feedbacks mas importantes del draft."
  resolution: Pasada de densidad sobre la seccion 4, misma regla que las secciones 1-3: si una linea de Content ya esta en el bloque ASCII o nombrada en el `emphasize` de su ascii-note, baja a Speaker notes. La seccion tenia 12 slides (techo ~8) y con los splits llegaba a 16, asi que se parte en tres; este dispatch hace la primera ("4. Que cambia con Cowork", 5 slides) y abre la segunda. Titulo de seccion "Cowork: cambiar la forma de trabajar" (36c) -> "Que cambia con Cowork" (21c) con goal reescrito al scope angosto (por que es otra categoria de herramienta + que cambia en tu rol; cierra con el mapa). COMPACTAR 4.1 (5 bullets -> 3, quedan las tres superficies): fuera el bullet de transicion hablada y el de "mismos modelos + Agent SDK" (es la base del ASCII y su emphasize); la precision verificada del [closed] 2026-06-08 baja COMPLETA a notes con sus 4 fuentes intactas (L002); 139w -> 125w. PARTIR 4.2 (81c, el peor titulo del deck) en "El superpoder de Cowork" (23c; el claim, sin diagrama, hereda el [closed] 2026-06-09 que pidio compactarla porque hereda el titulo; ancla verbatim del presentador "Cowork NO es Claude instalado en tu compu" conservada, la negacion ES el mensaje) y "La nueva habilidad base" (23c; la analogia; el ASCII Excel->herramientas agenticas y su ascii-note se mudan enteros aca, sin editar, porque son literalmente su contenido). La atribucion de la analogia a analistas e industria (NUNCA a Anthropic) se queda en el body de la mitad B y no baja al ascii-note: es load-bearing (L002) y un ascii-note es pista de render, no texto garantizado. 243w -> 122w + 124w. COMPACTAR 4.3 -> "El cambio de paradigma" (40c -> 22c, cae el arco "de X a Y" que round 7 saco de la prosa pero no de los titulos): estaba sobre el techo de densidad (3 bullets + tabla + ASCII); la tabla Chatear-vs-Delegar y el ASCII ANTES/AHORA son el mismo contraste y el ASCII es la version pobre -> el ASCII entero + su ascii-note a Cut material con motivo de una linea; 150w -> 119w. COMPACTAR 4.4 -> "Bloques que se apilan" (43c -> 21c): fuera los 9 sub-bullets bloque<->problema, verificados uno por uno contra el ASCII de 30 lineas que los dibuja (los 9 estan; Instrucciones y Projects comparten caja) — merge, no borrado; quedan 3 bullets; sus tres [closed] intactos y su sustancia preservada en notes (piramide, promesa de roadmap, Plugins transversal); 181w -> 140w, sobre las ~120 a proposito porque comprimir mas aplastaria uno de los tres beats protegidos. Abierta la seccion "5. Tu espacio en Cowork" (20c) con goal, feedback vacio y boundary; ex-4.5..4.12 re-homeadas ahi y renumeradas contiguas 1..8 con su CONTENIDO INTACTO (dispatches posteriores hacen su contenido y la vuelven a partir). Ex-seccion 5 "Advanced" renumerada a 7 para no duplicar numero; seccion 6 la inserta un dispatch posterior. Cross-refs: corregidos los del scope (Plugins seccion 5 -> 7 en Content y notes de 4.5; "(5)" del arco narrativo -> "(7)"; refs 4.5/4.12 -> 5.1/5.8 en Open questions). Reportados y NO tocados: el ASCII del mapa dice "seccion 5" en el bloque SKILLS/SUBAGENTES (territorio del ilustrador); el "(4)" del arco narrativo enumera piezas que hoy viven en la 5/6; falta la seccion 6 en la Agenda; refs a seccion 4/5 en 5.5, 7.1 y 7.2 (contenido intocado por dispatch); refs historicas dentro de [closed] y Cut material (audit trail append-only). Nueva Open question: el ASCII archivado en Cut material conserva su fence ```ascii (prohibido editarlo), y `polish-ascii scan` detecta por tag, no por contexto -> en Step 6 va a levantar un diagrama descartado; fix propuesto para Polish. Sin tocar: ASCII, ascii-notes, image refs, claims verificados, atribuciones, audit trail [closed] previo, final.md.
  tags: [compact, too-dense, split, restructure, slide-content, redundancy, cut]
  promoted_to: Lo que ya muestra el visual no se repite en Content
  promoted_at: 2026-08-04
- talk: claude-cowork
  date: 2026-07-15
  location: Section 5 (Slides 5.1-5.4 -> 5.1-5.6) + nueva Section 6 (header + Agenda) + re-home ex-5.5..5.8 -> 6.1..6.4
  origin: presenter-chat
  feedback: "Slides has too much text. Mix de compactar sin perder el objetivo de la slide y partir en 2 slides. Uno de los feedbacks mas importantes del draft."
  resolution: Pasada de densidad sobre la seccion 5, misma regla que las secciones 1-4: si una linea de Content ya esta en el bloque ASCII o nombrada en el `emphasize` de su ascii-note, baja a Speaker notes. Segundo de los tres dispatches que parten la ex-seccion 4 (12 slides, techo ~8). PARTIR 5.1 "(Demo time) Conozcamos la interfaz de Cowork" (44c, dos ideas) en "Demo time" (9c; lamina-interstitial, SOLO el banner ASCII, sin bullets y sin image ref; hereda los dos [closed] previos, el del banner 2026-06-09 porque el banner es su contenido y el de la piramide 2026-06-08 porque su ancla es el beat de la demo; notes 93w cargadas A PROPOSITO porque el guion de la demo ES contenido) y "La interfaz de Cowork" (21c; `screenshot-cowork-tab.png` + 3 bullets: que senalar en vivo, la terna de control modo+aprobar+carpeta, y GUI sin slash commands; notes 96w). La particion RESUELVE el Open question del banner DEMO TIME abierto desde round 3, via su opcion (a): separado del screenshot, el banner vuelve a ser el unico bloque ASCII de su lamina y el pipeline de Polish lo trata como render-driving, asi que el ilustrador SI lo renderiza en Step 6. COMPACTAR 5.2 -> "Instrucciones: el contrato" (54c -> 26c): estaba en 4 bloques (bullet + fence ```text de 12 lineas + parrafo indentado + 2 bullets); quedan 2. El fence ```text SE CONSERVA (lo pidio el [closed] 2026-06-09 "Agregar un ejemplo en el slide") pero recortado a las lineas que cargan el punto (quien es Atlas + la REGLA DE ORO); los 3 bullets de estilo de adentro del ejemplo bajan a notes, que ahora indican leerlos en voz alta. Fuera los 3 bullets de cierre: "Se escribe una vez" repetia el bullet 1, "Cortas y claras" es narracion, y "el lugar de las reglas no negociables" ya lo demuestra la REGLA DE ORO dentro del ejemplo. Notes 86w -> 121w (crecieron por el ejemplo que bajo). COMPACTAR 5.3 "Projects" (titulo 39c intacto, 5 bullets -> 3): los bullets 4 y 5 (folder picker + carpeta dedicada) NO bajaron a notes, se mudaron enteros a 5.5, que los ensena con capturas — salieron de aca y aterrizaron alla, sin duplicar; notes 139w -> 116w. PARTIR 5.4 "El selector de carpetas y el panel de contexto" (46c) — el peor defecto de densidad del deck, 5 bloques (bullet+imagen+bullet+imagen+bullet), dos capturas y 3 bullets en 5.625 pulgadas, la "y" del titulo era el aviso — en "Concede una carpeta" (19c; `project.png` + el selector del sistema + la carpeta como control de privacidad + la buena practica que bajo de 5.3, con "nunca datos confidenciales" fundido en el bullet de seguridad que ya lo dice mas fuerte; notes 89w) y "El panel de contexto" (20c; `context.png` + las tres capas en pantalla; notes 62w). Los dos [closed] del 2026-06-09 de la ex-5.3 que originaron esa lamina se mudaron con su contenido: ambos a la mitad A (el del settings.json porque su resolucion ES el bullet del selector; el del screenshot porque nombra `project.png` verbatim), con nota en la mitad B de que ese [closed] tambien la origino via `context.png`. Abierta la seccion "6. Trabajar y entregar" (19c) con goal, feedback vacio y boundary; ex-5.5..5.8 re-homeadas ahi y renumeradas contiguas 1..4 con su CONTENIDO INTACTO (un dispatch posterior hace su contenido y parte la 6.4). Agenda: agregada la seccion 6; el arco narrativo se deja stale A PROPOSITO (su "(4)" enumera piezas hoy repartidas entre 4/5/6) porque lo reescribe el dispatch final. Fix autorizado aparte: la fence del ASCII archivado en Cut material re-etiquetada de ```ascii a ```text (cero bytes del diagrama cambiados) para que `polish-ascii scan`, que detecta por tag, deje de levantar un diagrama huerfano sin slide contenedora — cierra la Open question de round 8. Cross-refs verificados por grep post-renumeracion: la ref de 7.1 ("Conectar con la seccion anterior... el archivo .md que ya vieron") volvio a resolver SOLA, porque la seccion previa a la 7 es ahora la 6 y si contiene el beat .md. Reportados y NO tocados (fuera de scope): ASCII del mapa en 4.5 dice "seccion 5" (ilustrador); 6.1 Content+notes "seccion 5" -> 7; 7.2 Content "seccion 4" -> 6; 3.1 Sources+notes y 3.2 notes "seccion 4" -> 6. Secciones 5 = 1..6 y 6 = 1..4, contiguas. Sin tocar: ASCII, ascii-notes, claims verificados, atribuciones L002, audit trail [closed] previo, final.md.
  tags: [compact, too-dense, split, restructure, slide-content, redundancy]
  promoted_to: Lo que ya muestra el visual no se repite en Content
  promoted_at: 2026-08-04
- talk: claude-cowork
  date: 2026-07-15
  location: Section 6 (Slides 6.1-6.4 -> 6.1-6.5) + cross-refs en 3.1 / 3.2 / 6.1
  origin: presenter-chat
  feedback: "Slides has too much text. Mix de compactar sin perder el objetivo de la slide y partir en 2 slides. Uno de los feedbacks mas importantes del draft."
  resolution: Pasada de densidad sobre la seccion 6, misma regla que las secciones 1-5: si una linea de Content ya esta en el bloque ASCII o nombrada en el `emphasize` de su ascii-note, baja a Speaker notes. Tercero y ultimo de los tres dispatches que parten la ex-seccion 4 (12 slides, techo ~8). COMPACTAR 6.1 SOLO EL TITULO: "Archivos .md: el lenguaje en el que la IA piensa mejor" (54c) -> "Archivos .md: la lingua franca" (30c), la frase de la propia lamina y del corpus ("Markdown is the lingua franca"); el titulo cargaba en prosa el argumento que el bullet 4 ya hace. El cuerpo NO se toco por directiva explicita del Composer (4 bullets, sin visual, dentro del techo; las 166w de notes son guion de entrega de una sola idea). COMPACTAR 6.2 (titulo 32c intacto, 5 bullets -> 2): salieron los bullets 1, 2 y 4, que eran las tres cajas del diagrama transcriptas (fuentes -> .md -> entrega), las tres nombradas en el `emphasize` de su ascii-note y ya presentes en notes — merge, no traspaso; quedan el "vale doble" (memoria + archivos de trabajo), que el diagrama NO dibuja, y la regla de bolsillo, conservada VERBATIM porque round 7 evaluo cortarla como epigrama balanceado y la mantuvo a proposito (es la regla didactica que promovio el presentador y las dos clausulas cargan contenido concreto); notes 199w -> 155w; NO llegan a ~120 y se reporta el piso (~150): cinco beats con contenido propio y el recorte salio de andamiaje de guion. COMPACTAR 6.3 -> "Schedule sobre tus carpetas" (80c -> 27c, el segundo peor titulo del deck): la lamina re-ensenaba la 3.2 y sus propias notes lo admitian en la primera linea ("el concepto y los cuidados de donde-corre ya se ensenaron en la seccion 3"), asi que salieron los bullets 3 y 4 (el bloque donde-corre completo, incluida su cross-ref a 3.2), ya presentes verbatim en notes; quedan 3 bullets + `schedule.png` (el puente, cadencias/pestana Scheduled, Atlas lunes 8:00); notes 180w -> 141w; NO llegan a ~120 y se reporta el piso (~140): los hedges dateados no se aplanan (L002 > la guia de palabras), mismo criterio que la 3.2 que quedo en 171w. L002 intacto en 6.3: fecha del 7 de julio de 2026, hedge beta + planes pagos + rollout Max-first, y la quote verificada de la excepcion local (articulo 13854387, verificado 2026-07-09); la unica linea removida de notes fue "se saltea y corre al volver", porque 3.2 la ensena entera y es la que carga su atribucion completa (version anterior del articulo), asi que aca era repeticion SIN su hedge. [closed] 2026-06-09 de la corrida en la nube preservado intacto. PARTIR 6.4 "Artifacts y Live Artifacts: del resultado a algo compartible" (60c, dos ideas + 192w de notes en tres parrafos) en "Artifacts y Live Artifacts" (26c; cae el arco "de X a Y", que ademas prometia lo contrario de lo que la lamina dice porque hoy NO son compartibles; 4 bullets, SIN imagen: que es un Artifact, la distincion estandar/Live, las dos formas de crearlo y el estado de hoy; notes 140w; NO llegan a ~120 y se reporta el piso ~140, los tres claims del estado con su fuente y la nota de ShareDuo son sustancia protegida) y "El tablero de Atlas" (19c; `mockup-tablero.png` se muda entero aca porque el boceto del jefe es el spec de ESE tablero, no una ilustracion del concepto; 2 bullets + 1 imagen; notes 82w). El [closed] 2026-06-09 de ShareDuo se queda con la mitad A, que es donde vive el claim que corrigio: el beat de honestidad sobrevive entero (los tres claims del estado con su fuente oficial support 14729249 — locales, NO compartibles aun, connectors aprobados sin re-preguntar — mas la nota de ShareDuo dicha en voz alta en notes). Seccion 6 = 1..5 contiguas; seccion 7 intacta. Cross-refs corregidos: 6.1 Content + notes "seccion 5" -> 7; 3.1 Sources "se desarrolla en la seccion 4" -> 6; 3.1 notes "En la seccion 4 vuelven" -> 6; 3.2 notes "Anticipa la seccion 4" -> 6. Verificado por grep: la ref de 6.3 a la slide 3.2 resuelve (la seccion 3 no se renumero). Podadas de Open questions las cuatro entradas resueltas (6.1, 3.1, 3.2) con la convencion del archivo (strikethrough + RESUELTO); renumerado el pending-stub de `mockup-tablero.png` 6.4 -> 6.5. Reportados y NO tocados (fuera de scope): ASCII del mapa en 4.5 dice "seccion 5" (ilustrador); 7.2 Content "el `.md` con metadata de la seccion 4" -> 6 (lo hace el dispatch de la seccion 7). Gap L002 reportado, no editado: la fuente support 14729249 en 6.4 no tiene fecha de verificacion registrada en Sources aunque el dispatch la afirma (2026-07-09) — no se agrego para no inventar procedencia. Arco narrativo de la Agenda dejado stale A PROPOSITO (lo reescribe el dispatch final). Sin tocar: ASCII, ascii-notes, claims verificados, atribuciones L002, audit trail [closed] previo, final.md.
  tags: [compact, too-dense, split, restructure, slide-content, redundancy]
  promoted_to: Lo que ya muestra el visual no se repite en Content
  promoted_at: 2026-08-04
- talk: claude-cowork
  date: 2026-07-15
  location: Section 7 (H1 + goal + Agenda) + Slides 7.1-7.5 -> 7.1-7.6 + Sources de 6.4
  origin: presenter-chat
  feedback: "Slides has too much text. Mix de compactar sin perder el objetivo de la slide y partir en 2 slides. Uno de los feedbacks mas importantes del draft."
  resolution: Pasada de densidad sobre la seccion 7, misma regla que las secciones 1-6: si una linea de Content ya esta en el bloque ASCII o nombrada en el `emphasize` de su ascii-note, baja a Speaker notes. Titulo de seccion "Advanced: Skills, Subagentes y Plugins" (38c) -> "Piezas avanzadas" (16c); la enumeracion de las tres piezas no se pierde, el goal de la seccion se reescribio para nombrarlas explicitas (Skills / Subagentes / Plugins) y agenda sincronizada. PARTIR 7.1 "Skills: ensenarle a Claude algo una sola vez" (44c; 6 bullets sobre el techo de 5, sin visual, 208w de notes, dos ideas) en "Skills: ensenar una vez" (23c; el concepto: definicion + "un trabajo por Skill", la frase ancla del presentador y el ejemplo `reporte-semanal` de Atlas; 3 bullets; notes 113w) y "Como se crea una Skill" (22c; los dos caminos + Code execution + la trampa del Save; notes 139w). Los dos [closed] del 2026-06-09 se mudan ENTEROS a la mitad B: los dos son sobre los caminos de creacion y su verificacion contra la documentacion oficial, y su presencia es lo que marcaba ese beat como lamina propia. Diagrama ASCII NUEVO en 7.2 (el unico que autoriza el dispatch; la mitad B seria si no la unica slide de la seccion sin visual y su contenido tiene forma: dos caminos que convergen en una compuerta): CAMINO 1 (pedila en lenguaje natural -> Claude escribe el SKILL.md) y CAMINO 2 (subi un ZIP, Customize > Skills > "+") convergen en la compuerta SAVE / ENABLE (caja de doble linea, marcada "la trampa") y solo pasada la compuerta hay SKILL ACTIVA, con leyenda al pie "frenar en la compuerta = la Skill no funciona"; ascii-note con intent/emphasize/labels al estilo de los demas; 21 lineas, max 59 columnas, flechas verificadas contra las cajas. L002 respetado en el diagrama: Cowork es GUI, no hay slash commands, se dibujan DOS caminos y no un tercero. Content de 7.2 = 1 bullet (Code execution, lo unico que el ASCII no dice) + el diagrama; los dos caminos y la trampa ya estaban en notes, fue merge. COMPACTAR 7.3 (ex 7.2, "Anatomia de un SKILL.md", titulo 23c intacto): estaba sobre el techo por bloques (1 bullet + diagrama + 2 bullets); salieron los 2 bullets de cierre (Metadata: / Cuerpo:), que son la leyenda que el diagrama ya carga rotulada en sus dos zonas y que el `emphasize` nombra entera; ya vivian en notes (merge), y se les sumo "`name` identifica" y "los pasos que sigue el agente" para no perder un matiz. Se conserva en lamina lo unico que el ASCII NO dice: que la `description` activa por sentido y no por palabra clave (el `emphasize` dice que dispara la Skill, no que lo haga de forma semantica). Notes 91w -> 110w, crecieron a proposito. COMPACTAR 7.4 (ex 7.3) SOLO EL TITULO: "Subagentes: delegar sub-tareas en paralelo" (42c) -> "Subagentes: delegar en paralelo" (31c), 2c sobre el techo era el defecto entero; el cuerpo conforma (4 bullets + 1 diagrama, ninguno transcribe el ASCII) y NO se toco; [closed] 2026-06-09 intacto. COMPACTAR 7.5 (ex 7.4) SOLO EL TITULO: "Plugins: empaquetar y distribuir un workflow completo" (53c, el peor de la seccion) -> "Plugins: empaquetar y distribuir" (32c); cae "un workflow completo", que el bullet 1 ya dice mejor con la cita del corpus ("Ship the whole thing"); el cuerpo son 3 bullets, el mas liviano de la seccion, NO tocado. COMPACTAR 7.6 (ex 7.5): "Plugins en una cuenta Team: ciclo de vida" (41c) -> "Plugins en una cuenta Team" (26c), cae "ciclo de vida" que es lo que el diagrama dibuja; salieron los 3 bullets de cierre (marketplace privado ZIP/GitHub, preferencia de instalacion, llega a chat y Cowork con updates sincronizados) = los pasos 2 a 5 del diagrama transcriptos, los cinco nombrados en `emphasize` y `labels`, y ya presentes en notes con las mismas palabras: merge puro, no se agrego una linea a las notes (111w sin cambios); quedan los Owners (que el diagrama no dice) + la entrada al ciclo + el diagrama. L002 intacto en 7.6: las tres fuentes oficiales sin tocar (support 13837433 manage-org-plugins, support 13837440 use-plugins, blog claude.com/blog/cowork-plugins-across-enterprise) y ningun claim sobre Team/Enterprise perdio respaldo ni hedge. Fix autorizado aparte: agregada "(verificado 2026-07-09)" a la fuente support 14729249 de la slide 6.4 (Artifacts y Live Artifacts), el gap L002 que el dispatch de la seccion 6 reporto y con razon no completo; la fecha se confirma desde memory.md round 5 (2026-07-09: locality de Live Artifacts re-verificada, sigue local / no compartible), y ahora matchea el formato de las fuentes de Schedule. Seccion 7 = 1..6 contiguas. Cross-refs: corregido el del scope, 7.3 Content + notes "el `.md` con metadata de la seccion 4" -> seccion 6. Verificado por grep post-renumeracion que ninguna ref viva apunta a slides de la seccion 7 por numero (las refs a Skills/Plugins desde 4.5, 6.1 y Conclusions son a nivel seccion y la 7 sigue siendo la 7); las "slide 7.1/7.2/7.3" en Sources son slides del deck del corpus, no de esta charla, y no se tocan. Podada de Open questions la entrada resuelta (7.2 -> 7.3, seccion 4 -> 6) con la convencion del archivo. Reportado y NO tocado (fuera de scope): el ASCII del mapa en 4.5 dice "seccion 5" en el bloque SKILLS / SUBAGENTES, hoy seccion 7 (territorio del ilustrador) — es el ultimo cross-ref stale vivo fuera del arco narrativo. Arco narrativo de la Agenda dejado stale A PROPOSITO (lo reescribe el dispatch final); su "(7)" ya resolvia y su texto "Cerramos con las piezas avanzadas" quedo alineado con el H1 nuevo sin editarlo. Sin tocar: los ASCII y ascii-notes preexistentes, image refs, claims verificados, atribuciones L002, audit trail [closed] previo, final.md.
  tags: [compact, too-dense, split, slide-content, redundancy, add-visual]
  promoted_to: Lo que ya muestra el visual no se repite en Content
  promoted_at: 2026-08-04
- talk: claude-cowork
  date: 2026-07-15
  location: Conclusions (1-2 -> 1-3) + Agenda (arco narrativo) + Thesis (verificada) + cross-ref en 5.6
  origin: presenter-chat
  feedback: "Slides has too much text. Mix de compactar sin perder el objetivo de la slide y partir en 2 slides. Uno de los feedbacks mas importantes del draft."
  resolution: Ultimo dispatch de contenido de la pasada de densidad: Conclusions + la tejido conectivo del deck (Agenda, Thesis, barrido final de cross-refs). Misma regla que las secciones 1-7: si una linea de Content ya esta en el bloque ASCII o nombrada en el `emphasize` de su ascii-note, baja a Speaker notes. PARTIR Conclusions.1 "El loop completo y la idea para llevarse" (40c; la "y" del titulo era el aviso, otra vez) en "El loop completo de Atlas" (25c) y "La idea para llevarse" (21c). El takeaway estaba enterrado bajo un diagrama de 15 lineas + el recap del arco + una lista de 7 piezas, en la ULTIMA lamina que la audiencia recuerda (principles.md: la ultima slide es un takeaway). Mitad A se queda con el ASCII del loop entero, sin editar, + 2 bullets; quitada la linea "**Las piezas:** Conectores (las manos) · Schedule (corre solo) · ... · Live Artifacts (compartir)", cuya mitad es el ASCII transcripto (el diagrama dibuja Schedule/Skills/conectores/Live Artifact, nombrados en `emphasize`), reemplazada por el complemento honesto del diagrama, que es lo unico que NO dibuja: Instrucciones, el Project con su carpeta, los `.md`, mas Subagentes y Plugins; los roles de las piezas visibles bajan a notes, que ahora las repasan una por una (merge); notes 83w. ACCURACY FIX de paso (L002): la lista vieja decia "Live Artifacts (compartir)" y la 6.4 ensena con fuente oficial (support 14729249, verificado 2026-07-09) que hoy NO son compartibles; la palabra salio y no se reemplazo por otra promesa. Mitad B deliberadamente casi vacia (3 lineas: el arco, la frase ancla verbatim con su fuente, y la pregunta de cierre en su propio renglon, separada del bullet donde venia pegada): es el remate y no se relleno para que parezca sustancial; notes 84w. Los dos arcos reescritos al deck que existe: el de la Agenda ("(4)" enumeraba interfaz/Instrucciones/Projects/`.md`/Schedule/Live Artifacts en una clausula, piezas hoy repartidas entre 4/5/6 -> el salto a Cowork se cuenta en tres tiempos, uno por seccion) y el de Conclusions.2 ("chat de memoria -> conectores -> tareas programadas -> Cowork (`.md`) -> Skills, Subagentes y Plugins" -> "el chat que responde de memoria -> conectores -> tareas programadas -> Cowork (que cambia, tu espacio, trabajar y entregar) -> piezas avanzadas"). Register de round 7 aplicado al texto nuevo del arco: cae "de traer informacion a actuar" (arco de X a Y) y el "(4)" usa el ancla de la sesion verbatim en vez de parafrasearla. COMPACTAR Conclusions.3 (ex Conclusions.2): titulo "Gobernanza y advertencias (antes de Q&A)" (40c) -> "Gobernanza y advertencias" (25c), el parentesis era un aparte de agenda para el presentador y las notes ya lo decian (merge); 6 bullets -> 4, FUNDIENDO los tres que decian lo mismo desde tres angulos (audit trail / no metas PII-NDA / dato regulado, ademas solapados con el beat de seguridad de la 5.5) en uno mas filoso que conserva las tres partes: la razon (sin audit trail, verbatim del corpus), la lista completa (clientes, financieros, PII, NDA) y el remate; ninguno borrado. El reframe al mundo de la gestion del dispatch del frontmatter se conserva casi verbatim ("con informacion de clientes o datos financieros, nada de esto. Cowork no es la herramienta") con PII y NDA sumados: NO se revirtio al encuadre biomedico. Notes 80w -> 127w, crecieron con autorizacion (absorbieron el aparte del Q&A, el matiz "en la superficie equivocada" y la lectura de los guardarrailes de afuera hacia adentro). DIAGRAMA DE GUARDARRAILES EVALUADO Y DESCARTADO (sugerencia del Composer): con el merge la lamina bajo a 4 bullets y la premisa del flag (6 bullets, sobre el techo) desaparecio; las cuatro capas no son concentricas sino filtros independientes y dibujarlas anidadas implicaria una contencion que no existe, que es el defecto exacto que el presentador cazo en la piramide del round 3 ([closed] 2026-06-09 en 4.5); y es la lamina del cierre responsable, donde la gravedad vale mas que la decoracion. Thesis LEIDA Y NO TOCADA: nombra piezas, no secciones, y las cinco que nombra (Instrucciones, Projects, .md, Schedule, Live Artifacts) siguen existiendo y ensenandose en las secciones 5 y 6; su arco chat -> conectores -> tareas programadas -> Cowork sigue mapeando 1/2/3/4-5-6; el claim sobrevive la reestructura intacto. Barrido final de cross-refs por grep sobre el deck entero: TODAS las refs vivas en prosa resuelven; corregida la unica stale encontrada (5.6 notes "Las tres capas de la lamina anterior" -> "del contexto", doblemente rota tras la particion de la ex 5.4). Verificado que las "slide 7.1/7.2/7.3/5.4/3.19/..." en Sources son slides del deck del corpus y no de esta charla: no se tocan. VERIFICADO Y REPORTADO: el ASCII del loop de Conclusions.1 NO esta stale (nombra solo piezas y pasos, sin un numero de seccion ni de slide), asi que el ASCII del mapa en 4.5 (`SKILLS / SUBAGENTES (avanzado, seccion 5)`, hoy 7) queda como el UNICO cross-ref stale vivo del deck: territorio del ilustrador, no editado. Podadas de Open questions las entradas resueltas (arco narrativo, recap de Conclusions, loop ASCII verificado, 5.6) con la convencion del archivo. Sin tocar: ASCII, ascii-notes, image refs, claims verificados, atribuciones L002, audit trail [closed] previo, final.md.
  tags: [compact, too-dense, split, slide-content, redundancy]
  promoted_to: Lo que ya muestra el visual no se repite en Content
  promoted_at: 2026-08-04
- talk: intro-curso-mim
  date: 2026-07-30
  location: Slide "1. Cómo se construye la nota"
  feedback: "Revisar el texto: Misiones resueltas y reflexiones del equipo que entregando a lo largo de la cursada. Presentacion de 5 MIM del profilio por el equipo.  y hacermo mas compacto."
  resolution: Se corrigió la redacción del ítem Portafolio Grupal (errores de tipeo: 'entregando' → 'entregadas', 'profilio' → 'portafolio', '5 MIM' interpretado como '5 minutos' por consistencia con el pitch grupal de la slide 6.1) y se compactó a una sola oración.
  tags: [compact, too-dense, slide-content, wording]
  promoted_to: Lo que ya muestra el visual no se repite en Content
  promoted_at: 2026-08-04
- talk: claude-cowork
  date: 2026-07-31
  location: Slide 6.4 "El mapa: piezas que se apilan" (Sección 6)
  origin: composer-audit
  feedback: "[major] Los nueve sub-bullets (`El chat → respondía solo de memoria`, `Conectores → quiero info real`, …) son el diagrama ASCII transcripto línea por línea: el diagrama ya aparea cada bloque con su frase-problema y ya lleva los marcadores `(visto)` y `<== ACÁ`. El presentador va a leer uno o el otro en voz alta. Sugerido: borrar los nueve sub-bullets, dejar los tres bullets de entrada y el diagrama."
  resolution: "Aplicado tal cual: fuera los nueve sub-bullets bloque↔problema, verificados uno por uno contra el ASCII de 30 líneas que los dibuja (los nueve están, cada uno con su frase-problema a la derecha, y los marcadores `(visto)` / `<== ACA` también). Quedan los tres bullets de entrada (\"bloques que se apilan\", \"el mapa de la charla\", \"cada bloque = un problema conocido\") y el diagrama. La sustancia no se borró: las notes ahora leen el diagrama de abajo hacia arriba (los tres recorridos con su problema, el marcador de \"estamos acá\") y ganan lo que la lámina nunca dijo y el diagrama tampoco, que es a qué sección corresponde cada bloque de arriba (`.md` → 7, Projects e Instrucciones → 8, Skills → 9, Subagentes → 10), útil como promesa de roadmap. Tiempo objetivo sin cambios (~3 min): la lámina es la placa de orientación de la charla y se recorre igual, solo que ahora sobre el diagrama y no leyendo bullets. Sin tocar: el ASCII, su ascii-note, Sources ni el título."
  tags: [redundancy, compact, cut, too-dense, slide-content]
  promoted_to: Lo que ya muestra el visual no se repite en Content
  promoted_at: 2026-08-04
- talk: claude-cowork
  date: 2026-07-31
  location: Slide 7.3 "Trabajar en .md, exportar al final" (Sección 7)
  origin: composer-audit
  feedback: "[major] Seis bullets más un diagrama, y los bullets 1, 4 y 6 repiten las tres etapas del diagrama (fuentes → .md → entrega). Los 6 min son además el slide más largo del deck, empatado. Sugerido: conservar la regla de bolsillo, el claim de que la IA interpreta/edita mejor sobre .md, y el aterrizaje en Faro; la mecánica de fuentes/entrega baja a notes y la carga el diagrama."
  resolution: "Aplicado como se sugirió, 6 bullets → 4. Salieron el bullet 1 (\"la información de trabajo va en archivos .md mientras el trabajo sigue abierto\") y el bullet 4 (\"el entregable se genera una sola vez cuando el trabajo está listo\"): son la caja central y la caja derecha del diagrama, ambas nombradas en el `emphasize` de su ascii-note. Quedan el claim de que la IA interpreta/edita/crea mejor sobre `.md`, el alcance (memoria + archivos de trabajo del Project), la regla de bolsillo VERBATIM y el aterrizaje en Faro. Notes reescritas para absorber las dos etapas con su matiz completo (\"mientras el trabajo sigue abierto\" y el \"una sola vez\" del entregable), con la indicación explícita de recorrer el flujo sobre el diagrama porque la lámina ya no lo dice en texto. HILO DE 11.1 PRESERVADO A PROPÓSITO: la slide sigue enseñando \"se trabaja en .md y al final se exporta al formato de entrega\" y la regla de bolsillo, que es la frase que lo carga (\"se edita en `.md` y se entrega en el formato que pida el jefe\"), quedó intacta en lámina; las notes ahora nombran explícitamente que este es el mecanismo que 11.1 da por enseñado cuando promete el entregable para el jefe. Tiempo 6 → 4 min. Sin tocar: el ASCII, su ascii-note, Sources ni el título."
  tags: [redundancy, compact, cut, too-dense, slide-content, time-budget]
  promoted_to: Lo que ya muestra el visual no se repite en Content
  promoted_at: 2026-08-04
- talk: claude-desktop-chat
  date: 2026-07-31
  location: Slide "4. Las cuatro herramientas de Claude"
  feedback: "Agreguemos un slide que sea de titulo "Claude Desktop Chat". Revisa el texto y hacelo mas compacto."
  resolution: Slide nueva 1.5 'Claude Desktop Chat', en tres bullets compactos (mismo producto, diferencias perifericas, foco en aspectos avanzados) mas la nota de que el core comun hace que todo aplique tambien a Cowork.
  tags: [new-slide, positioning, density]
  promoted_to: Lo que ya muestra el visual no se repite en Content
  promoted_at: 2026-08-04
- talk: claude-desktop-chat
  date: 2026-07-31
  location: Slide "1. La misión, parte 1: Faro en el chat"
  feedback: "Aca borrar todo y solo mencioar que vamos a trabajar en la mission !. Es un slide que da pie a mostrar."
  resolution: Slide reducida a la placa ASCII mas una linea ('Ahora vamos a la mission'); los tres bullets de Faro pasaron a las Speaker notes, que ahora encuadran la lamina como pie para mostrar la consigna en vivo.
  tags: [density, slide-content, divider]
  promoted_to: Lo que ya muestra el visual no se repite en Content
  promoted_at: 2026-08-04
- talk: claude-cowork
  date: 2026-07-31
  location: Slide "3. El mapa: piezas que se apilan"
  feedback: "Pongamos solo la imagen y una nota arriba con sun summary chico."
  resolution: Los tres bullets de Content se reemplazaron por una sola linea de lead ("Cada bloque resuelve un problema conocido y se apila sobre el anterior; cada tarea usa solo los que necesita"), que funde el bullet 1 y el 3. El bloque ASCII y su ascii-note quedaron intactos byte a byte. El bullet 2 (abajo la clase anterior, arriba lo que queda) se absorbio en las Speaker notes, que ya leian el diagrama de abajo hacia arriba y ahora nombran ese corte de entrada; nada fue a Cut material. Tiempo sin cambios, ~3 min.
  tags: [density, visual, compact]
  promoted_to: Lo que ya muestra el visual no se repite en Content
  promoted_at: 2026-08-04
- talk: seguridad-governance-ai
  date: 2026-07-07
  location: Slide "6. El perímetro: de on-prem a la IA"
  feedback: "Borrar este slide. No lo voy a usar."
  resolution: Slide eliminado por completo (Content, Sources, Speaker notes, diagrama ASCII de tres columnas de perímetro).
  tags: [slide-content, remove-slide]
  promoted_to: Borrar es borrar entero: archivo verbatim y barrido de referencias
  promoted_at: 2026-08-04
- talk: seguridad-governance-ai
  date: 2026-07-07
  location: Slide "2. El camino del dato"
  feedback: "Borremos este slide."
  resolution: Slide eliminado por completo (diagrama ASCII propio del camino del dato incluido). Sección "3. Detrás de escena" quedó con un único slide divisor tras esta y la siguiente eliminación — plegada como cierre de la Sección "2. Fundamentos" en lugar de sostenerse como sección propia de un solo slide.
  tags: [slide-content, remove-slide, restructure]
  promoted_to: Borrar es borrar entero: archivo verbatim y barrido de referencias
  promoted_at: 2026-08-04
- talk: seguridad-governance-ai
  date: 2026-07-07
  location: Slide "3. El LLM no corre en tu compu"
  feedback: "Borrar este slide. Ya voy a hablar del mismo."
  resolution: Slide eliminado por completo. Sección "3. Detrás de escena" (ex "El camino del dato" + este slide) quedó sin contenido propio — divisor plegado como cierre de "2. Fundamentos"; goal de esa sección reescrito; MCP pasa a ser la nueva Sección 3.
  tags: [slide-content, remove-slide, restructure, section-goal]
  promoted_to: Borrar es borrar entero: archivo verbatim y barrido de referencias
  promoted_at: 2026-08-04
- talk: seguridad-governance-ai
  date: 2026-07-07
  location: Section "6. Shadow AI"
  feedback: "borrar (sección completa + sus 3 slides hijas: Shadow AI: el riesgo invisible / Consumo vs. enterprise / La jugada del manager)"
  resolution: Sección "6. Shadow AI" eliminada por completo (header + goal + 3 slides). Secciones subsiguientes renumeradas (7→5, 8→6, 9→7, 10→8, 11→9). Callback colgante del dato LayerX en las speaker notes de la Sección "Impacto y responsables" (prometía desarrollo posterior en "Shadow AI") ajustado para no apuntar a una sección inexistente. Contenido de consumo-vs-enterprise no se perdió: equivalente ya cubierto en Mito 1 (rompemitos) y en la mini-checklist del comprador. Tiempo total de la charla ajustado (-8 min aprox.).
  tags: [slide-content, remove-section, restructure, section-goal]
  promoted_to: Borrar es borrar entero: archivo verbatim y barrido de referencias
  promoted_at: 2026-08-04
- talk: intro-curso-mim
  date: 2026-07-16
  location: Section "3. Cronograma"
  feedback: "Borremos este slide."
  resolution: Slide "De un chat a una organización de agentes" eliminada; la Sección 3 queda con 1 slide. Contenido completo archivado en Cut material (lead, diagrama ASCII con su ascii-note, y las 3 misiones con su descripción). El render `images/s3-2-1-chat-delegar-orquestar.png` queda huérfano y NO se borró. Consecuencia gestionada: el arco Chat→Delegar→Orquestar ahora sobrevive solo como texto (objetivo 1 de 2.2) — verificado que se lee bien solo, y reforzado en los speaker notes de 2.2 y 3.1.
  tags: [cut, restructure, visual]
  promoted_to: Borrar es borrar entero: archivo verbatim y barrido de referencias
  promoted_at: 2026-08-04
- talk: intro-curso-mim
  date: 2026-07-30
  location: Slide "5. La IA expande, el juicio sube de precio"
  feedback: "Borrar este slide"
  resolution: Slide eliminada a pedido del presentador. Contenido completo (dos bullets con datos de Microsoft WTI 2026: 66/58 y 50/46/86) archivado en Cut material; la Sección 1 pasa de 9 a 6 slides tras esta y las otras dos eliminaciones de la ronda.
  tags: [slide-content, remove-slide, restructure]
  promoted_to: Borrar es borrar entero: archivo verbatim y barrido de referencias
  promoted_at: 2026-08-04
- talk: intro-curso-mim
  date: 2026-07-30
  location: Slide "6. La tecnología funcionó. El valor no llegó."
  feedback: "Borrar este slide."
  resolution: Slide eliminada a pedido del presentador. Contenido completo (datos de Bain 2026 y el 67/32 de Microsoft WTI 2026) archivado en Cut material.
  tags: [slide-content, remove-slide, restructure]
  promoted_to: Borrar es borrar entero: archivo verbatim y barrido de referencias
  promoted_at: 2026-08-04
- talk: intro-curso-mim
  date: 2026-07-30
  location: Slide "9. Delegar no es abdicar"
  feedback: "Borrar"
  resolution: Slide eliminada a pedido del presentador. Contenido completo (38% human-in-the-loop, Zapier 2026, y la corroboración de Bain en notas) archivado en Cut material; la Sección 1 queda en 6 slides.
  tags: [slide-content, remove-slide, restructure]
  promoted_to: Borrar es borrar entero: archivo verbatim y barrido de referencias
  promoted_at: 2026-08-04
- talk: intro-curso-mim
  date: 2026-07-30
  location: Slide "3. Lo que se llevan"
  feedback: "Borrar este slide."
  resolution: Slide eliminada a pedido del presentador. Contenido completo (4 bullets sobre qué se llevan los alumnos) archivado en Cut material; la Sección 4 queda en 2 slides.
  tags: [slide-content, remove-slide, restructure]
  promoted_to: Borrar es borrar entero: archivo verbatim y barrido de referencias
  promoted_at: 2026-08-04
- talk: intro-curso-mim
  date: 2026-07-30
  location: Slide "1. El portafolio se construye desde el Día 1"
  feedback: "Borrar este slide y seccion."
  resolution: Desambiguado por el presentador: se borró la slide y la sección entera 'Cierre y Portafolios'. Contenido de la slide del portafolio archivado en Cut material. '¿Preguntas?' se convirtió en su propia sección nueva de una sola slide, cerrando el deck. El deck pasa de 6 a 6 secciones (Cierre y Portafolios → Preguntas) y de 16 a 12 slides de contenido tras toda la ronda.
  tags: [slide-content, remove-slide, remove-section, restructure]
  promoted_to: Borrar es borrar entero: archivo verbatim y barrido de referencias
  promoted_at: 2026-08-04
- talk: claude-cowork
  date: 2026-07-30
  location: documento completo
  feedback: "Borrar plugins y Artifacts"
  resolution: Borradas 4 slides: 'Artifacts y Live Artifacts', 'Plugins: empaquetar y distribuir un workflow completo' y 'Plugins en una cuenta Team: ciclo de vida' (con toda la seccion Enterprise), mas 'Schedule en Cowork' (el presentador eligio borrarla al no tener lugar en la estructura nueva). Barrido de rastros: Thesis, arco narrativo de Agenda, mapa de bloques de 6.3 (ASCII sin la banda PLUGINS ni Live Artifacts, Content, ascii-note, Sources, notes), loop ASCII y lista de piezas de Conclusions.1, guardarrailes de Conclusions.2 (plugins verificados -> conectores verificados), como se agrega un subagente (11.1), notes de 10.1 y el walkthrough de la demo (6.4). Verificado: 0 menciones vivas de Plugins/Artifacts fuera del audit trail. Las capturas schedule.png y mockup-tablero.png quedan en disco sin referenciar, por si se reponen.
  tags: [cut, restructure, slide-content]
  promoted_to: Borrar es borrar entero: archivo verbatim y barrido de referencias
  promoted_at: 2026-08-04
- talk: claude-desktop-chat
  date: 2026-07-31
  location: Section "5. Claude in Chrome"
  feedback: "Borrá la slide "Cuidado: prompt injection"."
  resolution: Slide 'Cuidado: prompt injection' eliminada del deck; el contenido completo, su ASCII y su fuente quedaron archivados en Cut material, y el tema sobrevive en las Speaker notes de 5.1 y en el tercer bullet de la lamina de cierre.
  tags: [cut-slide, density]
  promoted_to: Borrar es borrar entero: archivo verbatim y barrido de referencias
  promoted_at: 2026-08-04
- talk: claude-cowork
  date: 2026-07-31
  location: Slide "1. El loop completo de Faro" (Conclusions)
  feedback: "borrar este slide."
  resolution: Borrada y archivada entera en Cut material (Content, el bloque ascii con su ascii-note, Sources y Speaker notes) para poder reponerla tal cual. Conclusions quedo en dos laminas y el deck recupero ~5 min. El arrastre se limpio: las notes de "Lo que se llevan" abrian con "El loop de Faro que se acaba de ver..." y retomaban la pregunta que quedaba abierta ahi, asi que esa apertura se reescribio para llegar desde los Subagentes y la pregunta (que tarea de las que hacen todas las semanas le delegarian a un agente?) se replanteo dentro de la propia lamina antes de bajar la consigna. Tambien se reescribio la transicion de salida de 5.1 y se actualizaron el Narrative arc y las referencias cruzadas en Sources. Con esto el candidato de recorte historico "Conclusions.1 de 5 a 3 min" queda cerrado por via de la eliminacion.
  tags: [delete-slide, time-budget, transitions]
  promoted_to: Borrar es borrar entero: archivo verbatim y barrido de referencias
  promoted_at: 2026-08-04
- talk: claude-cowork-part2
  date: 2026-08-03
  location: Slide "4. Dos tipos de Artifact" (Sección 3)
  feedback: "No veo nigun slide sbore"
  resolution: Nueva lámina «El ciclo de vida de un Artifact» con creación, iteración/versionado, publicación o compartición, apertura y retiro de acceso. Las láminas siguientes separan las restricciones de distribución, los permisos de refresco y las credenciales del visitante.
  tags: [add-slide, slide-content, sources, visual]
  promoted_to: Todo término técnico estrena su propia lámina antes del primer uso
  promoted_at: 2026-08-04
- talk: seguridad-governance-ai
  date: 2026-07-06
  location: Slide "2. PII vs. Personal Data"
  feedback: "Expander en la presentacion la definicion de PII."
  resolution: Definición de PII expandida en lámina: sigla desplegada (Personally Identifiable Information) más ejemplos — nombre, DNI/pasaporte, email, teléfono, foto del rostro, legajo — en bullets y en el diagrama.
  tags: [slide-content, too-vague, rewrite]
  promoted_to: Todo término técnico estrena su propia lámina antes del primer uso
  promoted_at: 2026-08-04
- talk: seguridad-governance-ai
  date: 2026-07-06
  location: Slide "2. GDPR"
  feedback: "Expanding que significa GRPR.,"
  resolution: Sigla desplegada en lámina: GDPR — General Data Protection Regulation (Reglamento General de Protección de Datos, UE, en vigor desde 2018) con una línea de qué es; la extraterritorialidad pasó a su propio bullet; speaker notes ajustadas para leer la sigla en voz alta al abrir.
  tags: [slide-content, terminology, rewrite]
  promoted_to: Todo término técnico estrena su propia lámina antes del primer uso
  promoted_at: 2026-08-04
- talk: seguridad-governance-ai
  date: 2026-07-07
  location: Section "4. MCP y agentes"
  feedback: "Agregar un slide explicando poco mas en detalle que es MCP."
  resolution: Agregado slide 3.2 «MCP, un poco más de cerca» (justo después de «MCP: una API que actúa») — define MCP = Model Context Protocol, estándar abierto 2024 para conectar IA con herramientas/datos externos, sin integraciones a medida por combinación; sin registro dedicado en corpus, contenido de conocimiento general con tono de audiencia no técnica.
  tags: [slide-content, add-slide, expand]
  promoted_to: Todo término técnico estrena su propia lámina antes del primer uso
  promoted_at: 2026-08-04
- talk: seguridad-governance-ai
  date: 2026-07-07
  location: Slide "2. GDPR"
  feedback: "agregar un slide que sea mas claro sobre a quien aplica GDPR."
  resolution: Agregado slide 7.3 «¿A quién aplica GDPR?» justo después de este slide (antes del callback de Samsung) — desarrolla el criterio de aplicabilidad (ubicación del titular del dato, no de la empresa) con tres ejemplos concretos, fundamentado en corpus/gdpr-explicado.md.md.
  tags: [slide-content, add-slide, expand]
  promoted_to: Todo término técnico estrena su propia lámina antes del primer uso
  promoted_at: 2026-08-04
- talk: seguridad-governance-ai
  date: 2026-07-07
  location: Slide "2. Inyección de prompts"
  feedback: "Agregar un slide que introdusca cual y define que es prompt injection."
  resolution: Agregado slide 9.2 «Qué es la inyección de prompts» justo antes de este slide — define el término en lenguaje de manager y la razón estructural (la IA no distingue instrucción de contenido).
  tags: [slide-content, add-slide, expand]
  promoted_to: Todo término técnico estrena su propia lámina antes del primer uso
  promoted_at: 2026-08-04
- talk: seguridad-governance-ai
  date: 2026-07-07
  location: Slide "2. Inyección de prompts"
  feedback: "Agregar un slide con un ejemplo."
  resolution: Agregado slide 9.4 «Un ejemplo concreto» después del slide de directa/indirecta — ejemplo ilustrativo de inyección indirecta vía documento con instrucción oculta, marcado explícitamente como ilustrativo (no sourced a un incidente real documentado en el corpus).
  tags: [slide-content, add-slide, illustrative-example]
  promoted_to: Todo término técnico estrena su propia lámina antes del primer uso
  promoted_at: 2026-08-04
- talk: claude-desktop-chat
  date: 2026-07-31
  location: Slide "1. El chat responde de memoria"
  feedback: "Agreguemos que esto es importante en parte de In-context learning: In-context learning (ICL) es la capacidad de un modelo de lenguaje de adaptar su comportamiento o "aprender" una tarea nueva solo a partir de lo que ve en el prompt — sin que se le actualicen los pesos ni se reentrene."
  resolution: El in-context learning se agrego como cuarto bullet de la slide y como el concepto que da nombre a la seccion Context augmentation, con la definicion del presentador citada en Sources.
  tags: [slide-content, concept-depth]
  promoted_to: Todo término técnico estrena su propia lámina antes del primer uso
  promoted_at: 2026-08-04
- talk: claude-cowork
  date: 2026-07-31
  location: Slide "1. Como se escribe un .md"
  feedback: "Falta realmente un slide antes que introdusca connectando con la necesidad de delegar que el output y que como parte de lo que tenemos en los folders es usualemnte conocimiento/intrucciones, necesitamos un formato que sea efficiente."
  resolution: Lamina nueva 2.1 "Que lee el agente en la carpeta", primera de la seccion, con el resto renumerado (2.1 -> 2.2, 2.2 -> 2.3, 2.3 -> 2.4). Cuatro bullets sin diagrama nuevo: delegar significa que el agente trabaja sobre lo que hay en la carpeta; lo que hay ahi es conocimiento e instrucciones; ese material necesita un formato que lea la maquina; y la idea del LLM wiki. Es la bisagra entre 1.2 (cambio de rol) y la mecanica del .md. Goal de la seccion y Narrative arc actualizados; ~2 min.
  tags: [add-slide, positioning, slide-content]
  promoted_to: Todo término técnico estrena su propia lámina antes del primer uso
  promoted_at: 2026-08-04
- talk: claude-cowork
  date: 2026-07-31
  location: Seccion "3. Projects" (lamina nueva 3.3 "¿Los lee todos?")
  feedback: "Agregar sobre project un slide que resuma esto: Titulo: Cuando le das archivos a la IA, ¿los lee todos? … Subtitulo: Dos formas de trabajar, y cual conviene en cada caso … Si son pocos archivos / Si son muchos archivos (multiplica por 10) / Si ademas queres que trabaje sobre los archivos … Las tres reglas practicas (subi lo que importa; nombres claros; PDFs escaneados) … Notas del orador: la analogia del expediente … Cierre sugerido: 'La calidad de lo que sale depende menos del modelo que de como ordenaste lo que entra.'"
  resolution: Lamina nueva 3.3 "¿Los lee todos?", tercera de la Seccion 3, insertada entre "Conceder una carpeta" (3.2) e "Instrucciones", que se renumero a 3.4; el arco de la seccion queda que es el espacio, como se le da la carpeta, que hace con lo que hay adentro y como se fija su comportamiento. Titulo corto en lamina y el titulo largo del presentador como linea de lead. Content con tres bloques etiquetados (pocos archivos, muchos archivos, trabajar sobre los archivos) mas un grupo aparte de tres reglas practicas con los iconos del presentador (📁 🏷️ 📄). Sin ASCII y sin image ref, por densidad textual. Verificacion de fuentes contra Anthropic Support "Retrieval augmented generation (RAG) for projects" (support 11473015, verificado 2026-07-31): confirmados el cambio automatico de modo al acercarse al limite de la ventana de contexto, el 10x de capacidad y el "no setup required"; NO hay umbral numerico documentado, asi que el deck no lo inventa. Dos claims del pedido se bajaron de tono por exactitud: "consume mucho de tu limite de uso" paso a "ocupar la ventana de contexto entera en cada vuelta" (la doc no habla del plan de uso) y "depende de que la busqueda encuentre lo correcto" salio de la lamina, porque la doc afirma lo contrario ("Response accuracy remains consistent with in-context processing"); la lamina describe solo el cambio de mecanismo y las dos posiciones quedan nombradas en las Speaker notes, con la decision registrada en Open questions. La regla de los PDFs escaneados se conserva con una aclaracion en notes de que aplica sobre todo al material que se carga como base de conocimiento, porque en Cowork el agente puede abrir el PDF con herramientas. Las notes enganchan con 2.1 para que las dos laminas no se pisen (2.1 ensena QUE hay en la carpeta, 3.3 QUE hace la herramienta con eso) y cierran con la analogia del expediente y la frase de cierre del presentador. Actualizados el Goal de la Seccion 3, el Narrative arc y la referencia cruzada 3.3 -> 3.4 de las Sources de Conclusions.2. Tiempo ~3 min: el tally del deck sube de 61,0 a 64,0 sobre un bloque de 60, con dos candidatos de recorte anotados en Open questions.
  tags: [add-slide, slide-content, sources, accuracy, time-budget]
  promoted_to: Todo término técnico estrena su propia lámina antes del primer uso
  promoted_at: 2026-08-04
- talk: claude-cowork
  date: 2026-07-31
  location: Slide "2. Como se escribe un .md" (Seccion 2)
  feedback: "Falta un slide que introdusca que es un MD. Este slide deberia ser un una imagen que muestre como se ve en formato texto y como es la represantacion visual de ese texto. Podes generarla ?"
  resolution: Fusion, elegida por el presentador entre tres opciones. Las ex 2.2 ("Como se escribe un .md", fence markdown con el archivo crudo) y 2.3 ("El mismo archivo, ya formateado", fence ascii con el render) se unieron en una sola lamina, "2. Que es un .md - el texto y lo que se ve", con UN bloque ascii de dos paneles lado a lado unidos por una flecha: a la izquierda LO QUE SE ESCRIBE (el .md crudo) y a la derecha LO QUE SE VE (el mismo archivo formateado), con las etiquetas laterales que atan cada marca a su elemento visual. Ese bloque es el que el pase de Polish renderiza a imagen, asi que la imagen pedida sale de ahi y no de generacion de imagen. Sources fusionadas sin duplicar, notes fusionadas. La Seccion 2 bajo de 4 a 3 laminas y el deck recupero ~2 min. El Goal de la Seccion 2 y el Narrative arc se reescribieron; se barrieron las referencias cruzadas a la numeracion vieja (2.4 -> 2.3). La ex 2.3 quedo archivada entera en Cut material.
  tags: [merge-slides, slide-content, visual, time-budget]
  promoted_to: Todo término técnico estrena su propia lámina antes del primer uso
  promoted_at: 2026-08-04
- talk: claude-cowork
  date: 2026-07-31
  location: Slide "4. Grabar una Skill" (Seccion 4)
  feedback: "Falta un slide que explique somo se usa un skill. Y exsite dos formas: En forma explicita usandolo como command (/) o decide el uso en funcion del prompt."
  resolution: Lamina nueva "2. Como se usa una Skill", ubicada por decision del presentador DESPUES de 4.1 (que es una Skill) y ANTES de los tres caminos de creacion: primero usar, despues fabricar. Cubre los dos modos de invocacion con el hilo generico del deck (informe-mensual sobre notas/): explicito, /informe-mensual; y automatico, "armame el informe de mayo con lo que hay en notas/", donde Claude compara el pedido contra la description de la Skill. De ahi sale el consejo practico: la description no es decoracion, es el disparador. Diagrama ascii nuevo con los dos caminos convergiendo en SKILL EN EJECUCION, pariente visual de las compuertas de 4.3 y 4.5. NIVEL DE CERTEZA DECLARADO: el camino explicito esta verificado de primera mano; el mecanismo de activacion semantica por description lo sostiene hoy solo el deck interno del equipo y no una fuente oficial de producto, asi que quedo marcado como pendiente de verificacion en Sources y en Speaker notes. ~2 min. La Seccion 4 paso a 5 laminas y se barrieron las referencias cruzadas (4.2->4.3, 4.3->4.4, 4.4->4.5, incluida la mencion dentro del ascii-note de Grabar una Skill).
  tags: [add-slide, slide-content, verification-pending]
  promoted_to: Todo término técnico estrena su propia lámina antes del primer uso
  promoted_at: 2026-08-04
- talk: seguridad-governance-ai
  date: 2026-07-06
  location: Slide "2. PII vs. Personal Data"
  feedback: "Es DATOS PERSONALES igual a PI ? Si es asi, dejar todo en ingles por ahora."
  resolution: PII ≠ Personal Data: PII es el subconjunto que identifica directamente (la distinción es el punto del slide y el Mito 4 depende de ella); ambos términos estandarizados en inglés en lámina (PII / Personal Data), prosa en español; diagrama, ascii-note, Mito 4 y goal de la Sección 2 actualizados.
  tags: [slide-content, terminology, rewrite]
  promoted_to: El nombre del producto manda, y el rename se aplica en todo el deck
  promoted_at: 2026-08-04
- talk: hiperparametros-ai
  date: 2026-07-07
  location: Slide "3. Razonamiento: Thinking / Deep Thinking"
  feedback: "Encuadrar el slide de razonamiento (3.3) explícitamente alrededor de los dos modos user-facing 'Thinking' vs 'Deep Thinking' como los rotulan las herramientas, con un baseline 'sin pensar / respuesta directa' como default rápido, mostrando la progresión respuesta directa → Thinking → Deep Thinking; conservar trade-off calidad↔latencia↔costo, guía práctica, fuente al corpus y speaker notes; actualizar el ASCII y su ascii-note; no presentar defaults por versión no verificados como hecho; reflejar la fila de razonamiento en la tabla de bolsillo 3.4."
  resolution: Slide 3.3 retitulado "Razonamiento: Thinking / Deep Thinking"; Content reescrito como progresión de tres escalones (respuesta directa → Thinking → Deep Thinking), product labels en inglés + prosa de negocio en español; trade-off explícito "calidad, latencia y costo suben juntos"; guía "emparejá el modo con la dificultad"; ASCII y ascii-note actualizados a la progresión de tres pasos con ejes calidad/latencia/costo; Sources/speaker notes adaptados manteniendo la cita al corpus (sección "Razonamiento") y hablando en términos generales sin defaults por versión; fila de razonamiento en la tabla de bolsillo 3.4 actualizada al framing Thinking / Deep Thinking.
  tags: [slide-content, terminology, rewrite]
  promoted_to: El nombre del producto manda, y el rename se aplica en todo el deck
  promoted_at: 2026-08-04
- talk: intro-curso-mim
  date: 2026-07-16
  location: Slide "2. Herramientas del Curso"
  feedback: "Estaria bueno que automatizacion es realmente Autonatizacion y Analysis de datos. Burscar en todos lados."
  resolution: "Automatización" → "Automatización y Análisis de Datos" en la slide 4.2, con el body ampliado para nombrar explícitamente el análisis de datos. Grep global aplicado ("buscar en todos lados"): las 2 únicas ocurrencias de la categoría (Content + Sources de la lámina) se actualizaron; "Automatizar" de la slide 1.6 y "Automatizando" del título del Día 2 en 3.1 se dejaron intactos — son otro concepto, no el nombre de la categoría.
  tags: [terminology, slide-content]
  promoted_to: El nombre del producto manda, y el rename se aplica en todo el deck
  promoted_at: 2026-08-04
- talk: claude-cowork
  date: 2026-07-30
  location: Seccion 2
  feedback: "Claude Desktop: el chat deberia ser Claude Chat (Desktop)"
  resolution: Seccion 2 retitulada 'Claude Chat (Desktop)' en el H1 y en la lista de secciones de la Agenda. El arco narrativo no nombraba la seccion, no requirio cambio; el goal de la Seccion 1 conserva 'Claude Desktop' porque ahi se refiere a la aplicacion de escritorio, no a esta seccion.
  tags: [rename]
  promoted_to: El nombre del producto manda, y el rename se aplica en todo el deck
  promoted_at: 2026-08-04
- talk: claude-cowork
  date: 2026-07-30
  location: Seccion 4 / documento completo
  feedback: "Automatización deberia ser Schedule. Usemos schedule en toda la presentation."
  resolution: Seccion 4 retitulada 'Schedule' (H1 + lista de la Agenda + arco narrativo + goal). Terminologia unificada en 29 puntos de prosa viva: Thesis, titulo de la slide 4.1 ('Schedule desde el chat'), la definicion del concepto, el mapa de bloques de 6.3 (Content, caja ASCII 'SCHEDULE' con geometria preservada, ascii-note y notes), el loop de Conclusions ('[Schedule] dispara', arco y lista de piezas), y las notes de 5.1, 6.2 y C.1. Se dejo 'tareas programadas' en dos glosas de Sources que describen productos de terceros (las "tasks" de ChatGPT y la observacion de primera mano en claude.ai): ahi el termino no nombra la feature de Cowork.
  tags: [terminology, rename, slide-content]
  promoted_to: El nombre del producto manda, y el rename se aplica en todo el deck
  promoted_at: 2026-08-04
- talk: claude-cowork
  date: 2026-07-30
  location: Slide 3.3 "MCP: el nombre tecnico de los conectores"
  feedback: "MCP: el nombre tecnico de los conectores va a ser external connectors. Agregar que todos los conectores externos se connectar por MCP protocol."
  resolution: Slide retitulada "External connectors: todo pasa por MCP" y movida al cierre de la seccion (3.8). Content reescrito alrededor de la familia externa: definicion, el hecho nuevo de que todos se conectan por MCP, el ejemplo de flujo reescrito contra un ERP de la empresa (el de MT Newswires paso a 3.7, que es out of the box) y el equipo tecnico que expone un servidor MCP. ASCII conservado con labels actualizados (Connector externo, Servicio CRM/ERP/base) y ascii-note en espejo.
  tags: [rename, move, slide-content, terminology]
  promoted_to: El nombre del producto manda, y el rename se aplica en todo el deck
  promoted_at: 2026-08-04
- talk: claude-cowork
  date: 2026-07-30
  location: Slide 4.1 "Schedule desde el chat"
  feedback: "Schedule desde el chat remente deberia ser Schedule"
  resolution: Slide 4.1 retitulada "Schedule", alineada con el nombre de la seccion. No habia referencias cruzadas al titulo viejo en prosa viva.
  tags: [rename, terminology]
  promoted_to: El nombre del producto manda, y el rename se aplica en todo el deck
  promoted_at: 2026-08-04
- talk: claude-desktop-chat
  date: 2026-07-31
  location: Section "2. Context augmentation"
  feedback: "Esta seccion deberia ser "Context augmentation""
  resolution: Titulo de seccion cambiado a 'Context augmentation' y Goal reescrito alrededor del in-context learning como concepto ordenador.
  tags: [section-title, terminology, restructure]
  promoted_to: El nombre del producto manda, y el rename se aplica en todo el deck
  promoted_at: 2026-08-04
- talk: claude-desktop-chat
  date: 2026-07-31
  location: Section "4. Connectors"
  feedback: "Usemos Connectors en vez de Conectores en toda la presentacion."
  resolution: Terminologia unificada a 'Connector/Connectors' en todo el deck: thesis, agenda, titulos de seccion y slide, Content, ASCII, Sources y Speaker notes.
  tags: [terminology, global-rename]
  promoted_to: El nombre del producto manda, y el rename se aplica en todo el deck
  promoted_at: 2026-08-04
- talk: claude-cowork
  date: 2026-07-21
  location: Slide 5.2 (refinada con captura del producto)
  origin: presenter-chat
  feedback: "Captura del panel Configuracion > Habilidades: Agregar ofrece 'Cree con Claude' / 'Escribe las instrucciones' / 'Subir una habilidad'; skill-creator listada como skill de Anthropic. Aclaracion: subir el ZIP no crea la habilidad, importa una existente."
  resolution: 5.2 reescrita con la evidencia: dos caminos de creacion desde el menu Agregar (Crear con Claude en chat / escribir instrucciones en la UI) + ZIP como importacion de una Skill existente + /skill-creator (skill preinstalada de Anthropic) como camino por chat. Diagrama, ascii-note, Sources (captura 2026-07-21) y notas actualizados; goal de la seccion 5 corregido.
  tags: [accuracy, product-change, slide-content]
  promoted_to: Lámina de captura: la imagen sola, el recorrido hablado
  promoted_at: 2026-08-04
- talk: claude-desktop-chat
  date: 2026-07-31
  location: Slide "4. Las cuatro herramientas de Claude"
  feedback: "Agreguemos otro slide "Chat en Clade desktop y muestra la imagen chat-home.png"
  resolution: Slide nueva 1.6 'El chat en Claude Desktop', con images/chat-home.png como lamina de pantalla.
  tags: [new-slide, visual, screenshot]
  promoted_to: Lámina de captura: la imagen sola, el recorrido hablado
  promoted_at: 2026-08-04
- talk: claude-desktop-chat
  date: 2026-07-31
  location: Slide "1. La misma pregunta, dos modos de responder"
  feedback: "Agregar un slide que muestre webseaerch.png solamente que es un screenshot."
  resolution: Slide nueva 3.2 'La busqueda en pantalla', solo con images/websearch.png y sin texto que compita con la imagen.
  tags: [new-slide, visual, screenshot]
  promoted_to: Lámina de captura: la imagen sola, el recorrido hablado
  promoted_at: 2026-08-04
- talk: claude-desktop-chat
  date: 2026-07-31
  location: Slide "4. El directorio de Connectors"
  feedback: "Mirar el layout de las imagenes. No esta quedando bien."
  resolution: Las dos capturas se separaron en dos slides (4.4 El directorio de Connectors y 4.5 Buscar, conectar y autorizar), una imagen por lamina, para que cada una se lea proyectada.
  tags: [visual, layout, restructure]
  promoted_to: Lámina de captura: la imagen sola, el recorrido hablado
  promoted_at: 2026-08-04
- talk: claude-desktop-chat
  date: 2026-07-31
  location: Slide "6. External connectors: todo pasa por MCP"
  feedback: "Agreguemos un slide como agregar un external connect. Usemos el screenshot custom-connector.png y el texto Y esta tabla:"
  resolution: Dos slides nuevas al final de la seccion 4: 4.7 'Agregar un external connector' con images/custom-connector.png, y 4.8 'Donde buscar servidores MCP publicados' con la tabla de cinco directorios del presentador.
  tags: [new-slide, visual, screenshot, reference-table]
  promoted_to: Lámina de captura: la imagen sola, el recorrido hablado
  promoted_at: 2026-08-04
- talk: claude-desktop-chat
  date: 2026-07-31
  location: Slide "1. Describir una vez, que corra sola"
  feedback: "Agregar un slide con el screenshot schedule.png que es que muestra donde esta y como clearlo."
  resolution: Slide nueva 6.2 'Donde vive el Schedule', con images/schedule.png; la vieja 6.2 paso a 6.3.
  tags: [new-slide, visual, screenshot]
  promoted_to: Lámina de captura: la imagen sola, el recorrido hablado
  promoted_at: 2026-08-04
- talk: claude-cowork
  date: 2026-07-31
  location: Slide "4. Demo: la interfaz de Cowork"
  feedback: "Esot no va a ser demo en vivo sino un screenshot es cowork.png. Mira como hacemos lo mismo en la presentacion con otros screenshots"
  resolution: La lamina dejo de ser un corte a demo en vivo. Retitulada "Donde se empieza en Cowork"; el image ref paso de screenshot-cowork-tab.png (interfaz vieja) a images/cowork.png (captura propia de la interfaz actual, con + New, el toggle Chat/Cowork y Project or folder circulados). Content reescrito con el patron de las otras laminas de screenshot del deck (3.2, 4.2, 4.3): un bullet antes de la captura y tres despues, nombrando lo que esta circulado. El banner ASCII DEMO TIME y su ascii-note quedaron archivados en Cut material. Sources ahora citan la captura propia; el corpus queda solo para el beat de control. Las notes reencuadran la Mision 0 como demo opcional. Tiempo de ~6 min a ~2 min. Precaucion de exactitud: la lamina no afirma cual es el modo por defecto (la captura vieja decia Ask, la nueva dice Auto); queda anotado en Open questions para confirmar contra la app.
  tags: [visual, screenshot, restructure, rename, accuracy, time-budget]
  promoted_to: Lámina de captura: la imagen sola, el recorrido hablado
  promoted_at: 2026-08-04
- talk: claude-cowork
  date: 2026-07-31
  location: Slide "4. Instrucciones: el contrato de trabajo" (lamina de concepto tras el split)
  feedback: "Y agrega el screenshot instructions.png ramplazando documentation-only"
  resolution: La captura images/instructions.png (verificada en disco antes de escribir la ref, 347 KB) entro en la lamina de concepto 3.4 con el patron de las otras laminas de screenshot del deck (3.2, 4.2, 4.3): bullets antes de la captura y bullets despues. El bloque de texto que ocupaba ese lugar no se borro, se mudo entero a la lamina nueva 3.5 con su hint documentation-only intacto. La captura muestra el panel derecho de un Project en la app de escritorio con Instructions rodeado en violeta y debajo Memory, Context (con la carpeta concedida) y Scheduled, asi que no solo ubica las Instrucciones: muestra las tres capas que enumera 3.1 y la carpeta que trata 3.2. Eso se aprovecho en el alt text, en las Sources (entrada nueva de captura propia) y en las Speaker notes, que la usan para cerrar las dos laminas anteriores antes de entrar al ejemplo. Dos cosas quedaron anotadas en Open questions: (a) el idioma mezclado de las capturas, esta en ingles ("Instructions") y las de la Seccion 4 en espanol ("Habilidades"), con la opcion de nombrarlo al pasar (ya esta en las notes de 3.4) o unificar el idioma de la app y resacarlas; y (b) que al mostrar el panel de contexto entero se solapa con context.png, que ya esta en 3.2, con tres opciones para decidir con el presentador (dejar las dos y decir el enganche, sacar context.png de 3.2, o recortar instructions.png al bloque de Instructions).
  tags: [add-visual, visual, slide-content]
  promoted_to: Lámina de captura: la imagen sola, el recorrido hablado
  promoted_at: 2026-08-04
- talk: claude-cowork
  date: 2026-07-31
  location: Slide "4. Donde se empieza en Cowork" (Seccion 1)
  feedback: "solo deja la imagen, no pongas el texto."
  resolution: El Content quedo con la sola referencia a images/cowork.png. Los cuatro bullets (+ New, el toggle Chat/Cowork, Project or folder y el selector de modo) bajaron a las Speaker notes, fundidos con lo que ya estaba ahi y sin perder informacion ni el cuidado sobre el modo por defecto. Sources sin cambio. Tiempo objetivo sin cambio (~2 min): la lamina ya era de apoyo visual y ahora todo el recorrido va hablado sobre la captura.
  tags: [slide-content, visual, trim]
  promoted_to: Lámina de captura: la imagen sola, el recorrido hablado
  promoted_at: 2026-08-04
- talk: claude-cowork
  date: 2026-07-09
  location: Slide "1. Tareas programadas desde el chat" (seccion 3)
  origin: presenter-chat
  feedback: "hay tareas programadas en claude.ai en el navegador, lo estoy usando ahora"
  resolution: Slide 3.1 reescrita con Claude como ejemplo de primera clase junto a ChatGPT; tareas programadas en claude.ai desde el navegador, corren en la nube (sin compu prendida), beta con rollout desde julio 2026 empezando por Max. Removido el hedge que remitia "la forma Claude" a Cowork. Atribucion triple per L002: observacion firsthand del presentador + release notes oficiales (12138966, verificadas 2026-07-09) + TechCrunch 2026-07-07 (encuadre de terceros). Slug de ChatGPT tasks corregido al canonico 10291617-tasks-in-chatgpt.
  tags: [accuracy, sources, slide-content]
  promoted_to: toda-cifra-de-terceros-se-verifica-contra-la-fuente-primaria
  promoted_at: 2026-08-11

- talk: claude-cowork
  date: 2026-07-09
  location: Slide "11. Schedule en Cowork" (seccion 4)
  origin: presenter-chat
  feedback: "El hecho round-3 'Schedule corre LOCAL (compu despierta + app abierta), NO en la nube' quedo desactualizado: desde 2026-07-07 las tareas programadas corren remoto/en la nube, sin dispositivo online (beta, Max primero)."
  resolution: ACCURACY FIX en 4.11: Content reescrito ("Corren en la nube desde julio 2026"; laptop apagada SI genera el reporte; planes pagos; beta rollout Max-first; nota de que la limitacion vieja ya no aplica); Speaker notes y Sources actualizadas (13854387 re-fetcheada 2026-07-09: "Scheduled tasks run remotely... even when your computer is asleep or the Claude Desktop app is closed"; + release notes 12138966 + TechCrunch; caveats del corpus marcadas desactualizadas). Grep por otros claims "corre local": solo quedan el [closed] historico (audit trail, intacto) y la locality de Live Artifacts en 4.12, claim distinto RE-VERIFICADO vigente contra 14729249 el 2026-07-09 (vigilancia anotada en Open questions).
  tags: [accuracy, sources, slide-content]
  promoted_to: toda-cifra-de-terceros-se-verifica-contra-la-fuente-primaria
  promoted_at: 2026-08-11

- talk: claude-cowork
  date: 2026-07-09
  location: Slide "5. Los conectores tambien actuan" (seccion 2)
  origin: presenter-chat
  feedback: "ya esta chequeado lo del calendario"
  resolution: Accion de Calendar (agendar/crear eventos) marcada como verificada de primera mano por el presentador (2026-07-09) en Sources y Speaker notes de 2.5; sumadas dos fuentes oficiales verificadas que respaldan la capacidad ejecutiva general (11175166 "access and take action in these services"; modelcontextprotocol.io "take actions on your behalf"). Hedge conservado SOLO para tickets y mensajes (sin verificacion por conector). Open question actualizada al estado por-accion.
  tags: [accuracy, sources]
  promoted_to: toda-cifra-de-terceros-se-verifica-contra-la-fuente-primaria
  promoted_at: 2026-08-11

- talk: claude-cowork
  date: 2026-07-09
  location: Open questions (URLs round 4)
  origin: presenter-chat
  feedback: "Re-verificar las 6 URLs pendientes de round 4 ahora que volvio el acceso web; si alguna 404ea o contradice la slide, corregir y reemplazar la fuente."
  resolution: Las 6 verificadas el 2026-07-09: 4 OK sin cambios (web search 10684626; custom connectors 11175166; modelcontextprotocol.io; ChatGPT search 9237897 — corroborado via busqueda por 403 anti-bot del fetch directo); 2 corregidas/reemplazadas (claude.com/directory -> claude.com/blog/connectors-directory + support 11176164, por login-gate; slug de ChatGPT tasks -> 10291617-tasks-in-chatgpt). Citas de slides 2.1/2.2/2.4 actualizadas con quotes y fecha de verificacion; entradas de Open questions marcadas resueltas en draft y memory.
  tags: [sources, accuracy]
  promoted_to: toda-cifra-de-terceros-se-verifica-contra-la-fuente-primaria
  promoted_at: 2026-08-11

- talk: claude-cowork
  date: 2026-07-09
  location: Slide "1. Tareas programadas desde el chat" + nueva "2. ¿Donde corre tu tarea?" (seccion 3) y "11. Schedule en Cowork" (seccion 4)
  origin: presenter-chat
  feedback: "La parte de schedule hay que expandir. Sobre todo con temas como tengan en cuenta que la computadora este prendida etc."
  resolution: Expandido en slide NUEVA 3.2 '¿Donde corre tu tarea? Local vs nube' (para mantener 3.1 compacta): ambas realidades — nube beta desde jul-2026 (rollout gradual, Max primero) Y modo local mientras no llegue (compu prendida + app abierta; apagada/suspendida => se saltea y corre al volver; ojo notebooks que se suspenden); excepcion documentada: tareas con archivos/apps locales corren local SIEMPRE. ASCII nuevo de bifurcacion '¿donde corre?' con ascii-note. Moraleja: 'antes de confiarle algo, sabe DONDE corre'. 4.11 sincronizada con el mismo marco (cross-ref 3.2 + matiz Cowork: usa archivos locales => corre local => planifica con la compu prendida) y con la quote de la excepcion sumada a Sources. Comportamiento 'se saltea y corre al volver' atribuido a la version anterior del articulo 13854387 (la actual ya no lo detalla) segun L002. Caveat de aprobacion/review de acciones NO agregada: los docs verificados no la documentan.
  tags: [slide-content, accuracy, sources, expand, add-slide, add-visual]
  promoted_to: toda-cifra-de-terceros-se-verifica-contra-la-fuente-primaria
  promoted_at: 2026-08-11

- talk: claude-cowork
  date: 2026-07-15
  location: Slide 4.5 ("Bloques que se apilan") -> bloque ASCII del mapa
  origin: presenter-chat
  feedback: "El ASCII del mapa manda al publico a la seccion equivocada: dice 'seccion 5' para Skills/Subagentes y hoy esa seccion es la 7. Arreglalo en el draft antes del freeze, no en el render."
  resolution: Ultima escritura de contenido a `draft.md` antes del freeze de Step 6. Corregida la etiqueta del bloque `SKILLS / SUBAGENTES` en el ASCII del mapa: `(avanzado, seccion 5)` -> `(avanzado, seccion 7)`. Es el ultimo cross-ref stale de la renumeracion de round 8 (la ex-seccion 5 "Advanced" es hoy la 7 "Piezas avanzadas") y el unico que vivia dentro de un diagrama, razon por la que los ocho dispatches del pase de densidad lo reportaron sin tocarlo: tenian instruccion de no editar ASCII. Se arreglo en `draft.md` y no en `final.md` ni en el SVG porque una etiqueta con el numero de seccion equivocado es un defecto de contenido de Step 4, no de renderizado (principles.md: el renderer nunca arregla contenido); un fix aguas abajo lo taparia y volveria en cada re-render. Sustitucion de un solo caracter, mismo ancho: verificado post-edit que las 28 lineas de la caja siguen midiendo 84 caracteres y que los bordes `||` y `+===+` no se movieron; cero cambio de geometria. El `ascii-note` se reviso y no requeria cambios: `intent`, `emphasize` y `labels` nombran Skills/Subagentes como bloque de la pila pero no citan ningun numero de seccion. Barrido independiente de los 17 bloques ASCII del deck y sus notes (extraidos por tag de fence, no por heuristica): no queda ninguna otra referencia stale a seccion o slide dentro de un diagrama; los unicos numeros en otros bloques son horas ("lunes 8:00"), pasos de un procedimiento, "CAMINO 1/2", "(1 clic)" y "~40 anios", ninguno un cross-ref. Confirma independientemente el reporte del dispatch final: era el unico stale vivo, y ya no queda ninguno en el deck, ni en prosa ni en diagrama. Podada la entrada de Open questions que lo flageaba, con la convencion de tachado del archivo. Sin tocar: el resto del ASCII, el ascii-note, image refs, claims verificados, atribuciones L002, audit trail [closed] previo.
  tags: [accuracy, visual, slide-content]
  promoted_to: toda-cifra-de-terceros-se-verifica-contra-la-fuente-primaria
  promoted_at: 2026-08-11

- talk: intro-curso-mim
  date: 2026-07-16
  location: Slide "4. El valor no llegó solo"
  feedback: "Borrar este slide. Podriamos remplazar esto con un slide de mas el impacto en el usu.y eficiencia. Algo que sean numeros."
  resolution: Slide "El manager es la palanca" reemplazada por la nueva 1.4 "El valor no llegó solo", con números verificados de Bain (37% apuntaba a recortar 11%–20% vs. casi 40% *de los que midieron resultados* en 0%–10%; 90% aumenta el presupuesto igual) y su tesis: "la tecnología funcionó, el valor no llegó — el arreglo es organizacional, no tecnológico". Atribución visible en lámina ("Bain 2026"); canónica en Sources: Bain Automation and AI Pathfinder Survey 2026 (n=951). Se conservó el 67/32 de Microsoft como bisagra hacia el manager (a confirmar); los +17/+22/+30 de People Science se cortaron a Cut material por densidad. Ninguna cifra fabricada llegó a lámina.
  tags: [slide-content, accuracy, sources, rewrite]
  promoted_to: toda-cifra-de-terceros-se-verifica-contra-la-fuente-primaria
  promoted_at: 2026-08-11

- talk: claude-cowork
  date: 2026-07-16
  location: Slides 1.1, 2.1, 2.2, 2.3, 2.5
  origin: presenter-chat
  feedback: "Correcciones s1-s2: 'la charla arranca ahi' slop; 'fecha de corte'->'fecha de entrenamiento'; 'se activa con un clic' es slop y mentira; 'la distincion de la charla' no se entiende; AHORA en minuscula; MCP redefinido; permisos en vez de 'borrador antes que envio'."
  resolution: Aplicado inline: fecha de entrenamiento en bullet+diagrama+notas; "Se activa a través de la biblioteca de conectores. Muchos requieren autenticación."; "Dos modos de responder:"; "busca información real, actualizada"; MCP = "el nombre técnico que se le da a los conectores..."; cierre de 2.5 = cuidado con autorizaciones + mail automático sin revisión humana.
  tags: [style, accuracy, terminology, rewrite]
  promoted_to: toda-cifra-de-terceros-se-verifica-contra-la-fuente-primaria
  promoted_at: 2026-08-11

- talk: claude-cowork
  date: 2026-07-16
  location: Slides 3.1, 3.2
  origin: presenter-chat
  feedback: "Tarea programada = prompt que se ejecuta automaticamente en momento preestablecido y frecuencia definida; sacar 'suscribirse a una respuesta'; sacar 'mientras la nube no llega'; 'sin la computadora prendida'; que significa 'las notebooks se suspenden solas'?"
  resolution: Definición reemplazada; bullet de suscripción eliminado; nube = "corre sin la computadora prendida"; Local sin la cláusula temporal; "notebooks" -> "laptops" en bullet, diagrama y notas (ambigüedad con notebooks de código).
  tags: [terminology, accuracy, rewrite]
  promoted_to: toda-cifra-de-terceros-se-verifica-contra-la-fuente-primaria
  promoted_at: 2026-08-11

- talk: claude-cowork
  date: 2026-07-21
  location: Nueva slide 5.2 + 5.1 adelgazada + Open questions
  origin: whatsapp-paulo
  feedback: "Se perdio como se crea un skill. En Cowork tenes que usar /create-skill si o si... hay cosas que se crean desde la UI... falta la lista de comandos /." (presentador confirma 2026-07-21: Cowork incluye slash commands reducidos, /skill-creator entre ellos)
  resolution: Nueva 5.2 'Como se crea una Skill en Cowork': /skill-creator como camino principal (guia y revisa el SKILL.md), ZIP desde la UI como alternativa, tip de tipear / para listar comandos, Code execution y trampa del Save; diagrama de compuerta actualizado. 5.1 queda conceptual. Watch item reescrito: confirmar lista de comandos, existencia de /skill-optimizer y si el camino por comando tambien exige Save.
  tags: [accuracy, add-slide, product-change, verify]
  promoted_to: toda-cifra-de-terceros-se-verifica-contra-la-fuente-primaria
  promoted_at: 2026-08-11

- talk: claude-cowork
  date: 2026-07-21
  location: Slide 6.1 + goal seccion 6
  origin: presenter-chat
  feedback: "'Regla de una linea: chico y visible -> Skill. Grande o ruidoso -> Subagente' es AI slop y ademas la regla esta mal: skills y subagentes no son disjuntos (una skill puede usar un subagente y al reves). Directamente no los compares ni aclares que oscurece."
  resolution: Bullet eliminado de 6.1; goal de la seccion 6 sin la comparacion; notas reescritas (el subagente se ensena por su uso, sin oponerlo a Skills). Regla nueva en desrobotizar/reglas-propias: "Nada de reglas de dedo con flechas ni falsas dicotomias".
  tags: [accuracy, slop-pattern, slide-content]
  promoted_to: toda-cifra-de-terceros-se-verifica-contra-la-fuente-primaria
  promoted_at: 2026-08-11

- talk: claude-cowork
  date: 2026-07-30
  location: Section "1. Advance Chat: el chat de uso diario, llevado más lejos"
  feedback: "Vamos a agregar una slide sobre Claude and Antropic."
  resolution: Agregada nueva slide 'Claude y Anthropic' (Apertura, slide 2) con 3 bullets verificados: fundacion en enero de 2021 por Dario y Daniela Amodei y equipo ex-OpenAI, mision de desarrollo responsable de IA como Public Benefit Corporation, y Claude como familia de modelos bajo el criterio util/inofensivo/honesto. Se consolidaron los dos bullets casi duplicados del presentador sobre la fundacion en uno solo. Fuentes: company page oficial de Anthropic + Wikipedia (verificado 2026-07-30).
  tags: [add-slide, accuracy, sources, compact]
  promoted_to: toda-cifra-de-terceros-se-verifica-contra-la-fuente-primaria
  promoted_at: 2026-08-11

- talk: claude-cowork
  date: 2026-07-30
  location: Section "1. Advance Chat: el chat de uso diario, llevado más lejos"
  feedback: "Vamos a agregar tambien un slide sobre Claude tools y los sabores que tiene. cual es el uso de cada uno y audiencia."
  resolution: Agregada nueva slide 'Los sabores de Claude' (Apertura, slide 3): Claude Code (developers), Claude Cowork (knowledge workers, angulo de esta charla), Claude Chat/Web (uso diario, cualquier usuario) y Claude Design (research preview abril 2026, para quien no tiene formacion de diseno); corregido el nombre 'Claude Designer' del borrador del presentador a 'Claude Design', el nombre real y verificado del producto (fuente: anuncio oficial de Anthropic, abril 2026).
  tags: [add-slide, accuracy, sources]
  promoted_to: toda-cifra-de-terceros-se-verifica-contra-la-fuente-primaria
  promoted_at: 2026-08-11

- talk: claude-cowork
  date: 2026-07-30
  location: Slide 3.2 "El primer conector: busqueda web"
  feedback: "Agregar un slide con 4 casos  Claude In Chrome es util."
  resolution: Slide nueva 3.5 "Cuando sirve Claude in Chrome" con cuatro casos elegidos para perfil de gestion (cargar datos en un CRM/ERP web, comparar proveedores entre pestanas, coordinar agenda y correo, relevar un portal que no exporta), mas el cuidado de seguridad que pidio el presentador: prompt injection, con las recomendaciones oficiales (sitios confiables, perfil de navegador separado, revision humana antes de aprobar). Citado support 12902428 "Use Claude in Chrome safely", que documenta el riesgo como abierto ("the chances of an attack are still non-zero"). Los cuatro casos se atribuyen como adaptacion del presentador, no como casos publicados por Anthropic.
  tags: [add-slide, slide-content, audience, sources, accuracy]
  promoted_to: toda-cifra-de-terceros-se-verifica-contra-la-fuente-primaria
  promoted_at: 2026-08-11

- talk: claude-cowork
  date: 2026-07-30
  location: "deck-wide (Tiempo objetivo, todas las slides)"
  feedback: "[Composer audit, blocker 3 - time budget] El dispatch del orquestador daba como baseline actual ~155 min con Seccion 3 en 42, Seccion 1 en 11.5 y la slide 2.1 en 6 min; re-sumar el draft.md actual antes de cortar."
  resolution: "Re-sumado el draft.md ACTUAL (no el baseline recibido): total real previo a esta ronda = 129.5 min (Seccion 1 = 6, Seccion 2 = 6 [2.1 = 4], Seccion 3 = 25, Seccion 4 = 8, Seccion 5 = 2, Seccion 6 = 23, Seccion 7 = 12, Seccion 8 = 17, Seccion 9 = 13.5, Seccion 10 = 7, Seccion 11 = 2, Conclusions = 8). Las Secciones 1 y 3 y la slide 2.1 ya estaban en o por debajo del target del audit (6<7, 25<26, 4=4) — no se tocaron, para no recortar contenido que no lo necesitaba. Se aplicaron los recortes reales a Seccion 6 (23 a 18), Seccion 8 (17 a 11), Seccion 10 (7 a 4) y slide 9.2 (6 a 5). Nuevo total real: 114.5 min, dentro de la clase de 120 min. Discrepancia entre el baseline del dispatch y el draft.md real reportada al orquestador para reconciliar con el historial de forks paralelos en memory.md."
  tags: [time-budget, accuracy]
  promoted_to: toda-cifra-de-terceros-se-verifica-contra-la-fuente-primaria
  promoted_at: 2026-08-11

- talk: claude-cowork
  date: 2026-07-31
  location: Sección 6 "Claude Cowork" (numeración de slides)
  origin: presenter-chat
  feedback: "La sección 6 tiene dos slides numeradas ## 2 ('La nueva habilidad base' y 'De chatear a delegar'); debe leerse 1, 2, 3, 4, 5."
  resolution: Renumeradas las tres slides posteriores al duplicado, sin tocar contenido: "De chatear a delegar" 2 → 3, "El mapa: piezas que se apilan" 3 → 4, "Demo: la interfaz de Cowork" 4 → 5. Barrido de referencias cruzadas en Open questions: tres menciones a "slide 6.4" (Demo/screenshot-cowork-tab, stub pendiente, banner DEMO TIME) reapuntadas a 6.5, y la referencia al mapa de la charla "(6.3)" a 6.4. La numeración de slides ahora es contigua dentro de las 11 secciones y de Conclusions.
  tags: [accuracy, restructure]
  promoted_to: toda-cifra-de-terceros-se-verifica-contra-la-fuente-primaria
  promoted_at: 2026-08-11

- talk: claude-cowork
  date: 2026-07-31
  location: Slide 10.1 "Subagentes: varios trabajando a la vez" (Sección 10)
  origin: composer-audit
  feedback: "[blocker 1] El bullet 'Se agrega como una Skill … se le pide a Claude y se gestiona en Customize' afirma como hecho la creación de subagentes por el usuario en Cowork. El propio registro citado dice lo contrario (corpus/agentic-ai-deck.zip.md: 'Cowork subagents are coordinated under the hood — no manual /agents config exposed in the GUI', repetido en la matriz 4.10 con Cowork ⚠️). La otra fuente, code.claude.com/docs/en/sub-agents, es documentación de Claude Code, no de Cowork. Las Open questions del propio deck registraban que la creación a pedido en Cowork 'no está verificada de primera mano'."
  resolution: "Un intento de verificación por L002 antes de reescribir (búsqueda restringida a support.claude.com, claude.com y anthropic.com): no apareció ninguna fuente oficial que documente creación o configuración de subagentes en Cowork; todo lo hallado es de Claude Code, el Agent SDK o la plataforma. Se aplicó la versión que sostiene el corpus. El bullet del 'cómo se agrega' se reemplazó por dos: 'No se configuran a mano: los coordina Claude solo, según la tarea. No hay panel de subagentes en Cowork' y uno accionable, 'pedir el trabajo en partes separables, que es lo que habilita el paralelo'. Se conservó el valor de la slide (qué es un subagente, contexto aislado, resumen, el fan-out de las 8 propuestas) y el bloque ASCII, intactos. El Goal de la Sección 10 pasó de 'cómo se agrega' a 'cómo aparece en Cowork'. Sources: la cita del corpus ahora nombra explícitamente la frase 'under the hood' como evidencia sobre Cowork, y la doc de Claude Code quedó etiquetada como documentación de Claude Code usada solo para el concepto general, con la aclaración de que /agents y .claude/agents/ no están expuestos en Cowork y no se citan como evidencia sobre Cowork. Speaker notes reescritas para que el presentador no enseñe el claim retirado y tenga respuesta si le preguntan por configurarlos. La entrada de Open questions se reescribió: el deck ya no hace la afirmación, y queda como watch item qué habría que verificar de primera mano si el presentador quiere demostrar el bonus M6."
  tags: [accuracy, sources, slide-content]
  promoted_to: toda-cifra-de-terceros-se-verifica-contra-la-fuente-primaria
  promoted_at: 2026-08-11

- talk: claude-cowork
  date: 2026-07-31
  location: Slide 11.1 "La misión, parte 2: Faro en Cowork" (Sección 11)
  origin: composer-audit
  feedback: "[blocker 2] La misión promete un entregable que la clase nunca enseña: el Milestone 5 de missions/CoWork/mission.md pide generar el tablero del jefe, pero el deck cortó las slides de Artifacts y Live Artifacts (Cut material, 2026-07-30) y ya no menciona ningún tablero; el loop de Conclusions termina en el borrador de Gmail. Opción (a) sugerida: nombrar el entregable en 11.1 y apuntarlo al mecanismo que el deck ya enseña."
  resolution: "Aplicada la opción (a), solo del lado del deck (mission.md no se tocó: el presentador lo va a reescribir aparte, y el deck debe quedar consistente sea cual sea el resultado). Se agregó un bullet a 11.1, FUERA del bloque ASCII para no romper el gemeleo con 5.1: 'El entregable final es el tablero para el jefe: se arma en .md y se exporta al formato de entrega, con el flujo de la sección 7'. Es un puntero a lo que la slide 7.3 ya enseña (se edita en .md, se entrega en el formato que pida el jefe, 'generame el entregable'), no una pieza nueva: 11.1 sigue siendo una placa divisoria, sin ASCII nuevo y sin cambios de geometría. Speaker notes de 11.1 ampliadas para que el presentador nombre el entregable y diga de dónde sale. Verificado que las dos placas de misión siguen siendo gemelas byte a byte salvo las cuatro cadenas intencionales."
  tags: [accuracy, slide-content, roadmap]
  promoted_to: toda-cifra-de-terceros-se-verifica-contra-la-fuente-primaria
  promoted_at: 2026-08-11

- talk: claude-cowork
  date: 2026-07-31
  location: Slide Conclusions.2 "Antes de cerrar: cuidados"
  origin: composer-audit
  feedback: "[major] Seis bullets densos sin visual, en el slide que carga la carga ética de la charla — exactamente donde la audiencia debería estar leyendo menos y escuchando más. Aparte, \"Cowork no tiene audit trail\" se afirma como hecho de producto pero se apoya solo en `corpus/agentic-ai-deck.zip.md` (un deck interno de junio de 2026), sin fuente oficial de Anthropic, y es el tipo de claim que una audiencia de escuela de negocios puede repetir en el trabajo. Sugerido: partir en dos slides, o cortar a tres bullets y el resto a notes; y o bien sourcear el claim del audit trail contra doc oficial, o reencuadrarlo como \"esta charla lo trata como no auditable\" con la atribución al deck interno visible."
  resolution: "Elegida la opción de CORTAR A TRES (no el split): el deck ya está ajustado de tiempo y este es el cierre, que gana si se habla en vez de leerse. 6 bullets → 3. Quedan: toda salida es un borrador, la prohibición de datos (clientes / financieros / PII / NDA) con su razón, y las capas de guardarraíles. Bajaron a notes la reproducibilidad (prompt + entradas + salidas juntos) y el \"en el trabajo real, sin aprobación del área correspondiente\", ambos con su texto completo. Tiempo 3 → 2 min. VERIFICACIÓN DEL CLAIM DE AUDIT TRAIL (un intento por L002, restringido a support.claude.com / claude.com / anthropic.com): SÍ apareció fuente oficial, y CONTRADICE la afirmación plana del deck interno. Dos artículos, ambos verificados 2026-07-31: support 13364135 (Use Claude Cowork safely) dice \"Cowork activity is not captured in the Compliance API at this time. Team and Enterprise owners can stream Cowork events to your SIEM and observability tools through OpenTelemetry\"; support 14477985 (Monitor Claude Cowork activity with OpenTelemetry) documenta el registro completo (prompts, tool/MCP calls con parámetros, acceso a archivos, skills y plugins, decisiones de aprobación humana, requests y errores, todo ligado por un `prompt.id`), disponible solo en planes Team y Enterprise, con Claude Desktop 1.1.4173+, y con la salvedad de que \"Events are only exported when an admin configures an OTLP endpoint. No data flows by default.\" Así que el claim se reescribió con el matiz real en vez de reencuadrarse como opinión de la charla: la lámina ahora dice que la actividad de Cowork no queda en el registro de auditoría estándar, que solo hay rastro si la organización lo configura aparte (Team/Enterprise) y que por defecto no se registra nada — la advertencia sobrevive entera y además es más útil para esta audiencia, porque en una cuenta personal el rastro directamente no existe. Sources: agregadas las dos fuentes oficiales con su cita verbatim y su fecha de verificación; la cita del deck interno se conserva pero etiquetada como corregida contra ellas, sin borrar el rastro. Notes reescritas para que el presentador diga bien el matiz (Compliance API vs. OpenTelemetry, planes, opt-in del administrador) y no repita el claim viejo, y se les puso al frente que en esta lámina la audiencia tiene que escuchar y no leer. Nueva entrada en Open questions con la corrección, la evidencia y el watch item (\"at this time\" sugiere que puede cambiar; re-verificar antes de la clase). Título \"Antes de cerrar: cuidados\" (25c) intacto."
  tags: [compact, cut, too-dense, accuracy, sources, slide-content, time-budget]
  promoted_to: toda-cifra-de-terceros-se-verifica-contra-la-fuente-primaria
  promoted_at: 2026-08-11

- talk: claude-desktop-chat
  date: 2026-07-31
  location: Slide "3. Out of the box y externos"
  feedback: "Agregar que los out of the box estan curados por Anthropic"
  resolution: La curacion de Anthropic entro como bullet propio en el Content, como linea nueva en el ASCII (CURADOS por Anthropic / SIN curacion), en las Speaker notes y en la cita de Sources por contraste con 'not been verified by Anthropic'.
  tags: [slide-content, accuracy, trust]
  promoted_to: toda-cifra-de-terceros-se-verifica-contra-la-fuente-primaria
  promoted_at: 2026-08-11

- talk: claude-cowork
  date: 2026-07-31
  location: Slide "1. Como se escribe un .md"
  feedback: "Agregar https://www.mindstudio.ai/blog/andrej-karpathy-llm-wiki-knowledge-base-claude-code como link para mas detalles."
  resolution: El link entro como primera fuente de la lamina nueva 2.1, con la atribucion desagregada: el post es del equipo de MindStudio (6 de abril de 2026) y RECOGE la propuesta del LLM wiki de Andrej Karpathy, no es un texto de el. En lamina la idea se nombra ("La idea del LLM wiki que propone Andrej Karpathy") sin comillas de cita textual. Verificado 2026-07-31.
  tags: [sources, accuracy]
  promoted_to: toda-cifra-de-terceros-se-verifica-contra-la-fuente-primaria
  promoted_at: 2026-08-11

- talk: claude-cowork
  date: 2026-07-31
  location: Slide "1. Que es un Project"
  feedback: "Agregar aca la nota que cowork hace uso efficiente para no cargar todos los archivos en memoria."
  resolution: Entro como nota al pie al final del Content de 3.1, no como un bullet mas, para no competir con los cuatro bullets de definicion: "Cowork trabaja la carpeta concedida con herramientas de archivo: abre, busca y escribe los archivos que la tarea necesita, en lugar de traer el contenido entero a la conversacion." Verificado contra Claude docs "Desktop and filesystem access" (https://claude.com/docs/cowork/3p/local-access, verificado 2026-07-31), que sostiene el modelo de acceso por herramientas ("the agent can then read, create, and modify files anywhere inside those folders"; "The agent can read, write, and search files ... with its file tools") y quedo agregada como segunda fuente de la lamina. PRECAUCION DE EXACTITUD: la doc no dice nada sobre memoria ni sobre consumo de contexto, asi que la nota NO afirma un mecanismo interno ni cifras; se queda en el modelo de acceso. Para que no pise a la lamina vecina 3.3 "¿Los lee todos?", que trata el par leer-todo / buscar-fragmentos de la BASE DE CONOCIMIENTO del Project, las Speaker notes de 3.1 ganaron un parrafo que separa los dos caminos y remite a la lamina de aca a dos. Tiempo sin cambios, ~3 min.
  tags: [slide-content, sources, accuracy]
  promoted_to: toda-cifra-de-terceros-se-verifica-contra-la-fuente-primaria
  promoted_at: 2026-08-11
