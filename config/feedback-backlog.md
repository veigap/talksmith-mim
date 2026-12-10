# Feedback backlog

> Format spec, tagging vocabulary, and pattern-detection rules live in [`${CLAUDE_PLUGIN_ROOT}/schemas/feedback-backlog.md`](${CLAUDE_PLUGIN_ROOT}/schemas/feedback-backlog.md).

## Tagging vocabulary

Reuse existing tags before inventing new ones. In use: slop-pattern, accuracy, split-talk, add-slide, add-visual, audience, audience-address, bad-order, compact, cut, expand, merge-incorporation, move, positioning, redundancy, rename, restructure, rewrite, roadmap, slide-content, sources, split, style, terminology, time-budget, too-dense, too-vague, visual.

## Entries

<!-- Editor appends entries below this line. -->
- talk: agent-fundamentals
  date: 2026-08-11
  location: Section "1. Apertura" / Slide "1. Lo que quedó abierto"
  feedback: "Borrar antes «lo que quedo abierto»"
  resolution: Lámina eliminada completa y archivada verbatim en Cut material. Barrido de referencias: sección renumerada de 5 a 4 láminas, los 3 minutos reasignados para cubrir 00-15 contiguo, goal de la sección reescrito, ítem de Open questions eliminado y callback de Conclusions 2 corregido.
  tags: [cut, restructure, time-budget]
- talk: claude-cowork-part2
  date: 2026-08-03
  location: Agenda
  feedback: "En cada una de las secciones agrega un slide demo."
  resolution: Se agregaron demos al cierre de Quiz, Conocimiento Persistente, Artifacts y Plugins; Claude Code ya incluía la demo del tracker mínimo.
  tags: [add-slide, slide-content, audience]
- talk: claude-cowork-part2
  date: 2026-08-03
  location: Slide "7. Cómo se administra Memory" (Sección 2)
  feedback: "Cómo se administra Memory mas descripcion si es algo que le digo en el prompt, lo si lo hace automatico, etc."
  resolution: Lámina reescrita como proceso de cuatro pasos: aprendizaje dentro del Project, corrección por prompt, revisión y limpieza, y promoción de reglas estables a Instructions o archivos. Se añadieron dos fuentes oficiales.
  tags: [rewrite, slide-content, sources, clarity]
- talk: seguridad-governance-ai
  date: 2026-07-06
  location: Slide "2. PII vs. Personal Data"
  feedback: "No mencionar (GDPR) en la presetacion es este momento."
  resolution: Quitado el namecheck GDPR del slide (diagrama y prosa): el conjunto exterior pasa a «Personal Data (la categoría legal amplia)» sin nombrar ley; GDPR se nombra recién en la Sección 9 — speaker notes ajustadas para decir que la norma llega después.
  tags: [slide-content, bad-order, rewrite]
- talk: seguridad-governance-ai
  date: 2026-07-06
  location: Slide "4. La arquitectura, en tres saltos"
  feedback: "Lo que me gustaria aca es 2 slides. 1 que muestre una aquitectura cliente servidor desktop o GTP, luego SaaS y meter un LLM."
  resolution: Agregado slide 2.4 «La arquitectura, en tres saltos» con ASCII de 3 paneles (cliente-servidor en tu oficina → SaaS con servidor de otro → SaaS+LLM donde el tercero puede retener/entrenar); la ex Residencia de datos quedó fundida ahí (pregunta de manager conservada) y el perímetro 2.6 ahora se apoya en ese visual.
  tags: [slide-content, add-visual, split]
- talk: seguridad-governance-ai
  date: 2026-07-06
  location: Slide "4. La arquitectura, en tres saltos"
  feedback: "Creo que en un slide introducir algunos coceptors tales como API, encripcion y residencia de datos. Tal vez en el slide introducir los terminor en forma rapida y cuando se muestra el digrama de infrascturra mostrar en el grafico estos pintos."
  resolution: Agregado slide 2.3 glosario rápido (API / cifrado / residencia, una línea cada uno, con la analogía del mesero) y los tres términos anclados como pins (1)(2)(3) en el diagrama de arquitectura del slide siguiente; el cifrado ex-2.4 y la API ex-3.2 quedaron fundidos/cortados a Cut material; la Sección 3 queda en 3 slides (~7 min), financiando el slide de números 1.9.
  tags: [slide-content, merge, reorder]
- talk: seguridad-governance-ai
  date: 2026-07-06
  location: Section "4. MCP y agentes"
  feedback: "El core impact de MCP es que a pesar que el LLM provider este aprobado, la violacion se puede producir por por estos connectores/mcp servers."
  resolution: Slide 4.2 reescrito para que el mensaje core del beat MCP quede explícito en lámina: aun con el proveedor de LLM aprobado (enterprise, con contrato), la violación puede entrar por los conectores/servidores MCP — cada conector es su propia decisión de confianza (qué puede leer, a dónde puede enviar) — atado a mínimo privilegio; goal de la Sección 4 y speaker notes actualizados (anticipa el Mito 6).
  tags: [slide-content, section-goal, rewrite]
- talk: seguridad-governance-ai
  date: 2026-07-06
  location: Slide "4. Mito 3: "On-prem siempre es más seguro""
  feedback: "Que alguna otra pregunta desafiante podria agregarse que sea realativamente desafiante."
  resolution: Agregado Mito 6 «Tenemos ChatGPT Enterprise, así que ya estamos cubiertos» (slide 8.7, ~1 min): el tier enterprise resuelve retención/entrenamiento pero no shadow AI en cuentas personales, ni conectores mal permisionados, ni la verificación de salidas — la herramienta no reemplaza la gobernanza; cierre y transición del rompemitos movidos de Mito 5 a Mito 6; Sección 8 ~9→10 min compensado con Sección 7 ~13→12 (total sigue en 110 min).
  tags: [slide-content, split]
- talk: seguridad-governance-ai
  date: 2026-07-07
  location: Slide "3. Mito 2: "Grande = seguro y compliant""
  feedback: "borrar en este slide y todos los slide Soc2. No voy a hablar de esto."
  resolution: Slide Mito 2 conservado (el mito es general, no depende de SOC 2); única mención de SOC 2 quitada de sus speaker notes. Pedido más amplio aplicado en conjunto: slide "SOC 2: la auditoría del proveedor" eliminado por completo; fila SOC 2 quitada de la tabla del divisor "El mapa de estándares"; checklist del comprador reducida de 5 a 4 preguntas (sin la pregunta de SOC 2 Type II); grep de "SOC" corrido sobre todo el draft para confirmar 0 referencias colgantes.
  tags: [slide-content, remove-topic, rewrite]
- talk: seguridad-governance-ai
  date: 2026-07-07
  location: Slide "1. 〔divisor〕 El mapa de estándares"
  feedback: "Borrar Soc y agregar la ley argentina."
  resolution: Fila SOC 2 quitada de la tabla comparativa de estándares; fila "Ley 25.326 (Argentina)" agregada en su lugar, con nota de que se profundiza en la sección "¿Y en Argentina?" (fuente corpus/argentina-datos-explicado.md.md).
  tags: [slide-content, rewrite, add-content]
- talk: seguridad-governance-ai
  date: 2026-07-07
  location: Section "10. ¿Y en Argentina?"
  feedback: "Agregar un slide que cubra los gaps actuales de la ley considerando los años."
  resolution: Agregado slide 8.3 «Los gaps de la 25.326, 26 años después» al cierre de la sección — gaps frente a GDPR/regulación de IA moderna (accountability, privacy by design, portabilidad, oposición a decisiones automatizadas) y estado del proyecto de reforma, fundamentado en corpus/argentina-datos-explicado.md.md.
  tags: [slide-content, add-slide, expand]
- talk: seguridad-governance-ai
  date: 2026-07-07
  location: Slide "3. Tres términos, en 60 segundos"
  feedback: "Tres términos, en 30 segundos ni hacerlo tan infantil como la analogia. Explicar un poco mas."
  resolution: Saqué la analogía del mesero de este slide (queda reservada para el slide "1. MCP: una API que actúa", donde gana peso real: "ya no solo trae el plato — tiene la llave de tu oficina"). En su lugar, cada término suma una oración de "por qué importa" con sustancia de negocio tomada del corpus (las tres preguntas de Riesgo de terceros para API; el matiz cifrado-no-implica-no-entrenamiento para Cifrado; el link a transferencia internacional/GDPR para Residencia). Retitulé el slide a "en 60 segundos" y ajusté el timing en speaker notes (de ~30 a ~60 seg/término) para reflejar el contenido nuevo sin volverlo una clase técnica.
  tags: [slide-content, rewrite, add-content]
- talk: hiperparametros-ai
  date: 2026-07-07
  location: Section "5. Marco de decisión"
  feedback: "Borra todo el 5. Marco de decisión"
  resolution: Sección 5 completa (slides 5.1 "De la tarea a la perilla" con su árbol ASCII y 5.2 "Qué preguntarle a un proveedor" con la checklist) removida del deck activo y movida verbatim a # Cut material (content, sources, speaker notes, diagramas). El deck cierra ahora con Conclusions directamente tras la Sección 4. Referencias reconciliadas: quitada del Agenda (arco narrativo reescrito para cerrar en la Sección 4 con la idea rectora; lista de secciones de 5→4); Open questions actualizado (entregable pasa a ser la tabla de bolsillo 3.4, sin la checklist); dos refs colgantes a "Slide 5.2" en Cut material corregidas (seed/reproducibilidad y Tablas 1–4); Conclusions verificadas — cierran sin marco/checklist manteniendo intacto el framing "tres que tocás + dos que comprás". Slide 3.3 sin forward-reference al árbol 5.1 (ya ablandada en round previo).
  tags: [slide-content, remove-section, restructure]
- talk: hiperparametros-ai
  date: 2026-07-07
  location: Agenda
  feedback: "También la selección del modelo como un item top level de la agenda."
  resolution: Nueva Sección 4 top-level 'Selección del modelo' (Slide 4.1 'Elegir el modelo: la perilla que todos tocan'): perilla más consecuente y única siempre expuesta en chat web (Tabla 1 del corpus); eje capacidad vs costo/velocidad entre niveles grande/flagship vs mini/rápido; regla 'el más chico/rápido que resuelva bien la tarea'; ASCII capacidad-vs-costo con ascii-note. Reconciliado el ex-Slide 4.2 'Tamaño del modelo' (ahora Sección 5, Slide 5.2 'Tamaño del modelo: qué es grande por dentro'): se quitó el ángulo de selección/capacidad-vs-costo (movido a Sección 4) y quedó solo el marco conceptual de qué son los parámetros por dentro. Agenda (arco+lista, ahora 5 secciones), Conclusions (framing reordenado a modelo→3 perillas→2 comprados) y Open questions renumerados/reconciliados.
  tags: [slide-content, add-section, restructure]
- talk: hiperparametros-ai
  date: 2026-07-07
  location: Agenda
  feedback: "Dividir la Sección 3 'Perillas que SÍ tocás' en dos secciones top-level: una sobre el control de aleatoriedad/variedad (temperatura, top-p) y otra sobre el control del razonamiento (Thinking / Deep Thinking), con el slide 'Resumen: qué perilla para qué' como cierre del segundo bloque. Retitular audience-friendly y paralelo; agregar goal por sección; renumerar todo secuencialmente y reconciliar Agenda, Conclusions, Open questions y cross-refs."
  resolution: Ex-Sección 3 "Perillas que SÍ tocás" (4 slides) partida en dos secciones top-level — Sección 3 "Cómo elige las palabras" (Slide 3.1 Temperatura, 3.2 Top-p) y Sección 4 "Cuánto piensa" (Slide 4.1 Razonamiento: Thinking / Deep Thinking, 4.2 Resumen: qué perilla para qué, que cierra el bloque como recap conjunto de las tres perillas). Goals nuevos por sección, paralelos en estilo. Renumeración en cascada: ex-Sección 4 "Selección del modelo" → 5; ex-Sección 5 "Lo que se decide al construir" → 6. Reconciliados Agenda (arco+lista 5→6 secciones), cross-refs de goals y speaker notes (Secciones 3/4/5 → 3-4/5/6), Open questions (refs de sección y entregable = tabla de bolsillo ahora Slide 4.2), Cut material (nota histórica del ex-Marco de decisión) y Conclusions (framing de contenido intacto). Contenido de slides preservado verbatim — regrupación, no reescritura.
  tags: [slide-content, split, restructure]
- talk: claude-cowork
  date: 2026-07-08
  location: Whole draft (Agenda + all Sections)
  origin: presenter-chat
  feedback: "Reestructura mayor: aprovechar que los alumnos ya usan IAs en modo chat para introducir extensiones ANTES de Cowork. Nuevo arco: (1) el chat y sus limites (responde de memoria de entrenamiento); (2) Conectores como concepto transversal — chat solo vs con conectores, busqueda web como primer conector, directorio oficial + no oficiales + mencion de custom, ejemplos mail/calendar, capacidad ejecutiva (mandar mails, tickets, mensajes, agendar); (3) tareas programadas desde el chat (ej. resumidor de mails); (4) Cowork — mas que 'Claude en tu computadora', cambia por completo la forma de trabajar — con intro/Instrucciones/Projects/Live Artifacts adentro (A1, B1), slide corta de Schedule (C2), y archivos .md expandido (que es, como se lee, trabajar en .md y exportar al final); (5) Skills se muda al final junto a Subagentes y Plugins."
  resolution: Draft reestructurado de 6+Conclusions a 5+Conclusions secciones con el arco chat-primero. 6 slides nuevas (1.1 limites del chat; 2.1 chat solo vs conectores; 2.2 busqueda web / memoria vs info viva; 2.5 conectores que actuan; 3.1 tareas programadas desde el chat; 4.10 trabaja en .md exporta al final). Intro trio + Instrucciones + Projects + selector + .md + Schedule corto + Live Artifacts consolidados en la seccion 4 (Cowork); Skills/anatomia SKILL.md movidas a la seccion 5 con Subagentes y Plugins. Roadmap 2.2 reescrito al arco nuevo como 4.4 con marcadores (visto)/estamos-aca. Thesis y Agenda reescritas. Todo renumerado; recortes documentados en Cut material; claims nuevos con fuentes oficiales citadas y verificacion online pendiente registrada en Open questions (outage de herramientas web).
  tags: [restructure, add-slide, add-visual, slide-content, sources, roadmap]
- talk: claude-cowork
  date: 2026-07-09
  location: Whole draft (prosa presenter-facing: Thesis, Agenda, goals, Content, Speaker notes)
  origin: presenter-chat
  feedback: "STYLE PASS deck-wide aplicando el skill desrobotizar del presentador (quitar marcas de escritura de IA en la prosa en espanol)."
  resolution: Aplicadas las reglas nucleo + quick checks + reglas-propias del skill sobre Thesis, Agenda, 5 goals de seccion y los Content/Speaker notes de las 27 slides. ~140 em-dashes reemplazados en prosa (comas, puntos, parentesis); eliminados adverbios en -mente, contrastes binarios "no es X sino Y", meta-comentario ("mencion, sin profundizar", "proxima slide: ..."), formulas de revelacion ("ahi esta la magia"), capsulas ("un toggle y listo"), arcos "de X a Y" ("de preguntar cada vez a suscribirte"), muletillas ("Ojo:", "Y ojo:"), pasiva refleja ("las carpetas se conceden" -> "vos concedes"), hendidas y colones compulsivos. Titulo de seccion 1 restylado ("El chat que ya usas y sus limites"). Sin cambios de sustancia: claims verificados, atribuciones L002, numeros, nombres de producto y mensajes verbatim del presentador intactos; compactacion round 6 preservada (ningun Content crecio). NO tocados: ascii + ascii-notes, ejemplo ```text, image refs (2 em-dashes quedan en alt text), Sources, audit trail [closed], Open questions, Cut material, frontmatter. Self-score prosa del deck: 28/50 antes -> 43/50 despues; ninguna slide <35.
  tags: [style, rewrite, slide-content]
- talk: claude-cowork
  date: 2026-07-15
  location: Whole draft (Thesis, Agenda, goals, titulos, Content, celdas de tabla; notes exentas)
  origin: presenter-chat
  feedback: "hablarle asi a la audiencia es muy slop, el que habla con la audiencia soy yo y no la presentacion. nunca hacerlo si no se pide explicitamente. [Ajuste mid-round: esta mal hablar en segunda persona compulsivamente y sin considerar el contexto — registro por defecto impersonal/tercera persona; segunda persona solo como beat deliberado.]"
  resolution: Cambiado el registro por defecto de toda la prosa de presentacion a impersonal/tercera persona per la regla nueva de reglas-propias.md: Thesis reescrita ("La charla parte del chat de uso diario..."), Agenda, goals de secciones 1 y 4, 4 titulos ("El chat como viene y sus limites"; "sin repetir contexto"; "Trabajar en .md, exportar al final"; "lo mismo del chat"; "¿Donde corre la tarea?"), ~20 bullets de Content ("vos concedes" -> "el usuario concede", "sabe donde corre" -> "saber donde corre", "te avisa" -> "avisa", "tus archivos" -> "archivos/los archivos", imperativos -> infinitivos), celdas de la tabla 4.3 ("Los haces vos" -> "Los hace la persona") y 6 retoques triviales de ascii (misma longitud). SURVIVORS deliberados enumerados y justificados: catchphrase del presentador "Claude instalado en tu compu(tadora)" (cita verbatim, 3 lugares), framing oficial "Claude Code para el resto de tu trabajo" (cita de Anthropic), frase-ancla "Dejas de tipear..." (punchline citada que el orador dice en voz alta), maxima "Todo lo que le explicas a Claude dos veces..." (tagline del corpus, 2 lugares), gancho de cierre "¿Que tarea le delegarias a tu propio Atlas?" (unico beat de interpelacion directa, al cierre), prompts-de-usuario citados ("resumi mi inbox", "¿que mails me perdi ayer?"), voz de usuario en primera persona del roadmap ("quiero info real"). FLAG no tocado: ascii de 4.3 (etiquetas de actor "vos:" requieren redisenio, no trivial). Speaker notes exentas per regla. Cross-refs actualizadas (bullet de Agenda de la seccion 1).
  tags: [style, audience-address, rewrite]
- talk: claude-cowork
  date: 2026-07-15
  location: Whole draft (prosa fuera de zonas exentas)
  origin: presenter-chat
  feedback: "Em-dash purge for real: round 7 reporto 0 pero el grep del orquestador encontro ~27 en prosa."
  resolution: [Ampliado en round 8b a scope DOCUMENTO COMPLETO por pedido del presentador: las exenciones de Sources y audit trail eran incorrectas para la redaccion propia.] Purga total de draft.md: 164 em-dashes antes -> 27 despues (137 reemplazados, solo puntuacion, sin cambiar palabras: coma para separador editorial-titulo en Sources, punto y coma para glosas, ". Fuente:" en Cut material). Residuo final, cada uno justificado: 20 separadores del formato stampeado "- [closed] FECHA — " (formato MAQUINA del skill feedback-cycle: las regexes OPEN_BULLET/CLOSED_BULLET de feedback_cycle.py exigen ese em-dash literal; cambiarlo rompe find-closed-unmirrored/rescue-open) + 7 dentro de citas verbatim (2 en texto verbatim del presentador en bullets [closed]; 5 en citas textuales del corpus como "Claude Code vs Cowork — the close" y "Description drives triggering — semantic, not keyword"). 0 em-dashes fuera de esas dos clases, verificado con clasificador linea por linea. En round 8 previo: 2 alt-texts corregidos y 0 en prosa de presentacion.
  tags: [style, rewrite]
- talk: claude-cowork
  date: 2026-07-15
  location: Slides 2.4, 4.12/4.13 (nueva), 5.1 + Open questions
  origin: presenter-chat
  feedback: "Paulo pusheo su reestructura a origin/main sin rounds 8/8b. Decision del presentador: KEEP OURS (estructura 5 secciones + Conclusions, registro rounds 8/8b); incorporar de la version de Paulo solo el contenido genuinamente nuevo, reescrito en nuestro registro."
  resolution: Incorporados 3 beats de origin/main (b6227a3..1f60102), reescritos per desrobotizar (impersonal, sin tuteo, sin em-dashes, registro compacto): (1) "El tablero de Atlas" como slide NUEVA 4.13 cerrando la seccion 4 (Live Artifact semanal pulso-semanal-FECHA con historial; boceto del jefe como spec, image ref movida desde 4.12 sin duplicar; cierre de mision "mail y tablero, las dos entregas ya estan"); 4.12 adelgazada y sus notes pierden el ejemplo Atlas con puente a 4.13. (2) Seguridad de conectores en 2.4: bullet nuevo "Un conector no oficial, al autorizarse, accede a los datos del usuario. Conectar solo fuentes confiables." + quote oficial de 11175166 sumada a la fuente (ya verificada 2026-07-09); las notes ya cargaban el criterio. (3) Diagrama ASCII de creacion de Skill adaptado a 5.1 (labels impersonales "pedirla"/"subir"; compuerta SAVE/ENABLE como la trampa; render-driving, 5.1 no tiene image ref) + requisito Code execution ya presente, sin duplicar. HALLAZGO L002: support 12512198 (re-verificado 2026-07-15) ya NO documenta el camino lenguaje-natural (solo ZIP) -> fuente de 5.1 reescrita con atribucion honesta (version junio 2026 + verificacion firsthand del presentador) y nueva entrada de vigilancia en Open questions; 12512180 re-verificado OK (Code execution). NO adoptado de Paulo: estructura de 7 secciones, sus splits (2.4/2.5, interfaz/demo, superpoder/habilidad-base), sus titulos con tuteo ("Busca, conecta, autoriza", "Trabaja en .md"), su renumeracion y su redaccion (decision keep-ours del presentador).
  tags: [slide-content, add-slide, add-visual, sources, merge-incorporation]

  location: Frontmatter + Slide "2. El superpoder de Cowork" (seccion 4) + Slide "2. Gobernanza y advertencias" (seccion 6)
  origin: presenter-chat
  feedback: "El frontmatter esta mal. Esta charla es para la audiencia del MiM, no para biomedicina. El encuadre biomedico es un leftover de otra materia."
  resolution: Frontmatter corregido al subject del MiM segun config/profile.md (presentation = "Inteligencia Artificial - de lo conceptual a lo practico — Master in Management (MiM), IAE Business School, Universidad Austral"; presenter = "Paulo Veiga, Profesor, IAE Business School"; audience = profesionales del dominio de negocios, no ingenieros, estudiantes del MiM, sin formacion tecnica en AI; duration = 2 horas). class, date, research y description se mantienen (per-Talk). Los dos closers biomedicos reframeados al mundo de la gestion: 4.2 "Bioingenieria: la habilidad base se redefine ahora" -> "Gestion: ..."; 6.2 "Contexto biomedico / datos de pacientes / datos clinicos sensibles" -> "Dato regulado / informacion de clientes o datos financieros". Speaker notes de 4.2 ("son ingenieros biomedicos, pocos programan") y de 6.2 ("Para esta audiencia de bioingenieria... datos de pacientes") reframeadas al mismo mundo (clientes, informacion financiera, regulado o bajo NDA). Grep deck-wide de biomed/bioingenier/paciente/clinic/ingenier: sin leftovers presenter-facing. Audit trail [closed] (Resolution de round 3 en 4.2, con "bioingenieria" en el texto) intacto por ser append-only. Sin cambios en ascii, ascii-notes, Sources, titulos ni densidad; registro y compactacion de rounds 6-7 preservados.
  tags: [accuracy, audience, slide-content]
- talk: intro-curso-mim
  date: 2026-07-16
  location: Slide "1. Manos a la obra"
  feedback: "Dejemos este slide como primer slide que abre la presentacion. No va a ser concluciones pero cierra perfecto toda la resentacion."
  resolution: Movida del cierre a la apertura: es ahora la slide 1.1 y abre el deck (presentador confirmó "abre", no "cierra"). La sección Conclusions se eliminó. Speaker notes reescritas para apertura (decir la frase y hacer silencio, sin explicarla); la transición operativa al Día 1 (formación de equipos + licencia por grupo) que llevaba esta lámina se trasladó íntegra al nuevo slide Q&A (6.2), junto con su cita del README.
  tags: [restructure, bad-order, positioning]
- talk: intro-curso-mim
  date: 2026-07-16
  location: Slide "2. Objetivos de Aprendizaje"
  feedback: "No mencionemos atlas sino que vamos a tener varias misiones."
  resolution: Objetivo 4 genericizado: "Hands-on con la primera misión aplicada — Atlas" → "Hands-on con las misiones aplicadas — varias misiones a lo largo de la cursada". Ninguna misión se nombra ya en la Sección 2 (barrida completa: Content, Sources y speaker notes). El nombre Atlas se registró en Cut material y sobrevive solo en el cronograma (3.1), donde el pareo día↔misión es una decisión previa deliberada — confirmación pedida en Open questions.
  tags: [slide-content, terminology, cut]
- talk: intro-curso-mim
  date: 2026-07-16
  location: Slide "1. Siete sesiones"
  feedback: "El texto de Siete sesiones deberia ir arriba."
  resolution: Pin cambiado de `timeline` a `process`: `timeline` no tiene campo de lead (su formato es un rail vertical de fecha + detalle), por eso el texto introductorio caía debajo de los 7 hitos; `process` sí admite un lead sobre los pasos, y las 7 sesiones son una secuencia numerada legítima. El texto ahora renderiza arriba. Trade-off (se pierde el rail temporal, se gana una tira de tarjetas numeradas) registrado en Open questions para confirmación del presentador.
  tags: [visual, bad-order, style]
- talk: intro-curso-mim
  date: 2026-07-16
  location: Slide "2. Herramientas del Curso"
  feedback: "Borrar Herramientas del Curso como secccion y dejar herramientas del curso como parte de como trabajamos."
  resolution: Sección "Herramientas del Curso" disuelta; la lámina sobrevive intacta como slide 4.2 dentro de "Cómo trabajamos". Deck: 7 → 6 secciones. El goal de la sección vieja se plegó al goal de la Sección 4, y la adyacencia con el Cronograma se preservó (Sección 3 → slide 4.2, misma posición relativa).
  tags: [restructure, bad-order]
- talk: intro-curso-mim
  date: 2026-07-16
  location: Slide "2. Herramientas del Curso"
  feedback: "Creo que esta visualizacion no es clara. Tal vez una tabla simple pero manteniendo los iconos."
  resolution: Visualización rehecha: de 3 tarjetas en fila (card-row) a una lista vertical de 3 filas con ícono por fila, pinneada `icon-list` — cada fila = ícono + categoría + para qué sirve. Es lo más cercano a la "tabla simple con iconos" pedida: el sistema de estilo prohíbe tablas nativas (las tablas pipe se renderizan como grillas de tarjetas). Nota de licencia por grupo preservada.
  tags: [visual, too-vague, rewrite]
- talk: intro-curso-mim
  date: 2026-07-16
  location: Slide "3. Lo que se llevan"
  feedback: "Mover este slide despues de Herramientas del Curso y borrar conclusiones."
  resolution: "Lo que se llevan" movida a slide 4.3, inmediatamente después de Herramientas del Curso (4.2), dentro de "Cómo trabajamos"; la sección Conclusions se eliminó. Speaker notes reescritas: ya no cierra el deck — cierra el bloque de cómo trabajamos y cierra el círculo con la lámina de apertura (1.1).
  tags: [restructure, bad-order, positioning]
- talk: intro-curso-mim
  date: 2026-07-16
  location: Slide "3. Lo que se llevan"
  feedback: "Agregar un slide Q&A. Buscar una imagen a la izquiera para utlizar."
  resolution: Agregado slide 6.2 "Q&A" como cierre del deck, pinneado `closing-hero`. La imagen a la izquierda NO se pudo aplicar: no existe ningún asset candidato en `images/` ni en el corpus — no se inventó ninguna ruta. El slot quedó documentado en un TODO en la lámina (con la ruta exacta de cambio a `content+image`, ya que `closing-hero` es full-bleed y no admite `aside`) y el asset faltante registrado en Open questions.
  tags: [add-slide, add-visual]
- talk: claude-cowork
  date: 2026-07-15
  location: Thesis + goal S2 + notes/Sources de 4.3, 4.12 y ascii-note 5.2
  origin: presenter-chat
  feedback: "mas frases slop: 'X deja de Y y pasa a Z', 'X es lo que Y', 'el cambio/salto viene cuando...', 'X es lo que vuelve util a Y realmente' y similares"
  resolution: Dos familias nuevas agregadas a desrobotizar/reglas-propias (formulas de transformacion y hendidas de revelacion). Barrido del draft: 6 instancias reescritas (Why-it-matters de la tesis, goal de la seccion 2, gloss de fuente y nota de 4.3, nota de 4.12, ascii-note de 5.2); "Lo que ves es lo que hay" (nota 4.9) conservada por ser modismo fijo (WYSIWYG), no formula. Variantes hermanas (ahi es donde / lo que hace la diferencia / ya no X ahora Y) barridas sin hits.
  tags: [style, rewrite, slop-pattern]
- talk: claude-cowork
  date: 2026-07-16
  location: Frontmatter + slides 4.1, 4.2, 4.3 + C2
  origin: presenter-chat
  feedback: "Nadie va a entender 'engine de agente', son alumnos de management; 'vive aca' slop; Cowork es literalmente Claude instalado en una computadora (nunca mas 'compu'); '(encuadre de analistas)' slop; bullet de bioingenieria 100% slop y la charla no es de bioingenieria; 'la frase de la sesion' no es tal; el rol humano casi siempre es tipear el proximo prompt."
  resolution: "misma base técnica" en vez de Agent SDK; Cowork = "Claude Code hecho para ofimática..."; opener 4.2 = "Claude instalado en la computadora... eso cambia la forma de trabajar"; atribución inline del nuevo Excel eliminada; bullet bioingeniería eliminado; AUDIENCIA MiM CONFIRMADA -> frontmatter (presentation+audience) y C2 reencuadrados a gestión; fila del rol humano = "Hacer cada paso intermedio" vs "Revisar el plan y corregir el rumbo"; "compu" purgada del documento y prohibida en reglas-propias.
  tags: [audience, terminology, style, rewrite, slop-pattern]
- talk: claude-cowork
  date: 2026-07-16
  location: Slides 4.4-4.8 (+5.1 por arrastre)
  origin: presenter-chat
  feedback: "Sacar 'ya recorrimos los tres primeros'; por que 'app real'?; modo Ask vs automatico; no aclarar 'sin slash commands'; 'que valen para todo, sin repetirlas' slop; sacar '(como el disclaimer legal)'; un project no es un 'lugar fijo'; 'explorador de archivos'; redaccion humana para la buena practica; 'Lo de afuera, Cowork no lo ve' comas compulsivas."
  resolution: Todo aplicado inline; "lugar fijo" también corregido en el mapa 4.4 y C1; "slash commands" barrido de 5.1 (bullet, diagrama, notas); "folder picker" -> "explorador de archivos" también en notas; 4.8 = "Cowork no tiene acceso a nada fuera de ella salvo que le permitamos hacerlo".
  tags: [style, terminology, rewrite, slop-pattern]
- talk: claude-cowork
  date: 2026-07-16
  location: Slides 4.9, 4.10 + barrido (1.1, 2.4, 4.6, 4.13)
  origin: presenter-chat
  feedback: "'la maquina' es palabra rara, llamar a las cosas por su nombre; 'La estructura tambien la entiende la IA' mal escrito -> 'La IA esta especialmente entrenada para comprender su estructura'; 'el formato final, al ultimo', 'se genera una vez, al final'... sigo??"
  resolution: Regla nueva en reglas-propias ("llamar a las cosas por su nombre"); bullet 4.9 con la redacción del presentador; barrido documento-completo de fragmentos con coma/punto y coma: 4.10 reescrita (5 bullets), 1.1 ("No busca información nueva."), 2.4 (MT Newswires), 4.6 ("Se escriben una sola vez." / "Conviene que sean cortas y claras."), 4.13 ("ya están funcionando").
  tags: [style, rewrite, slop-pattern, terminology]
- talk: claude-cowork
  date: 2026-07-16
  location: Slides 4.11, 4.13, 5.5, C1
  origin: presenter-chat
  feedback: "'lo mismo del chat, ahora con carpetas y archivos' (titulo 4.11); saca s4.13; cita -> 'mas de una vez'; 'El loop de Atlas, punta a punta'."
  resolution: Título 4.11 = "Schedule en Cowork: tareas programadas sobre carpetas y archivos"; slide 4.13 (tablero de Atlas) eliminada con limpieza de referencias (nota 4.12, Open questions; mockup-tablero.png sin uso); cita de Skills = "más de una vez" en 5.1 y C1; "punta a punta" -> "El loop completo de Atlas:" / "El ciclo completo:" (5.5).
  tags: [cut, style, rewrite, slide-content]
- talk: claude-cowork
  date: 2026-07-17
  location: Nueva slide 3.3 + Agenda
  origin: presenter-chat
  feedback: "Ahora hagamos la division: introduce una slide entre cada parte para cortar (desde la seccion 4 en adelante es la segunda)."
  resolution: Insertada slide 3.3 "Fin de la parte 1": placa ASCII de corte (FIN DE LA PARTE 1 / PARTE 2: Claude Cowork) + bullets con el contenido de cada parte; notas marcan la pausa de la clase y que Atlas parte 1 se resuelve con lo visto. Agenda actualizada con la estructura de dos partes. Deck en 28 slides.
  tags: [add-slide, restructure, split]
- talk: claude-cowork
  date: 2026-07-17
  location: Deck-wide image audit + stop-slop pass
  origin: presenter-chat
  feedback: "Ask editor to check if images would be required and also pass the stop slop"
  resolution: Image audit completo: no se agregan imagenes nuevas; las 6 slides sin visual son beats deliberados de texto/codigo/gobernanza, `mockup-tablero.png` queda fuera porque reintroduce el tablero Atlas eliminado, y la decision abierta de 4.5 (banner ASCII + screenshot) sigue vigente. Stop-slop aplicado sobre prosa viva: fuera falso ease ("con un clic", "sin programar"), em dash de frontmatter, "literalmente/justamente", tuteo por defecto en notas tocadas, titulo "del leer al hacer", y formulaciones vagas. Audit trail, citas, Sources, Open questions y Cut material preservados.
  tags: [style, slop-pattern, visual, rewrite]
- talk: claude-cowork
  date: 2026-07-21
  location: Slides 4.9-4.10 (nuevas) + renumeracion 4.11-4.13
  origin: whatsapp-paulo
  feedback: "Agregaria en .md un ejemplo y listaria lo principal como #, -. Sino queda muy abstracto. 1 o 2 slides: 1 mostrando rapido la sintaxis y otro como se ve. Sino queda como un concepto metafisico."
  resolution: Ex-4.9 partida en dos: 4.9 'La sintaxis en un ejemplo' (archivo real de la mision en fence markdown) y 4.10 'El mismo archivo, renderizado' (ASCII render-driving con la correspondencia marca->resultado). Trabajar-en-md/Schedule/Artifacts renumeradas 4.11-4.13.
  tags: [add-slide, slide-content, example]
- talk: claude-cowork
  date: 2026-07-21
  location: Seccion 5 partida en 5/6/7 + Agenda + 4.4 + C1
  origin: whatsapp-paulo
  feedback: "Moveria Plugins a Enterprise: primero te ensenamos a hacerlo para vos. Y parti 'advanced' en skills y sub-agents como topicos distintos, sino queda todo metido ahi."
  resolution: Seccion 'Advanced' explotada en tres: 5 Skills (3 slides), 6 Subagentes (1), 7 Enterprise: distribuir con Plugins (2, con goal y notas reencuadrados a 'primero para el usuario, despues el equipo'). Agenda, arco, mapa 4.4 y arco de C1 actualizados.
  tags: [restructure, sections]
- talk: claude-cowork
  date: 2026-07-21
  location: Slides 2.3, 4.3, 4.7, 4.11, 4.13, 6.1, 7.1
  origin: presenter-chat
  feedback: "Tenemos un ejemplo practico y simple para cada uno de los conceptos impartidos?"
  resolution: Auditoria concepto por concepto. Siete ejemplos agregados a la cara de la slide: MCP con el flujo MT Newswires (2.3), delegacion concreta del pulso semanal (4.3), Project 'Inteligencia de Mercado Semanal' (4.7), reporte .md de la mision (4.11), el tablero del jefe como ejemplo de Live Artifact con mockup-tablero.png recableada (4.13), las 8 propuestas en paralelo (6.1) y el plugin 'Atlas' con las tres Skills (7.1). Los demas conceptos ya tenian ejemplo en slide.
  tags: [example, slide-content, audit]
- talk: claude-cowork
  date: 2026-07-21
  location: Deck completo (rename) + slide 4.6 + missions/CoWork/mission.md
  origin: presenter-chat
  feedback: "Decisiones: (1a) el analista de la charla pasa a llamarse Faro y Atlas queda como la empresa; (2) YPF/Vista/Tenaris sin tecnologicas; y la mision se reestructura al orden de la clase y se parte en 2 como la presentacion."
  resolution: Barrido Atlas->Faro en la charla (23 reemplazos: agenda, 2.4, 2.5, 3.3, 4.3, 4.4, 4.6 con empresas YPF/Vista/Tenaris y carpeta Faro-Mercado, 4.7/4.8, 4.11/4.12, 5.1, 7.1 plugin "Faro", C1); Atlas queda solo como empresa. mission.md reescrita: 2 partes / 6 milestones en el orden de la clase, claims corregidos (sin ShareDuo, donde-corre actualizado, pestania Scheduled, /skill-creator y menu Agregar en M6), Parte 2 independiente.
  tags: [naming, consistency, restructure, mission]
- talk: claude-cowork
  date: 2026-07-21
  location: missions/CoWork (Mision 0 nueva) + slides 3.3 y 4.5
  origin: presenter-chat
  feedback: "Incorporar una variante del flujo de DIAA2026/caso_finanzas_desordenado como introductorio a la utilidad de Cowork, adaptada a nuestro caso ficticio, misma filosofia, sin perder la ejercitacion existente y replicando todo el flujo externo."
  resolution: Creada la Mision 0 'el escritorio del pasante' en el universo Atlas/Faro: gen_escritorio_pasante.py (regenerable; adaptado de gen_caso_finanzas.py), carpeta escritorio-del-pasante/ (5 archivos, 4 formatos: xlsx cotizaciones, docx pulso FINAL final, pdf guia v3, md notas, txt viejo; 4 errores plantados verificables cruzando documentos) y guia intro-escritorio-pasante.md con los 5 ejercicios del flujo externo mapeados a capacidades. Enganches: demo de 4.5 pasa a usar esta carpeta (ejercicios 1-2 en vivo), nota en 3.3, y aviso en la Parte 2 de mission.md (el pulso-semanal.md resultante es el insumo del M3). La mision Faro quedo intacta.
  tags: [mission, add-material, demo, cross-course]
- talk: claude-cowork
  date: 2026-07-28
  location: final.md + output/ + missions/CoWork (guias)
  origin: presenter-chat
  feedback: "Vamos con el re-polish liviano + render y a reescribir las guias de resolucion viejas."
  resolution: Re-Polish liviano (0 diagramas redibujados: los 19 SVG vigentes; solo cambio la nota del loop por el rename) + final.md regenerado (Faro, YPF/Vista/Tenaris, enganches Mision 0) + modelo parcheado con notas re-extraidas y render html (18 menciones Faro, Atlas solo como empresa). Guia de resolucion NUEVA mission-res.md (canonica, 2 partes / 6 milestones, prompts exactos, sin ShareDuo ni /schedule, con /skill-creator + trampa del Save + Mision 0 + tabla de facilitador y timing de 2 bloques); las dos guias viejas quedaron con banner de OBSOLETA (la Codex ademas señala que no hay variante Codex de la mision nueva). Los PDF viejos siguen siendo de la mision anterior.
  tags: [polish, render, mission, docs]
- talk: claude-cowork
  date: 2026-07-28
  location: Slide 5.2 (capturas) + missions/CoWork (variante OpenAI) + formato de entrega
  origin: presenter-chat
  feedback: "En que formato presentamos la resolucion de las 2 partes? + hace una variante de Codex + capturas del menu + y el panel de Habilidades."
  resolution: Capturas cableadas en 5.2 (skills-panel.png en el deck; skills-menu-chat.png en draft/final; el diagrama de caminos paso a doc-only). Variante OpenAI nueva mission-res-codex.md: Parte 1 en ChatGPT (search + connectors + Tasks, con la diferencia honesta de la entrega por notificacion) y Parte 2 en Codex (AGENTS.md, MCP, Automations, tablero HTML + Sites con URL, $skill-creator sin trampa del Save); banner de la guia Codex vieja apunta a la nueva. Formato de entrega: recomendacion en chat (md canonico + PDF por parte), a decision del presentador.
  tags: [product-evidence, mission, codex, slide-content]
- talk: claude-cowork
  date: 2026-07-28
  location: mission.md M4/M6 + mission-res.md (Paso 6.6) + mission-res-codex.md + Open questions del draft
  origin: presenter-chat
  feedback: "Podriamos introducir el concepto de subagentes en algun lugar apropiado tambien."
  resolution: Dos toques: semilla de observacion en M4 (ver el reparto en paralelo mientras corre la investigacion) y Paso 6.6 Bonus en M6 (subagente `investigador`, uno por ticker, prompt exacto, criterio blando y caveat de verificacion; el fan-out calca la slide 6.1). "Y despues" de M6 queda solo con Plugins. Codex: nota de que no hay equivalente definible por el usuario. Watch item nuevo en el draft: probar la creacion de subagentes en Cowork antes del workshop. PDFs mission y parte 2 regenerados; parte 1 sin cambios.
  tags: [mission, subagents, add-material, verify]
- talk: intro-curso-mim
  date: 2026-07-16
  location: Agenda
  feedback: "Antes de la agenda, empecemos con un slide con con text biemvenidos. Si podemos conseguir una imagen para poner a la izquierda seria bueno para llenar."
  resolution: Resuelto absorbiendo el pedido en la apertura existente, no creando una segunda primera lámina: "Manos a la obra" sigue abriendo el deck, ahora con un gesto explícito de bienvenida y una directiva `generate-image: left` para crear una imagen editorial abstracta de apertura. La imagen todavía no se genera en draft; se genera en Polish (Step 6) si la sesión tiene generación de imágenes. Si el presentador quiere una lámina "Bienvenidos" separada antes de 1.1, este cierre se revierte y se crea como slide nuevo.
  tags: [add-visual, merge-incorporation, positioning]
- talk: intro-curso-mim
  date: 2026-07-30
  location: Section "1. Qué pensamos y por qué"
  feedback: "Agregar como slides 4 y 5 un arco basado en Robot-Proof: la primera con la portada a la izquierda y tres ideas sobre problemas bien definidos, correlación/causalidad y realidades ambiguas; la segunda debe cerrar con: El capital humano se vuelve ‘tóxico’ cuando solo representa conocimiento y habilidades rutinarias. Su valor vuelve a crecer cuando desarrolla metacognición, creatividad, adaptación y juicio."
  resolution: Se agregaron las slides 1.4 y 1.5: la primera usa la portada local de Robot-Proof a la izquierda y desarrolla problemas bien definidos, correlación/causalidad y ambigüedad; la segunda cierra con la tesis acordada sobre capital humano, metacognición, creatividad, adaptación y juicio.
  tags: [add-material, add-visual, slide-content]
- talk: intro-curso-mim
  date: 2026-07-30
  location: Slide "4. Human capital is not a toxic asset"
  feedback: "Cambiar el título ‘El valor humano empieza donde la respuesta no está clara’ por ‘Human capital is not toxic asset’."
  resolution: El título de la slide 1.4 se cambió a ‘Human capital is not a toxic asset’, incorporando el artículo requerido en inglés.
  tags: [slide-content, wording]
- talk: intro-curso-mim
  date: 2026-07-30
  location: Slide "4. El valor humano empieza donde la respuesta no está clara"
  feedback: "Revertir el último cambio de título y volver a ‘El valor humano empieza donde la respuesta no está clara’."
  resolution: Se revirtió el último cambio: la slide 1.4 recuperó el título ‘El valor humano empieza donde la respuesta no está clara’.
  tags: [slide-content, wording]
- talk: intro-curso-mim
  date: 2026-07-30
  location: Slide "4. Human capital is not a toxic asset"
  feedback: "Dejar ‘Human capital is not a toxic asset’ como título definitivo de la slide 1.4."
  resolution: La slide 1.4 queda titulada ‘Human capital is not a toxic asset’; no se modificaron el contenido, la portada ni la slide siguiente.
  tags: [slide-content, wording]
- talk: intro-curso-mim
  date: 2026-07-30
  location: Slide "5. ¿Qué hace valioso al capital humano?"
  feedback: "Cambiar el título ‘El criterio es el activo’ por ‘¿Qué hace valioso al capital humano?’."
  resolution: La slide 1.5 se tituló ‘¿Qué hace valioso al capital humano?’; el remate y las notas permanecen sin cambios.
  tags: [slide-content, wording]
- talk: intro-curso-mim
  date: 2026-07-30
  location: Agenda
  feedback: "Aplicar la pasada completa de títulos acordada después de incorporar el gancho de Robot-Proof."
  resolution: Se aplicó la secuencia completa de títulos acordada en las seis secciones, conservando sin cambios el contenido, las fuentes y las notas de cada slide.
  tags: [slide-content, wording, narrative]
- talk: intro-curso-mim
  date: 2026-07-30
  location: Section "1. Qué pensamos y por qué"
  feedback: "Mover las slides 1.6 y 1.7 inmediatamente después de la slide 1.3."
  resolution: Las anteriores slides 1.6 y 1.7 se movieron inmediatamente después de la 1.3 y ahora son 1.4 y 1.5; el arco de Robot-Proof pasó a 1.6 y 1.7, sin cambios de contenido, fuentes ni notas.
  tags: [restructure, bad-order, positioning]
- talk: intro-curso-mim
  date: 2026-07-30
  location: Section "1. Qué pensamos y por qué"
  feedback: "Interpretar la numeración como global: mover las slides globales 6 y 7 inmediatamente después de la slide global 3."
  resolution: Se corrigió la interpretación a numeración global: las anteriores pantallas 6 y 7, correspondientes al arco de Robot-Proof, quedaron como pantallas 4 y 5; ‘Más ejecución, más agencia’ y ‘La IA expande, el juicio sube de precio’ pasaron a las pantallas 6 y 7.
  tags: [restructure, bad-order, positioning, numbering]
- talk: intro-curso-mim
  date: 2026-07-30
  location: Section "1. Qué pensamos y por qué"
  feedback: "Cambiar los títulos globales 6 y 9 por ‘La ejecución se delega. La agencia crece.’ y ‘Entonces, ¿qué delegan primero los líderes?’."
  resolution: Se cambiaron únicamente los títulos de las pantallas globales 6 y 9 por ‘La ejecución se delega. La agencia crece.’ y ‘Entonces, ¿qué delegan primero los líderes?’; contenido, fuentes y notas permanecen sin cambios.
  tags: [title, flow, clarity, transition]
- talk: intro-curso-mim
  date: 2026-07-30
  location: Thesis
  feedback: "Agregar a Claudio Righetti en la línea de autores de la presentación."
  resolution: La línea de autoría de la presentación quedó como ‘Paulo Veiga y Claudio Righetti, IAE Business School’; el perfil general del repositorio no se modificó.
  tags: [metadata, authors, cover]
- talk: intro-curso-mim
  date: 2026-07-30
  location: Slide "1. Bienvenidos al trabajo aumentado"
  feedback: "El slide tiene dos veces bienvenido."
  resolution: Se eliminó “Bienvenidos.” del cuerpo; la bienvenida queda expresada una sola vez en el título y el contenido comienza directamente con la tesis del curso.
  tags: [slide-content, wording, clarity]
- talk: intro-curso-mim
  date: 2026-07-30
  location: Thesis
  feedback: "Hace que los autores estén uno abajo del otro."
  resolution: Los autores se separaron en líneas independientes — Paulo Veiga y Claudio Righetti — con IAE Business School en una tercera línea común.
  tags: [metadata, authors, cover, layout]
- talk: intro-curso-mim
  date: 2026-07-30
  location: Thesis
  feedback: "Deberia ser Paulo Veiga, IAE Business School y Claudio Righetti, IAE Business School"
  resolution: La portada muestra dos líneas de autoría: ‘Paulo Veiga, IAE Business School’ y ‘Claudio Righetti, IAE Business School’.
  tags: [metadata, authors, cover, layout]
- talk: intro-curso-mim
  date: 2026-07-30
  location: Slide "1. Bienvenidos al trabajo aumentado"
  feedback: "El text **El futuro no va a ser de las empresas que simplemente usan IA. Va a ser de los managers que están aumentados por ella.** tiene un bullet. no es necesario y genera mucha identacion"
  resolution: En la versión HTML, la apertura conserva el callout pero oculta su icono y elimina el espacio reservado para él, reduciendo la sangría.
  tags: [slide-content, layout, html]
- talk: intro-curso-mim
  date: 2026-07-30
  location: Slide "2. Human capital is not a toxic asset"
  feedback: "Por que el texto ': cuando el objetivo, los datos y el criterio de éxito están claros, la IA puede buscar y evaluar respuestas a una escala que una persona no alcanza.' contine ':' ?"
  resolution: Se eliminó el separador inicial de los tres cuerpos: cada concepto termina con punto y la explicación comienza directamente con mayúscula.
  tags: [slide-content, wording, punctuation]
- talk: intro-curso-mim
  date: 2026-07-30
  location: Slide "2. Qué herramienta para qué trabajo"
  feedback: "borrar Producción de Contenido como item. Y parti automatizacion y analiss de datos como dos iteams."
  resolution: Se quitó 'Producción de Contenido' como item (movido a Cut material) y 'Automatización y Análisis de Datos' se dividió en dos filas separadas: Automatización y Análisis de Datos, ambas sobre Claude Cowork. La lámina mantiene tres filas.
  tags: [slide-content, split, cut, restructure]
- talk: intro-curso-mim
  date: 2026-07-30
  location: Slide "1. El vehículo, no el destino"
  feedback: "Creo es importante marcar que"
  resolution: Bullet inicial incompleto, completado por el presentador en chat: el curso es muy hands-on/práctico con herramientas que ayudan a construir agentes para resolver los problemas de la Sección 1, pero el foco sigue siendo el criterio y los conceptos, no la herramienta. Se agregó esa idea al Content y se reforzó en speaker notes; el título se cambió de "La herramienta cambia. El criterio queda." a "El vehículo, no el destino" (retoma la metáfora ya presente en las notas: "Cowork es el vehículo, no el destino").
  tags: [slide-content, rewrite, title, add-content]
- talk: intro-curso-mim
  date: 2026-07-30
  location: Slide "1. El vehículo, no el destino"
  feedback: "El texto 'El foco no es dominar una herramienta...' no es correcto. Esta el foco al reves."
  resolution: Se invirtió el orden del Content: la frase que abre ahora cuenta qué van a hacer ("vas a construir agentes de verdad, con herramientas reales, para resolver los problemas que ya vimos"), y recién después subraya que el foco no es la herramienta sino la filosofía y el criterio. Orden confirmado explícitamente por el presentador: "Primero es contar que vamos a hacer y luego subrayar que el foco no es la herramienta." El título "El vehículo, no el destino" se mantuvo sin cambios.
  tags: [slide-content, rewrite, bad-order]
- talk: claude-cowork
  date: 2026-07-30
  location: Agenda
  feedback: "La charla se va a llamar Claude CoWork + Claude Advance Chat"
  resolution: Frontmatter class: renombrado de 'Claude Cowork para el dia a dia' a 'Claude CoWork + Claude Advance Chat', verbatim segun el pedido del presentador.
  tags: [rename]
- talk: claude-cowork
  date: 2026-07-30
  location: Section "1. Advance Chat: el chat de uso diario, llevado más lejos"
  feedback: "Nos falta un slide que explique y connecte con la introduccion. Este slide debe mecionar que el foco va a ser de la presentacion de introduction en talk va a ser empezar user Claude CoWork + Advance Clade Chat para poder realizar automatizacion y analysis de datos."
  resolution: Agregada nueva Seccion 'Apertura' (antes de Thesis, sin numerar, mismo patron que Conclusions/Open questions/Cut material) con 4 slides; la primera, 'De que trata esta charla', encuadra el foco en una linea: empezar a usar Claude Cowork + Advance Chat para automatizar tareas y analizar datos en el trabajo diario.
  tags: [add-slide, restructure, positioning]
- talk: claude-cowork
  date: 2026-07-30
  location: Section "1. Advance Chat: el chat de uso diario, llevado más lejos"
  feedback: "Mover ## 1. Las tres superficies de Claude despues de slide Claude tools."
  resolution: Movida la slide completa 'Las tres superficies de Claude' (Content, ASCII, ascii-note, Sources, Speaker notes y su feedback [closed] verbatim) de la Seccion 4 (era 4.1) a la nueva Seccion 'Apertura', como su 4ta slide, justo despues de 'Los sabores de Claude'. Seccion 4 renumerada 2-13 -> 1-12; referencias vivas a slides 4.5/4.13 en Open questions actualizadas a 4.4/4.12. Dos frases de encuadre temporal (Content: 'donde estuvimos hasta ahora'; Speaker notes: apertura 'hasta aca, todo paso en la superficie de chat') se ajustaron para la nueva posicion, ya que la slide paso de estar despues de 3 secciones de chat a ser la apertura de toda la charla; todo lo demas (ASCII, ascii-note, Sources, feedback [closed] de 2026-06-08) se preservo intacto.
  tags: [move, restructure, split]
- talk: claude-cowork
  date: 2026-07-30
  location: Section "1. Advance Chat: el chat de uso diario, llevado más lejos"
  feedback: "El chat como viene y sus límites desaparece y es parte de una seccion advance chat."
  resolution: Seccion 1 renombrada de 'El chat como viene y sus limites' a '1. Advance Chat: el chat de uso diario, llevado mas lejos'; conserva verbatim la slide 'El chat responde de memoria' y su Goal se amplio para cerrar con el adelanto de Advance Chat (Conectores y Search).
  tags: [rename, restructure]
- talk: claude-cowork
  date: 2026-07-30
  location: Section "1. Advance Chat: el chat de uso diario, llevado más lejos"
  feedback: "Vamos a introducir un slide sobre Advance Chat capabilities mencionado que hay dos concepto que vamos a introducir: Connectores y Search"
  resolution: Insertada nueva slide 1.2 'Advance Chat: dos capacidades que vienen' al final de la Seccion 1 (bridge/teaser corto, sin profundizar): nombra Conectores y Search como las dos capacidades que la Seccion 2 desarrolla en profundidad.
  tags: [add-slide, roadmap]
- talk: intro-curso-mim
  date: 2026-07-30
  location: Slide "1. ¿Preguntas?"
  feedback: "El slide de Q & A dice preguntas 3 veces. Revisaste correctamnete la asignacion ?"
  resolution: Se mantuvo el pin single-point, pero se eliminó la duplicación entre título y punto central: la slide conserva ‘¿Preguntas?’ como título y ahora usa ‘Cronograma, evaluación o logística: conversemos ahora’ como contenido.
  tags: [deduplication, template-assignment]
- talk: claude-cowork
  date: 2026-07-30
  location: Agenda / documento completo
  feedback: "Veamos como reoganizar en las siguientes secciones: Introduction (Anthropic, Objetivo, Claude Desktop en general) / Claude Desktop - Chat / Connectores / Automatizacion / Mission (nuevo slide que solo divide) / Claude Cowork / Knowleade & Ouput (all content about MD) / Projects / Instructions / Skils / Subagents."
  resolution: Reestructura a 11 secciones en el orden pedido, sin agregar slides de contenido. La ex-Apertura pasa a Seccion 1 (Introduccion). La ex-Seccion 4 (Cowork, 12 slides) se abrio en cinco secciones tematicas: Claude Cowork (6), Knowledge & Output (7), Projects (8), Instrucciones (9), mas las ya existentes Skills (10) y Subagentes (11). Agenda reescrita (arco narrativo + lista de 11 secciones); goals nuevos para las 4 secciones sin header previo; renumeracion de slides dentro de cada seccion.
  tags: [restructure, bad-order, split, rename]
- talk: claude-cowork
  date: 2026-07-30
  location: Seccion 5 "La mision"
  feedback: "Mission (nuevo slide que solo divide)" + "No agregar nuevos slides"
  resolution: Los dos pedidos se reconciliaron reutilizando la placa divisoria que ya existia ('Fin de la parte 1', ex-4.3) en vez de crear una slide nueva. Decision del presentador consultada en chat: se reemplaza el corte de clase por la mision. Retitulada 'La mision: Faro', ASCII y Content reescritos para presentar a Faro (el analista de mercado de Atlas) y anunciar que se arma pieza por pieza; el corte de clase baja a Speaker notes como sugerencia de pausa.
  tags: [restructure, rename, slide-content, add-visual]
- talk: claude-cowork
  date: 2026-07-30
  location: Secciones 8 y 9 / documento completo
  feedback: "Borremos Instrucciones como seccion y que sea parte de projects." + "Listo, appliquemos estos cambios" (aprobacion de la tabla de titulos propuesta en chat)
  resolution: (1) La seccion 'Instrucciones' se elimino como seccion propia; su unica slide paso a ser 8.3, dentro de Projects, despues del selector de carpetas. Secciones 10 y 11 renumeradas a 9 y 10; el deck queda en 10 secciones y 30 slides. Goal de Projects reescrito para incluir las Instrucciones; Agenda (lista + arco narrativo) y las referencias cruzadas actualizadas (Skills seccion 10 -> 9; Open questions slides 10.1-10.2 -> 9.1-9.2 y 11.1 -> 10.1). (2) Aplicada la tabla de titulos completa: 24 slides retituladas para sacar jerga ('sabores'), nombres largos y solapamientos (1.3 vs 1.4 se pisaban; 7.1 y 9.3 sonaban iguales). La 4.2 quedo '¿Donde corre? Local o nube', alineada con el cambio de terminologia a Schedule.
  tags: [restructure, rename, cut, slide-content]
- talk: claude-cowork
  date: 2026-07-30
  location: Secciones 5 y 11 / frontmatter / slide 1.1
  feedback: "Agregar en 11 - otro La mission. Existen 2" + "La presentacion se deberia llamar Claude Desktop - Chat & Cowork" + "Tambien el autor el Paulo Veiga y Marco Sanchez Sorondo" + "Revisar el titulo tiene que ser la misma que introduction presentation."
  resolution: (1) La mision se parte en dos placas divisorias, espejando mission.md ("las dos partes"): seccion 5 'La mision, parte 1: Faro en el chat' (se resuelve con conectores y Schedule, lo ya visto) y seccion 11 NUEVA 'La mision, parte 2: Faro en Cowork' (Projects, Instrucciones, .md, Skills y Subagentes; con la nota de mission.md de que la parte 2 no exige la parte 1 resuelta). Placa ASCII gemela de la primera. Deck: 11 secciones, 31 slides. Los nombres de seccion se diferencian con 'parte 1' y 'parte 2' porque el roadmap del template resuelve la seccion activa por nombre y dos entradas identicas lo dejarian ambiguo. (2) frontmatter class: -> 'Claude Desktop - Chat & Cowork'. (3) frontmatter presenter: -> 'Paulo Veiga y Marco Sanchez Sorondo'. (4) Alineado el titulo con la apertura: la slide 1.1 abre con el nombre exacto de la charla, y se retiro 'Advance Chat' de la prosa viva (queda solo en el audit trail), incluida la lead de la slide 2.2.
  tags: [add-slide, restructure, rename, slide-content, terminology]
- talk: claude-cowork
  date: 2026-07-30
  location: Slide 3.2 "El primer conector: busqueda web"
  feedback: "cambiemos El primer conector: busqueda web Caso 1: Web Search Connector"
  resolution: Slide retitulada "Caso 1: Web Search Connector" y movida a 3.3 por la reordenacion de la seccion. Content, ASCII, ascii-note, Sources y notes sin cambios: el titulo ya instala el encuadre de "casos" y no hizo falta linea de enlace.
  tags: [rename, move]
- talk: claude-cowork
  date: 2026-07-30
  location: Slide 3.2 "El primer conector: busqueda web"
  feedback: "agregemos tambien un slide que es Caso 2: Claude In Chrome. Explicar el connector desde el lado funcional."
  resolution: Slide nueva 3.4 "Caso 2: Claude in Chrome", explicada desde lo funcional: extension de Chrome con panel lateral, trabaja dentro de la sesion ya iniciada, navega/hace clic/completa formularios/maneja pestanas, conocimiento incorporado de Slack, Google Calendar, Gmail, Google Docs y GitHub, disponibilidad en planes pagos y solo en Chrome de escritorio, y se habilita desde Connectors en Claude Desktop. ASCII nuevo (pagina abierta + panel lateral, flecha de lectura y flecha de accion). Todo verificado 2026-07-30 contra la doc oficial de Anthropic (support 12012173), citada como fuente del proveedor.
  tags: [add-slide, slide-content, add-visual, sources]
- talk: claude-cowork
  date: 2026-07-30
  location: Slide 3.2 "El primer conector: busqueda web"
  feedback: "Agregar una slide sobre que existen Out of The Box connectors Y Customs"
  resolution: Slide nueva 3.6 "Out of the box y externos" con la taxonomia en ASCII de dos ramas. El eje es "out of the box vs externos": el presentador corrigio la palabra "custom" en chat, asi que la familia se nombra "externos" en todo el deck. Se agrega que toda la rama externa se conecta por protocolo MCP y que el criterio de confianza cambia entre las dos familias (el catalogo paso por Anthropic, un conector externo no).
  tags: [add-slide, add-visual, terminology, slide-content]
- talk: claude-cowork
  date: 2026-07-30
  location: Slide 3.2 "El primer conector: busqueda web"
  feedback: "Mover ## 4. Donde se buscan y como se conectan y este se sria aout of the box"
  resolution: La slide "Donde se buscan y como se conectan" se movio a 3.7 y se retitulo "Out of the box: donde se buscan y como se conectan", como cara practica de esa familia. Conserva sus dos capturas (connectors_directory.png, connector_browser.png). El bullet "De donde salen: directorio / comunidad / propios (custom)" se retiro porque la taxonomia ahora vive en 3.6; el criterio de confianza y el ejemplo de MT Newswires (con el pedido de noticias de YPF, recuperado de la ex-3.3) quedan en la slide.
  tags: [move, rename, slide-content]
- talk: claude-cowork
  date: 2026-07-30
  location: Slide 3.5 "Los conectores no solo traen: tambien hacen"
  feedback: "Mover ## 1. Que es un conector despues de ue es un connector. El titulo deberia tambien revisando."
  resolution: La slide se movio a 3.2, inmediatamente despues de "Que es un conector", y se retitulo "Los conectores tambien actuan" (mas corto, sin la formula "no solo X: tambien Y"). Bloque movido intacto (Content, ASCII, ascii-note, Sources). El puntero adelantado "Un chat que se informa y actua puede trabajar solo (seccion 4)" se reubico al cierre de la seccion (3.8), porque desde la posicion 2 disparaba demasiado temprano; las notes se reescribieron en la apertura y el cierre por el mismo motivo.
  tags: [move, rename, bad-order, slide-content]
- talk: claude-cowork
  date: 2026-07-30
  location: Section 6 "Claude Cowork" (slides 6.1-6.4)
  feedback: "[Composer audit, blocker 3 - time budget] Recortar la Seccion 6 de ~21 a 18 min de Tiempo objetivo, sin borrar slides ni bullets de Content con informacion unica."
  resolution: Re-sumada la seccion contra el draft.md actual (no coincidia con el baseline del audit): 6.1 sin cambios (2 min); 6.2 "La nueva habilidad base" recorto un parrafo de notes duplicado verbatim con 6.1 (4.5 a 3 min); 6.2bis "De chatear a delegar" notes comprimidas (5 a 4 min); 6.3 "El mapa" notes fusionadas sin perder beats (3.5 a 3 min); 6.4 "Demo" notes de la demo ajustadas de pacing, sin cortar el ejercicio en vivo (8 a 6 min). Nuevo total de seccion: 18 min, sobre contenido de Content intacto.
  tags: [time-budget, compact]
- talk: claude-cowork
  date: 2026-07-30
  location: Section 8 "Projects" (slides 8.1-8.3)
  feedback: "[Composer audit, blocker 3 - time budget] Recortar la Seccion 8 de 17 a 11 min de Tiempo objetivo."
  resolution: Notes recortadas en las 3 slides (8.1 el contenedor, 8.2 conceder carpeta, 8.3 Instrucciones), sin tocar bullets de Content ni las capturas de pantalla: 7 a 4 min, 3 a 2 min, 7 a 5 min. Nuevo total de seccion: 11 min, coincide con el target del audit.
  tags: [time-budget, compact]
- talk: claude-cowork
  date: 2026-07-30
  location: Section 10 "Subagentes" (slide 10.1)
  feedback: "[Composer audit, blocker 3 - time budget] Recortar la Seccion 10 de 7 a 4 min de Tiempo objetivo."
  resolution: Notes de la unica slide de la seccion comprimidas a la mitad (fan-out, criterio Skill-vs-Subagente, como se agrega), Content y ASCII intactos. Nuevo total de seccion: 4 min, coincide con el target del audit.
  tags: [time-budget, compact]
- talk: claude-cowork
  date: 2026-07-30
  location: Slide 9.2 "Como se crea una Skill en Cowork"
  feedback: "[Composer audit, blocker 3 - time budget] Recortar la slide 9.2 de 6 a 5 min de Tiempo objetivo."
  resolution: Notes recortadas (retirado un comentario meta sobre el draft y el aviso de vigencia acortado), Content, capturas y ASCII intactos. Nuevo tiempo de slide: 5 min.
  tags: [time-budget, compact]
- talk: claude-cowork
  date: 2026-07-31
  location: Slide 1.1 "Qué vamos a hacer hoy" (Sección 1, Introducción)
  origin: presenter-chat
  feedback: "Reemplazar la slide de apertura por dos: primero el problema (horas en trabajo manual, información dispersa, la barrera de saber programar) y después cómo lo vamos a atacar (agentes de IA que ejecutan trabajo, Claude Desktop con sus dos caras, el camino de la clase). Contenido aprobado verbatim."
  resolution: La slide 1.1 se partió en dos, con el texto verbatim aprobado. Nueva 1.1 "El problema: horas que se van en trabajo manual" (tres bullets de dolor) y nueva 1.2 "Cómo lo vamos a atacar" (agentes, herramienta, camino), cada una con su directiva `<!-- generate-image: right | ... -->` y ~2 min de Tiempo objetivo. "Quién es Anthropic" pasó a 1.3 y "Las cuatro herramientas de Claude" a 1.4. Ajustados el "Goal of this section" de la Sección 1 (ahora abre por el problema) y la cláusula de apertura del arco narrativo de la Agenda (problema → solución). Sources de las dos slides nuevas en el estilo organizativo del deck; la única cita de producto (Claude Desktop, dos caras) reapunta a la product page de Cowork ya citada. Total del deck: 114.5 → 117.5 min.
  tags: [split, add-slide, add-visual, slide-content, positioning, roadmap, time-budget]
- talk: claude-cowork
  date: 2026-07-31
  location: Slide 9.2 "Cómo se crea una Skill en Cowork" (Sección 9)
  origin: composer-audit
  feedback: "[major] La peor slide del deck por lejos: un bullet de entrada + tres caminos numerados + DOS capturas + un bullet + cuatro bullets más + un diagrama ASCII. Son dos imágenes Y un diagrama Y ~9 bullets contra un techo de un visual más ≤5 bullets. Además carga cuatro ideas independientes: los tres caminos de creación, el menú '+' del chat, los requisitos (slash commands / Code execution) y la trampa del Save. Sugerido: partir en 9.2a (los tres caminos del menú Agregar + skills-panel.png + el ASCII) y 9.2b (desde el chat: /skill-creator + skills-menu-chat.png + la trampa del Save); los requisitos bajan a Speaker notes."
  resolution: "Aplicado el split como lo sugirió el Composer, con el reparto de assets prescrito. Sección 9 pasa de 3 a 4 slides. Nueva 9.2 \"Crear una Skill desde el panel\" (30c): 1 bullet de entrada + `skills-panel.png` + el bloque ASCII con su ascii-note, ambos sin editar. Los tres caminos numerados NO se mudaron a la otra mitad ni se conservaron en lámina: son exactamente las tres cajas del menú Agregar que el ASCII ya dibuja y que su `emphasize` nombra como bloque, así que bajaron a Speaker notes por la regla de redundancia de Mayer — es lo que deja la mitad A en 1 bullet + visual, dentro del techo. Nueva 9.3 \"Crear una Skill desde el chat\" (29c): el menú \"+\", `skills-menu-chat.png`, `/skill-creator` y la trampa del Save (3 bullets + 1 imagen). Requisitos a notes: Code execution habilitado y el set reducido de slash commands (con el tip de tipear `/`), ambos en las notes de 9.3, donde vive el camino por comando. Ex 9.3 \"Un SKILL.md por dentro\" renumerada a 9.4 sin tocar contenido. Tiempo: 5 min → 3 + 3 (con demo cada una), el único +1 del dispatch, contra los -4 de los otros cuatro ítems. FENCE COUNT SIN CAMBIOS: el bloque ASCII se mudó entero a la mitad A, ni uno nuevo ni uno borrado (26 bloques: 24 ascii + 1 markdown + 1 text, verificado antes y después). Las dos capturas quedan ahora en slides distintas y ambas resuelven en disco. Cross-refs barridos: las notes de 9.1 (\"la creación paso a paso viene en la próxima slide; la anatomía del archivo, en la siguiente\") reapuntadas a las dos slides siguientes más el cierre de sección; el Goal de la Sección 9 reescrito a \"por sus dos caminos\"; la entrada de Open questions sobre slash commands (\"slides 9.1–9.2\") corregida a 9.2–9.3, que es donde vive el claim. En las notes de la mitad A se explicita que el diagrama adelanta el camino por chat y la compuerta del Save, para que el presentador los anticipe en una frase y no los desarrolle ahí. Sources repartidas: la captura de primera mano se partió por lo que cada mitad afirma (menú Agregar → 9.2; skill-creator y slash commands → 9.3), support 12512198 (doc atrasada, solo camino ZIP) a 9.2 y support 12512180 (habilitar desde el panel + Code execution) a 9.3, que es la que enseña la trampa. Sin tocar: el ASCII, su ascii-note, los claims verificados y sus hedges."
  tags: [split, add-slide, too-dense, redundancy, compact, move, slide-content, rename, time-budget]
- talk: claude-cowork
  date: 2026-07-31
  location: Slide 8.1 "Un Project: carpeta, memoria e instrucciones" (Sección 8)
  origin: composer-audit
  feedback: "[major] Seis bullets, sin visual, en un slide fundacional — y el bullet 5 (\"El usuario concede las carpetas con el explorador de archivos del sistema operativo\") está repetido verbatim como bullet 1 de 8.2, que es donde vive la captura. El título mide 47 caracteres contra el techo de 40. Sugerido: bajar los bullets 5–6 (pertenecen a 8.2), acortar el título a \"Qué es un Project\", y considerar promover \"tres capas persistentes\" a un ASCII chico porque tiene forma."
  resolution: "Aplicados el trim y el retítulo. Título \"Un Project: carpeta, memoria e instrucciones\" (47c) → \"Qué es un Project\" (17c); el compuesto colapsa y las tres piezas las sigue diciendo el bullet 1. Bullets 6 → 4: fuera el bullet 5, que era duplicación literal del bullet 1 de 8.2 (merge puro, la sustancia ya vive allá con su captura), y fuera el bullet 6 (buena práctica de carpeta dedicada + sin datos confidenciales), que se mudó a las Speaker notes de 8.2, donde está el beat de seguridad y la lámina del selector: salió de acá y aterrizó allá, sin duplicar y sin agregarle un bullet a 8.2. Notes de 8.1 reescritas en consecuencia (el control por explorador de archivos se anticipa en una frase y se remite a la lámina siguiente). Tiempo 4 → 3 min. ASCII DE \"TRES CAPAS\" EVALUADO Y NO HECHO, por directiva explícita del dispatch (el fence count debía quedar fijo en esta pasada por una preocupación abierta en el pipeline de render) y además por criterio propio: \"Instrucciones · Knowledge base · Chats\" es una enumeración plana de tres etiquetas, no una forma (ni flujo, ni jerarquía, ni comparación), y el único aspecto con forma del Project —que contiene carpeta, memoria e instrucciones— ya lo dibuja la pila del mapa de 6.4. Se reporta al presentador como no recomendado; si igual lo quiere, es un dispatch aparte. Sin tocar: Sources ni el resto de la sección."
  tags: [compact, cut, redundancy, move, rename, too-dense, slide-content, time-budget]
- talk: claude-cowork
  date: 2026-07-31
  location: Talk completo — Thesis, Agenda, Open questions, Cut material y refs cruzadas de las 6 secciones + Conclusions
  origin: presenter-chat
  feedback: "Partir la charla de 120 min en dos clases. Este folder se queda como PARTE 2 (Cowork en adelante); la parte 1 (chat, conectores, Schedule, misión parte 1) se va a un folder nuevo, talks/claude-desktop-chat. Alcance del framing: mínimo mecánico — no autorizar slides nuevas, ni lámina de apertura, ni recap de la parte 1; solo lo que el formato exige."
  resolution: "El corte de secciones lo hizo un script (ex 6-11 → 1-6, ya contiguas); acá se hizo el encuadre. THESIS reescrita para esta charla sola: declara el chat extendido (conectores + Schedule) como material de la clase anterior y punto de partida, y pone el claim en el salto a Cowork sobre carpetas y archivos reales más la delegación combinando .md, Projects, Instrucciones, Skills y Subagentes; dice explícitamente que no vuelve sobre la parte 1. AGENDA reescrita en sus dos mitades: el Narrative arc narra ahora solo las seis secciones nuevas más las Conclusions, en la misma voz densa de un párrafo, y la lista Sections pasa de 11 a 6 ítems que coinciden 1 a 1 con los H1 (de paso se resolvió la discrepancia cosmética heredada 'Knowledge & Output (.md)' vs el H1). BARRIDO DE 27 REFS CRUZADAS en 8 slides, la parte de más valor del pase: 12 números internos viejos renumerados (notes de 1.4 con sus cuatro punteros de sección 7/8/9/10 → 2/3/4/5; 2.2 Content y notes, Skills 9 → 4; 2.3 notes, la placa de la misión 11.1 → 6.1; 4.4 Content + ascii-note + notes, la sección 7 → 2; 6.1 Content y notes, el flujo de la sección 7 → 2) y 15 referencias hacia atrás a material de la parte 1 REFORMULADAS a 'la clase anterior' en vez de borradas, para que el hilo entre las dos clases se siga oyendo (1.1, 1.3 Content y notes, 1.4 en sus tres capas —el mapa pasa a presentarse como el de las dos clases y los tres bloques '(visto)' quedan atribuidos a la anterior—, 6.1 goal/Content/notes, Conclusions.1 Content + ascii-note + notes, Conclusions.2 notes). En 6.1 el 'no hace falta haber resuelto la parte 1' se puso en negrita y se reforzó en las notes, porque tras el split es más importante, no menos. En Conclusions.1 el loop sigue abriendo con [Schedule] dispara —el ASCII no se tocó— pero la prosa de alrededor ahora dice que ese disparador es pieza de la clase anterior, y el 'arco de hoy' pasó a 'arco completo' partido en clase anterior / hoy. OPEN QUESTIONS podado: fuera las 4 entradas exclusivas de la parte 1 (URLs de round 4, tareas programadas en el chat, capacidad ejecutiva por conector, sourcing de Gemini) y filtrada la de URLs de round 3; renumeradas 6.5 → 1.5 (x3), 9.2–9.3 → 4.2–4.3, 10.1 → 5.1, 6.4 → 1.4; dos entradas nuevas, la del split con los artefactos que quedaron obsoletos y la de 'sin recap de la parte 1' como decisión consciente. CUT MATERIAL podado: fuera el detalle mecánico del Schedule de Cowork; reencuadradas por numeración las tres entradas que citaban slides viejas. La placa ASCII de 6.1 quedó intacta byte a byte; se deja anotado que su restricción de gemeleo con la placa de la parte 1 ya no se puede verificar dentro de un solo archivo, porque la gemela vive ahora en el otro Talk. Presenter feedback vacío en las 27 apariciones. Verificaciones 9/9 PASS: YAML OK con class 'Claude Cowork'; 13 bloques de fence pareados sin cambio; 5 image refs y 2 citas de corpus resuelven; secciones 1-6 y slides contiguos; Agenda 1 a 1 con los H1; 0 [open] / 0 [closed]; grep de numeración vieja limpio; Tiempo objetivo total 64,5 min sobre 19 slides, contra un duration declarado de 60 min (a confirmar). NO SE TOCARON, y quedan desactualizados a propósito: final.md, output/slide-model.json, output/html/index.html (describen el deck combinado) y los slugs s6-*..s11-* de images/, que el próximo Polish re-deriva y conviene seguir de un polish_ascii.py gc."
  tags: [split-talk, restructure, split, cut, roadmap, positioning, slide-content, time-budget]
- talk: claude-desktop-chat
  date: 2026-07-31
  location: Conclusions.1 "Qué nos llevamos de esta clase" (nueva) + Agenda (Narrative arc) + slide 5.1 (Speaker notes)
  origin: presenter-chat
  feedback: "Agregar una lámina de cierre que resuma lo que se vio en la clase. Tras el split, este Talk no tenía bloque `# Conclusions`: terminaba en la placa de misión parte 1, porque el encuadre del split había sido mínimo mecánico y sin slides nuevas."
  resolution: "Bloque `# Conclusions` nuevo, con UNA slide, ubicado después de `# 5. La misión · parte 1` y antes de `# Open questions`, siguiendo el patrón del Talk hermano (bloque no numerado, sin `Goal of this section` y sin `**Presenter feedback:**` a nivel bloque; Conclusions NO se agregó a la lista `Sections (in delivery order)`, que sigue 1:1 con los cinco H1 numerados). Título `## 1. Qué nos llevamos de esta clase` (30c, bajo el techo de 40 que varias slides del deck ya violan). Cinco bullets, uno por beat del arco real: el chat de fábrica que responde de memoria con sus tres límites; los conectores que lo sacan del aislamiento y además ejecutan acciones con autorización y revisión humana; los dos casos (búsqueda web y Claude in Chrome, con el prompt injection) más la división out of the box vs externos por MCP; Schedule con la pregunta de dónde corre; y la parte 1 de la misión resuelta sin salir del chat, con el puente explícito a Claude Cowork como cierre. Sin claims nuevos: cada afirmación ya está sourceada en su slide de origen, y `### Sources` lo declara en el estilo de slide organizativa que el deck ya usa en 1.1 y 1.2. DIAGRAMA: NO se agregó, por decisión. El arco de cuatro beats (chat de memoria → conectores → Schedule → misión) es una secuencia de etiquetas, no una forma; un ASCII de cuatro cajas en fila repetiría los bullets sin agregar información, y la slide ya está en el tope de densidad. El deck queda en 13 bloques ASCII, sin cambios. EFECTOS COLATERALES CORREGIDOS: el `Narrative arc` de la Agenda cerraba la clase en la placa de misión, ahora suma la cláusula del repaso de cierre; las Speaker notes de 5.1, editadas en el split para decir que era la última lámina de la clase, ahora anuncian el repaso que viene y avisan de no cerrar del todo ahí. Tiempo de la slide: ~3 min, contra los 10 de margen que había. Total del deck 50 → 53 min sobre 19 slides, con `duration: 60 min (a confirmar)`; la entrada de Open questions sobre la duración se actualizó con los números nuevos. `### Presenter feedback` presente y vacío, como en todo el deck (decisión permanente del presentador). VERIFICACIONES 8/8 PASS: YAML parsea con `class: \"Claude Desktop - Chat\"`; 26 líneas de fence = 13 bloques pareados, sin bloques nuevos; las 2 referencias de imagen resuelven en `images/`; secciones 1-5 contiguas e intactas y Conclusions con exactamente 1 slide; Agenda 1:1 con los cinco H1 numerados (Conclusions correctamente ausente); 19 `### Presenter feedback` + 7 `**Presenter feedback:**`, todos vacíos, 0 `[open]` y 0 `[closed]`; título de 30 caracteres; total 53 min. `final.md` y `output/` NO se tocaron y quedan desactualizados a propósito: el presentador re-corre Polish y Render."
  tags: [add-slide, slide-content, split-talk, roadmap, positioning, time-budget]
- talk: claude-cowork
  date: 2026-07-31
  location: Slide Conclusions.1 "Repaso: las piezas y cómo se combinan" (nueva) + Agenda (Narrative arc) + notes de Conclusions.2
  origin: presenter-chat
  feedback: "Agregar una slide de conclusiones que resuma lo que se vio en la clase. Las dos que hay no son un repaso: la primera es el loop de Faro (el payoff de la misión) y la segunda el beat de gobernanza. No ponerla última, el deck cierra a propósito en los cuidados."
  resolution: "Slide nueva insertada PRIMERA en Conclusions (repaso → loop de Faro → cuidados), con renumeración 1→2 y 2→3. Razón de la ubicación: el loop de Faro termina con una pregunta retórica al público ('¿Qué otra tarea recurrente podrían delegarle a su propio Faro?') y un repaso plano después de ese gancho lo desinfla; además el orden material → aplicación → advertencias es el mismo que usa cada sección de la charla. Título 'Repaso: las piezas y cómo se combinan' (37c). Cinco bullets, uno por beat del arco: el chat extendido de la clase anterior como base y Cowork bajando a la computadora; el cambio de rol a delegar un resultado completo; los .md como formato de trabajo con el entregable generado al final; el Project sobre carpeta concedida con las Instrucciones como contrato; Skills y Subagentes, cerrando con la idea organizadora de que las piezas se combinan y cada trabajo usa solo las que necesita. Sin claims nuevos: cada punto ya está enseñado y sourceado en 1.1, 1.3, 2.3, 3.1, 3.3, 4.1 y 5.1, y Sources lo dice explícito además de citar los dos records del corpus. SIN DIAGRAMA a propósito: el mapa de 1.4 ya es esta misma lista dibujada como bloques apilados, así que un segundo diagrama de las mismas piezas sería redundancia de Mayer (el audit del Composer ya venía marcando redundancia acá); las notes mandan a volver un momento a 1.4 si hace falta apoyo visual. Ajustes de vecindad: el Narrative arc de la Agenda ahora describe el cierre en tres tiempos (repaso, loop, gobernanza), y las notes de Conclusions.2 perdieron las dos instrucciones que quedaron duplicadas ('recordar el arco entero' y 'repasar las piezas en una línea cada una'), reemplazadas por la indicación de que el repaso ya pasó y de que el trabajo de esa lámina es el diagrama. Registro impersonal per la regla propia de desrobotizar sobre segunda persona en láminas; sin em dashes en prosa nueva. TIEMPO: la slide va a ~2 min y el total pasa de 64,5 a 66,5 min contra duration 60 min (a confirmar); recomendación registrada y NO aplicada, bajar Conclusions.2 (el loop) de 5 a 3 min, porque el repaso nuevo ya cubre sus bullets de arco y piezas. Presenter feedback presente y vacío (28 campos, todos vacíos, 0 [open] / 0 [closed]). Verificaciones 8/8 PASS. No se tocaron final.md ni output/."
  tags: [add-slide, restructure, bad-order, slide-content, redundancy, time-budget]
- talk: claude-desktop-chat
  date: 2026-07-31
  location: Conclusions.1 (retitulada "El lunes: qué hacer con esto") + Agenda (Narrative arc) + slide 5.1 (Speaker notes)
  origin: presenter-chat
  feedback: "Más que un summary, un wrap-up."
  resolution: "Refinamiento del pedido anterior (la slide de cierre agregada el mismo día). La versión que había era un summary: cinco bullets, uno por sección, en orden de dictado (chat de memoria → conectores → dos casos y la división → Schedule → la misión), o sea un índice en pasado para gente que acababa de sentarse a ver todo eso. Reescrita como wrap-up: contesta '¿y ahora qué?' en vez de '¿qué vimos?'. TÍTULO 'Qué nos llevamos de esta clase' (30c) → 'El lunes: qué hacer con esto' (28c), que ancla el cierre en la acción y respeta el patrón de dos puntos del deck. CONTENT de 5 bullets a 4, uno por beat de cierre en vez de uno por sección: (1) la idea única, el chat consulta información actual y ejecuta acciones sobre mail y agenda, y eso se resuelve con configuración, sin instalar nada ni escribir código; (2) lo accionable ya, activar la búsqueda, conectar mail y agenda y dejar programado un trabajo recurrente; (3) el cuidado como última palabra del tema y no como bullet enterrado, ninguna acción que importe se ejecuta sin aprobación humana y Anthropic documenta el prompt injection como riesgo abierto que no es cero; (4) hacia dónde sigue, la segunda clase retoma este chat extendido y sigue en Claude Cowork sobre carpetas y archivos. Sin claims nuevos: los cuatro puntos ya están enseñados y sourceados en 2.1, 3.2, 3.3, 3.6, 3.8, 4.1 y 5.1, y `### Sources` no cambió, sigue en el estilo de slide organizativa. TRES REGLAS PROPIAS DE desrobotizar cambiaron la redacción respecto del borrador natural: la fórmula de transformación 'deja de X y pasa a Y' (que era literalmente como venía formulado el beat de la idea única) se reemplazó por el estado nuevo dicho plano; la etiqueta autorreferente tipo 'la idea que ordena todo' se cortó del bullet y quedó solo en las notas del orador; el registro de slide se mantuvo impersonal ('la cuenta que ya está en uso' en vez de 'la cuenta que ya tienen'), con la segunda persona reservada a las Speaker notes. Sin em dashes. SIGUE SIN DIAGRAMA, misma razón que antes y con más fuerza: cuatro etiquetas en fila no son una forma; el deck queda en 13 bloques ASCII. SPEAKER NOTES reescritas de repaso a cierre: arrancan diciendo que la lámina no vuelve sobre el temario, recorren los cuatro beats, marcan la advertencia como última palabra del tema con puntero a 3.6, y cierran con el puente a Cowork y la consigna antes del Q&A; `Tiempo objetivo: ~3 min` sin cambio, así que el total del deck sigue en 53 min sobre 19 slides. VECINDAD: el `Narrative arc` de la Agenda cerraba con 'un repaso corto de las cuatro piezas de la clase', que ya no describía la lámina, y ahora describe el cierre en cuatro tiempos; las notes de 5.1 decían 'la siguiente recorre lo que se vio' y ahora dicen 'la siguiente dice qué hacer el lunes con lo visto'. `Sections (in delivery order)` sin tocar. Presenter feedback presente y vacío. Verificaciones 8/8 PASS. `final.md` y `output/` no se tocaron y quedan desactualizados a propósito."
  tags: [slide-content, positioning, roadmap, add-slide, time-budget]
- talk: claude-cowork
  date: 2026-07-31
  location: Conclusions.2 (retitulada "Lo que se llevan: cambió el rol", movida de 1 a 2) + Conclusions.1 (loop de Faro, renumerada y notes) + Agenda (Narrative arc) + Open questions
  origin: presenter-chat
  feedback: "Más que un summary, un wrap-up."
  resolution: "Refinamiento del pedido anterior (la slide de cierre agregada el mismo día). Lo que había era un summary: cinco bullets, uno por sección, en orden de dictado (Cowork → delegar → .md → Projects/Instrucciones → Skills/Subagentes), o sea un índice en pasado para gente que acababa de ver todo eso. Reescrita como wrap-up, que contesta '¿y ahora qué?' en vez de '¿qué vimos?'. UBICACIÓN REVISADA Y CAMBIADA: de primera a SEGUNDA en Conclusions, orden nuevo loop de Faro → wrap-up → cuidados (renumeración: loop 2→1, wrap-up →2, cuidados sigue 3). El argumento que la había puesto primera era que un recap plano después del gancho del loop lo desinflaba; con un wrap-up se da vuelta, porque el beat accionable del wrap-up ('elegí una tarea recurrente y armala una vez') es literalmente la respuesta a la pregunta con la que cierra el loop ('¿Qué otra tarea recurrente podrían delegarle a su propio Faro?'): antes se la roba, después la contesta. Segunda razón: un wrap-up es un cierre y el cierre del deck es la lámina de gobernanza, así que el wrap-up tiene que quedar pegado a ella. No se movió a última por instrucción explícita. TÍTULO 'Repaso: las piezas y cómo se combinan' (37c) → 'Lo que se llevan: cambió el rol' (31c), que respeta el patrón de dos puntos del deck. CONTENT de 5 bullets, uno por beat de cierre en vez de uno por sección: (1) el rol cambió, ahora se delega un resultado completo y se guía el proceso; (2) los .md, el Project, las Instrucciones, las Skills y los Subagentes son piezas al servicio de eso y cada trabajo usa solo las que necesita; (3) el chat extendido de la clase anterior sigue en pie y se le suma la computadora, en una sola cláusula; (4) la consigna para el lunes, elegir una tarea propia que se repite todas las semanas y armarla una sola vez; (5) la barrera de entrada en cero, se opera en español y no hace falta escribir código. Sin claims nuevos: todo ya enseñado y sourceado en 1.1, 1.3, 1.4, 2.3, 3.1, 3.3, 4.1 y 5.1, y Sources sigue en el estilo de slide organizativa. El caveat opcional ('lo que se arma una vez hay que revisarlo') quedó FUERA del Content a propósito: con el wrap-up pegado a la lámina de cuidados le pisaba el trabajo; se movió a las Speaker notes como puntero a la lámina siguiente. DOS REGLAS PROPIAS DE desrobotizar cambiaron la redacción: el pedido venía formulado como contraste binario ('el cambio no es de herramienta, es de rol'), que cae a la vez en contraste negativo con coma y en fórmula de transformación, así que el beat se conserva pero afirmado plano ('El rol cambió'); y se evitó la hendida de revelación ('lo que cambió es el rol'). Registro impersonal de lámina, segunda persona solo en notas, sin em dashes. SIGUE SIN DIAGRAMA, misma razón: el mapa de 1.4 ya es esta lista dibujada como bloques apilados y un segundo dibujo de las mismas piezas es redundancia de Mayer; el deck queda en 13 bloques de fence. VECINDAD: el Narrative arc de la Agenda describe el cierre en el orden nuevo; las notes del loop perdieron 'la lámina anterior ya repasó las piezas', que dejó de ser cierta al quedar primera, y ganaron la instrucción de dejar la pregunta retórica en el aire porque la contesta la lámina que sigue. TIEMPO: ~2 min sin cambio, el total no creció; corrección de bookkeeping, la suma real de las 20 líneas Tiempo objetivo da 66,0 min y no los 66,5 anotados antes, contra duration 60 min (a confirmar). RECORTE del loop de Faro 5→3 min: se sigue recomendando y sigue SIN APLICAR, pero con justificación nueva, porque la vieja ('el repaso ya cubre sus bullets de arco y piezas') caducó al dejar el wrap-up de enumerar secciones; lo que queda en pie es que esos dos bullets duplican el mapa de 1.4 y que el peso de la lámina está en el diagrama. Presenter feedback presente y vacío (28 campos, todos vacíos, 0 [open] / 0 [closed]). Verificaciones 8/8 PASS. No se tocaron final.md ni output/ ni el Talk hermano."
  tags: [slide-content, positioning, restructure, bad-order, redundancy, time-budget]
- talk: claude-desktop-chat
  date: 2026-07-31
  location: Slide "3. Quién es Anthropic"
  feedback: "Pongamos etas 4 cajas:"
  resolution: Slide 1.3 reescrita con las cuatro cajas del presentador (Que es, Por que existe, Como se estructura, Que la distingue) como items etiquetados, con fuentes por caja.
  tags: [slide-content, restructure, source-request]
- talk: claude-desktop-chat
  date: 2026-07-31
  location: Slide "3. Quién es Anthropic"
  feedback: "Que es"
  resolution: Bullet cortado del presentador; se interpreto como el inicio de la caja 1 'Que es', ya cubierta por la reescritura de la slide.
  tags: [slide-content, unclear-feedback]
- talk: claude-desktop-chat
  date: 2026-07-31
  location: Slide "1. El chat responde de memoria"
  feedback: "Borremos la seccion Claude Chat (Desktop) y el slide "El chat responde de memoria" es parte de connector ahora."
  resolution: La seccion se renombro 'Context augmentation' y quedo como paraguas conceptual (memoria + ICL + las dos vias); Web search y Connectors salieron como secciones propias despues de ella.
  tags: [restructure, section-move]
- talk: claude-desktop-chat
  date: 2026-07-31
  location: Slide "2. Dos formas de enriquecer el modelo"
  feedback: "Lo que viene: conectores y búsqueda. El titulo deberia ser mas "2 formas de enriquecer el modelo""
  resolution: Slide retitulada 'Dos formas de enriquecer el modelo' y reescrita alrededor de las dos vias: buscar en la web y conectar el chat a los sistemas del usuario.
  tags: [slide-title, positioning]
- talk: claude-desktop-chat
  date: 2026-07-31
  location: Slide "1. La misma pregunta, dos modos de responder"
  feedback: "Elevemos esto como una seccion que es "web search". En la terminologia no usemos el termino connector. Lo vamos a introducir luego."
  resolution: Web search es ahora la seccion 3, previa a Connectors; su prosa no usa el termino Connector, que se introduce recien en la seccion 4.
  tags: [restructure, new-section, terminology]
- talk: claude-desktop-chat
  date: 2026-07-31
  location: Slide "1. La misma pregunta, dos modos de responder"
  feedback: ""Regla: si la respuesta pudo cambiar → búsqueda obligada." marcalo como algo imporante."
  resolution: La regla paso a bullet destacado en negrita y con los ejemplos (precios, noticias, versiones, papers, normativa); las Speaker notes la marcan como lo unico que la audiencia tiene que anotar de la seccion.
  tags: [emphasis, slide-content]
- talk: claude-desktop-chat
  date: 2026-07-31
  location: Slide "1. El lunes: qué hacer con esto"
  feedback: "Mover la conclusion antes de la mission"
  resolution: El bloque Conclusions se movio completo delante de la seccion 7; las Speaker notes de ambas laminas y el Narrative arc se reescribieron para el orden nuevo, y el Q&A queda despues de la placa de mission.
  tags: [restructure, bad-order]
- talk: claude-cowork
  date: 2026-07-31
  location: Slide "2. La nueva habilidad base"
  feedback: "borremos este slides. Lo que me gustaria es tomar "El nuevo Excel" y cambuar en "Cowork, de proposito general" que hay una analogia con lo que fue "excel" como herrienta para knowleage workers."
  resolution: Slide 1.2 eliminada; la analogia entro como cuarto bullet de 1.1 ("Hay analistas que la llaman el nuevo Excel...", con la atribucion a la industria y no a Anthropic) y la fuente nextword.substack.com paso a las Sources de 1.1. Las Speaker notes de 1.2 (cuatro decadas de Excel, cuidado de atribucion, cierre sobre alumnos de management) se fundieron en las de 1.1, que subio de 2 a 3 min. El ASCII Excel -> herramientas agenticas quedo archivado completo en Cut material, con su ascii-note; no paso a 1.1 porque esa lamina ya lleva una directiva generate-image. Seccion 1 renumerada de 5 a 4 slides.
  tags: [cut-slide, merge-incorporation, compact, sources]
- talk: claude-cowork
  date: 2026-07-31
  location: Slide "1. Cowork, de proposito general"
  feedback: "Borrar" Eso cambia la forma de trabajar."
  resolution: La frase salio del primer bullet de Content de 1.1, que queda con la primera oracion sola. Se conserva a proposito en el Claim de la Thesis y en el Goal of this section de la Seccion 1, que son prosa de trabajo y no se proyectan.
  tags: [cut, slide-content]
- talk: claude-cowork
  date: 2026-07-31
  location: Slide "3. De chatear a delegar"
  feedback: "El chat quedo extendido en la clase anterior. Lo que cambia ahora es el rol: delegar. ->  "Lo que cambia ahora es el rol: delegar. Que delegamos ?""
  resolution: Primer bullet reescrito como "Lo que cambia ahora es el rol: delegar. Que delegamos?" con ortografia de espanol (signos de apertura y tilde). La referencia a la clase anterior sale de la lamina y sobrevive en las Speaker notes, que ademas ahora contestan la pregunta en vivo con la tabla y el ejemplo del reporte semanal.
  tags: [rewrite, slide-content, compact]
- talk: claude-cowork
  date: 2026-07-31
  location: Slide "3. De chatear a delegar"
  feedback: "poner el ascci a la izquiera y los bullets los items del list a derecha. IMPORTANTE: si no existe template para esto, avisame y voy a introducir cambios en el plugin."
  resolution: NO APLICADO, falta template en el plugin. El catalogo no tiene variante imagen-izquierda: content+image renderiza texto-izquierda / imagen-derecha y su unico layout alternativo es image-top; el aside admite side left pero recorta a full-bleed y esta prohibido para diagramas que se leen. Registrado en Open questions de draft.md, a la espera de que el presentador modifique el plugin. AMPLIADO 2026-07-31: la intencion quedo ademas registrada como metadata en la propia slide, debajo del heading, con la forma de los hints de autor del schema: <!-- layout: image-left --> mas una linea de comentario que explica el pedido y el bloqueo. La clave layout: no esta reconocida todavia, asi que hoy el render la ignora; verificado con polish_ascii.py scan que el conteo de bloques y los warnings no cambian.
  tags: [layout, visual]
- talk: claude-cowork
  date: 2026-07-31
  location: Seccion "4. Skills" (lamina nueva 4.4 "Grabar una Skill")
  feedback: "Let's add in the skill section at the end the 'Record a Skill' slide. It should cover the usage and purpose."
  resolution: Lamina nueva 4.4 "Grabar una Skill", ultima de la Seccion 4, que pasa de 3 a 4 laminas. Seis bullets etiquetados (tercer camino de creacion; donde esta, en el mismo menu "+" del chat de 4.3 y en Configuracion > Habilidades > Agregar; para que sirve, la tarea que uno hace de memoria y le costaria escribir en pasos; que captura, pantalla, clicks, tipeo y voz hasta ~10 min; el cuidado de no tipear contrasenas ni informacion sensible; disponibilidad Pro/Max/Team y solo Mac) mas un ASCII de cuatro tiempos (grabar y narrar > Claude mira > propone la Skill > revisar, editar y guardar) que desemboca en la misma compuerta del Save que marca el diagrama de 4.2. Sources: la doc oficial support 12512198 sostiene todos los datos y el anuncio del 21 de julio de 2026 en la cuenta oficial de Claude en X queda citado como cobertura, para el encuadre de "para que sirve"; se deja explicito que ninguna fuente documenta retencion ni uso para entrenamiento de las grabaciones, asi que el deck no lo afirma y va como pregunta abierta en las Speaker notes. Actualizados el Goal de la Seccion 4 y el Narrative arc (los dos caminos de creacion pasan a tres). Tiempo ~3 min: el tally del deck sube de 58,0 a 61,0 sobre un bloque de 60, anotado en Open questions junto con el watch item de disponibilidad (despliegue gradual, solo Mac, confirmar contra la app antes de la clase) y la actualizacion de la entrada de la Seccion 4, que ahora tiene 4 laminas con la de catalogo todavia pendiente.
  tags: [add-slide, slide-content, add-visual, sources, time-budget]
- talk: claude-cowork
  date: 2026-07-31
  location: Slide "4. Instrucciones: el contrato de trabajo"
  feedback: "Instrucciones. Dividamos este slide en 2. Uno que explique que son las instrucciones."
  resolution: La lamina se partio en dos y la Seccion 3 pasa de 4 a 5 laminas. La 3.4 "Instrucciones: el contrato de trabajo" queda como lamina de concepto (que son, que el usuario las escribe una vez y valen para todos los chats, que conviene que sean cortas y claras, que es el lugar de las reglas no negociables y donde viven: el panel de contexto del Project en la interfaz, no un archivo que se edita a mano) y se lleva la captura nueva. La 3.5 "Un ejemplo de Instrucciones" se lleva el bloque ```text completo byte por byte, con su hint <!-- ascii-render: documentation-only --> intacto arriba de la fence: como la lamina nueva no tiene image ref, sin ese hint el pipeline lo tomaria como diagrama y lo renderizaria a SVG, y es una superficie de codigo. Verificado con polish_ascii.py scan que el bloque sigue saliendo render_hint=documentation-only / documentation_only=true y que el conteo de bloques (10) y los warnings no cambian. Alrededor del bloque quedo lo minimo: una linea de lead y un bullet que pone el foco en la REGLA DE ORO como la restriccion dura que se fija ahi. Las Sources se repartieron (corpus/agentic-ai-deck.zip.md con el panel de contexto y la matriz 3.3 en la de concepto; "corpus/mision - auto.zip.md" con el texto exacto de las Instrucciones de Atlas en la del ejemplo) y las Speaker notes tambien, sin perder nada: el "en lugar de re-explicarle el contexto cada vez" y el donde-viven con el concepto; el recorrido del ejemplo y el detalle de la regla de oro con el ejemplo. Los 5 min originales se repartieron ~2 (concepto) + ~3 (ejemplo), asi que el tally del deck SE MANTIENE en 64,0 sobre un bloque de 60 y las lineas "Tiempo objetivo" pasan de 21 a 22. Actualizados el Goal de la Seccion 3 y el Narrative arc. Barrido de referencias cruzadas a "3.4": la unica que apuntaba a Instrucciones, en las Sources de Conclusions.2, sigue siendo correcta porque el concepto se quedo en 3.4; el candidato de recorte "3.4 de 5 a 4 min" de Open questions se reemplazo por "3.5 de 3 a 2 min".
  tags: [split, add-slide, slide-content, time-budget]
- talk: claude-cowork
  date: 2026-07-31
  location: Slide "3. El mapa: piezas que se apilan" (Seccion 1)
  feedback: "Es posible que 'Cada bloque resuelve un problema conocido y se apila sobre el anterior; ...' de la diagrama necesita resaltado. Si es una limitacion del style template, avisame."
  resolution: La linea de lead dejo de ser un parrafo suelto y paso a llevar un rotulo en negrita al frente, "**Idea clave:**", que es el recurso de enfasis que el schema de draft admite en el Content y que el render html-strict ya sabe destacar. NO es una limitacion del template: la lamina no tiene un slot de callout propio porque su Content es una sola linea de lead mas el diagrama, y meterla en blockquote la bajaria a nota al pie (que es como se lee la nota de 3.1), justo lo contrario de lo pedido. Si se quiere mas peso visual del que da la negrita, la salida es cambiarle el template a la lamina, no el texto; queda anotado por si el presentador lo pide.
  tags: [emphasis, slide-content, template]
- talk: claude-cowork
  date: 2026-07-31
  location: Slide "3. Trabajar en .md, exportar al final" (Seccion 2), retitulada por el presentador a "Interar en .md"
  feedback: "El foco no es sobre trabajar sino como usar el .md para iterar. Revisar el contenido para que este alineado a esto."
  resolution: Lamina reenfocada de "donde se trabaja" a "donde se itera". Titulo corregido a "3. Iterar en .md, exportar al final" (el presentador lo habia dejado como "Interar", typo). El Content se reescribio entero alrededor del beat nuevo, que ahora abre con un lead destacado - con la IA nada sale bien a la primera y el trabajo son muchas vueltas sobre el mismo archivo - y sigue con: que es una vuelta (pedidos chicos y concretos sobre el archivo que ya existe, con tres ejemplos), por que la vuelta sale barata en .md (la IA reescribe el archivo entero sin romper nada porque ve la estructura directa; en .docx/.xlsx cada vuelta atraviesa capas de formato y se degrada), la regla de bolsillo reformulada de "se edita" a "se itera", y la entrega como paso unico al final. Salieron los dos bullets viejos que hablaban de trabajo en general ("interpreta, edita y crea mejor" y el de memoria + archivos de trabajo); lo de la memoria del agente sobrevive en las Speaker notes, que es donde no compite con el foco. El DIAGRAMA se rediseño: dejo de ser un flujo lineal de tres cajas y ahora la caja central lleva un bucle explicito con los tres pedidos de ejemplo dentro, retitulado "DONDE VIVE LA ITERACION"; el ascii-note se reescribio (intent/emphasize/labels) marcando el bucle como el corazon del diagrama y el contraste entre las MUCHAS vueltas del centro y la UNA entrada y UNA salida de los costados. Speaker notes reescritas en cinco parrafos, abriendo con el permiso explicito de que nada sale bien a la primera (el que espera el resultado perfecto en el primer prompt se frustra y abandona) y cargando el peso en el tramo del medio. Sources sin cambio: ninguna afirmacion nueva. Tiempo objetivo sin cambio (~4 min); el deck sigue en 58,0. Actualizados el Goal de la Seccion 2, el Narrative arc y las dos menciones del titulo viejo en Open questions y Cut material. NOTA PARA POLISH: el bloque ascii cambio, asi que el proximo pase lo re-renderiza (ya no reusa por digest).
  tags: [reframe, slide-content, diagram, speaker-notes]
- talk: claude-cowork
  date: 2026-07-31
  location: Slide "3. Los lee todos?" (Seccion 3), grupo "Tres reglas practicas"
  feedback: "tiene emoji. Removelos"
  resolution: Sacados los tres emoji de cabecera (carpeta, etiqueta, hoja) de los bullets "Subir lo que importa", "Nombres de archivo claros" y "PDFs escaneados". El texto quedo igual, y el patron de los tres bullets ahora coincide byte a byte con el del grupo de arriba de la misma lamina (negrita sin punto + frase), que nunca llevo emoji. Efecto colateral bienvenido: cerraba una anotacion vieja de Open questions que decia que en el render html los tres emoji se colapsaban a un unico glifo de nota, porque el icono de un bloque destacado lo fija su tipo y no se elige por item; sin emoji el problema desaparece en vez de quedar como limitacion del renderer. Verificado que no quedan otros emoji de simbolo en el resto del draft (los tres hits restantes son el signo de advertencia dentro de citas del corpus y de Open questions, no contenido proyectado).
  tags: [typography, slide-content, render]
- talk: claude-cowork
  date: 2026-07-31
  location: Slide "1. Que es una Skill" (Seccion 4)
  feedback: "Rehacer el contenido de que es un skill. El contenido debe definir en cards el que es un skill. Lo que existe ahora es confuso."
  resolution: Content rehecho de cero en formato de tarjetas. El diagnostico de la confusion: el primer bullet metia tres cosas distintas en una sola linea (que es una Skill, cuando se activa, y la regla de un trabajo por Skill), y el "cuando se activa" ademas ya no pertenece a esta lamina desde que se agrego la 4.2 "Como se usa una Skill". La lamina abre ahora con la frase ancla ("Todo lo que le explicas a Claude mas de una vez es una Skill que deberias escribir una vez") como lead, y baja a CUATRO tarjetas paralelas, cada una una idea sola: (1) Es un instructivo escrito - una tarea explicada en pasos, guardada en un archivo, en espanol y sin codigo; (2) Se ensena una vez - despues la tarea sale siempre igual, mismos pasos y mismo formato de salida; (3) Un trabajo por Skill - si al describirla aparece un "y ademas", son dos; (4) Queda disponible - vive en la lista de Habilidades y esta a mano en cualquier chat, no dentro de uno. Cierra con el ejemplo presentado como el hilo de toda la seccion (informe-mensual sobre notas/). El formato de las tarjetas replica el de los tres bullets de 3.3 (negrita sin punto + frase), que es lo que el render html-strict levanta como cards. Speaker notes reescritas para recorrer las cuatro tarjetas de a una, con la bajada de barrera explicita en la primera ("Skill" suena a programacion y no lo es) y una linea final que dice que esta lamina NO contesta como se dispara una Skill, a proposito, porque eso es la 4.2. Sources sin cambio: las dos entradas del corpus ya sostenian folder+SKILL.md, "one job per skill" y la frase ancla. Tiempo objetivo sin cambio (~4 min); el deck sigue en 58,0.
  tags: [rewrite, slide-content, cards, clarity]
- talk: claude-cowork
  date: 2026-07-31
  location: Slide "3. Crear una Skill desde el panel" (Seccion 4), diagrama del menu Agregar
  feedback: "Falta en el grafico es grabar"
  resolution: El diagrama mostraba solo tres entradas del menu Agregar y le faltaba la cuarta, "Graba tu pantalla". Entro como caja propia y, ya que estaba, se aprovecho para hacer explicita la distincion que la lamina venia enseniando solo de palabra: cada entrada lleva ahora una marca al costado, CREAR o IMPORTAR. Quedan tres caminos de creacion (Crear con Claude, Escribir las instrucciones, Grabar tu pantalla) y uno de importacion (Subir un ZIP), los cuatro desembocando en la misma compuerta de guardar/habilitar. El bullet del Content paso de "dos caminos para crear y uno para importar" a "tres caminos para crear y uno para importar". El ascii-note se reescribio entero (intent/emphasize/labels) sumando el corte crear-vs-importar como segundo foco despues de la compuerta. Speaker notes reescritas en cuatro parrafos, con la entrada de grabacion nombrada solo al pasar porque tiene lamina propia dos slides mas adelante (4.5). SOURCES: la cuarta entrada NO estaba sostenida por la verificacion de primera mano del 2026-07-21 (esa captura mostraba tres opciones), asi que se apoya en support.claude.com/12512198 re-verificada el 2026-07-31, que es la misma fuente de 4.5 y documenta la ruta Configuracion > Habilidades > Agregar > "Graba tu pantalla". Se agrego ademas una tercera entrada de Sources advirtiendo que images/skills-panel.png es del 21 de julio y puede no mostrar todavia esa entrada, con la instruccion de re-mirar el panel y resacar antes de la clase; el mismo cuidado quedo dicho en las notes por si el panel proyectado y el diagrama no coinciden. NOTA PARA POLISH: el bloque ascii de esta lamina es documentation-only (la lamina lleva captura), asi que el cambio no dispara render.
  tags: [diagram, slide-content, sources, verification-pending]
- talk: claude-cowork
  date: 2026-07-31
  location: Slide "1. Subagentes: varios trabajando a la vez" (Seccion 5)
  feedback: "Agregar un slide con cards de como se crea un subagente en cowork" (mas un briefing largo del presentador: no hay boton de crear subagente, son archivos Markdown con frontmatter YAML, y en Cowork el camino para que persistan es empaquetarlos en un plugin)
  resolution: Lamina nueva 5.2 "Armar un subagente propio". El pedido chocaba de entrada con una decision verificada del deck ("en Cowork los subagentes no se crean ni se configuran a mano, los coordina Claude por debajo, sin panel"), asi que se pregunto antes de escribir; el presentador respondio con el briefing completo, que RESUELVE la tension en vez de contradecir la decision: no hay panel (sigue siendo cierto) Y ademas un subagente es un archivo, asi que se puede armar uno propio. Las dos afirmaciones conviven y la lamina lo dice explicitamente. TODO VERIFICADO CONTRA FUENTE OFICIAL antes de escribir, no se tomo el briefing como fuente: code.claude.com/docs/en/sub-agents (2026-07-31) sostiene "Subagents are Markdown files with YAML frontmatter", que name y description son los DOS UNICOS campos obligatorios (el briefing no lo distinguia), que la description define "when Claude should delegate to this subagent", y "Each subagent runs in its own context window with a custom system prompt, specific tool access, and independent permissions"; code.claude.com/docs/en/plugins sostiene el manifiesto .claude-plugin/plugin.json y la carpeta agents/ EN LA RAIZ del plugin (la doc advierte explicitamente que agents/ no va adentro de .claude-plugin/); claude.com/docs/cowork/guide/plugins es la que ata todo a Cowork - "A plugin is a package that extends what Claude can do in Cowork. Installing one can add skills, MCP connectors, subagents, slash commands, or hooks in a single step". Estructura: lead ("En Cowork no hay un boton de crear subagente"), cuatro tarjetas (es un archivo .md; la description es el disparador; corre aparte con contexto propio; para que persista, un plugin), un bloque de ejemplo markdown con hint ascii-render documentation-only para que Polish no lo tome por diagrama, y una cita al pie que separa los dos casos que se confunden (los subagentes que Claude lanza solo para paralelizar NO requieren configuracion; esto es querer uno propio). El ejemplo se cambio del code-improver de la doc a "revisor-de-informes", que es el hilo generico del deck y no un caso de programacion. Las rutas .claude/agents/ y ~/.claude/agents/ NO entraron a la lamina porque son de Claude Code y no de Cowork: viven solo en las Speaker notes, por si preguntan. Notes de 5.1 ajustadas (ya no cierra la seccion, y la frase "si alguien pregunta por configurarlos, la respuesta honesta es que no se configuran a mano" se reemplazo por un reenvio a la lamina nueva); la transicion de cierre de la seccion se mudo a las notes de 5.2. Goal de la Seccion 5 y Narrative arc reescritos. PENDIENTE PARA EL PRESENTADOR: es la lamina mas tecnica del deck para una audiencia de management, marcada como opcional en el recorrido en Goal y notes; y suma 3 min, con lo que el deck pasa de 58,0 a 61,0 sobre un bloque de 60.
  tags: [add-slide, slide-content, cards, verified-web, time-budget, scope]

- date: 2026-08-01
  talk: claude-cowork
  location: slide 4.3
  feedback: "4.3 se tiene que remplazar por -> debe introducir que existe 3 formas de crear un skill. idealmente solo con cards con una summary de cada una"
  tags: [structure, slide-replace, visual-form]
  resolution: Lamina nueva "Tres formas de crear una Skill": lead de una linea + 3 tarjetas (desde el panel / desde el prompt / grabando la pantalla) + cierre en negrita sobre la compuerta de guardar-habilitar. Sin ASCII, sin imagen, sin tabla, por pedido explicito de "solo cards". La lamina anterior ("Antes de escribir una: el directorio") se archivo integra y verbatim en Cut material. En el FILL se clasifico card-row en vez del icon-list que dictaba el discriminador, justamente para honrar el pedido de tarjetas.

- date: 2026-08-01
  talk: claude-cowork
  location: slide 4.5
  feedback: "Metodo 2: Crear una Skill desde el prompt tiene que ser re-scrita explicando como desde el prompt se puede crear una."
  tags: [content-rewrite, accuracy, sources]
  resolution: Reescrita entera. La lamina mostraba el menu "+" del chat y la trampa del Save, o sea no ensenaba lo que decia su titulo. Ahora son 5 tarjetas numeradas con el flujo conversacional documentado - describir lo que se quiere, Claude pregunta por el proceso, subir materiales, Claude escribe el SKILL.md y empaqueta, probar y ver "Usando [nombre]" - mas el cierre en la compuerta. Fuente nueva verificada: claude.com/resources/tutorials/how-to-create-a-skill-with-claude-through-conversation. Se deja asentado que support 12512198 no documenta este camino. El material viejo, incluida la captura skills-menu-chat.png, se archivo en Cut material.

- date: 2026-08-01
  talk: claude-cowork
  location: slide 4.4
  feedback: "Rename Metodo 1: Crear una Skill desde el panel -> Metodo 1: Crear desde el panel"
  tags: [titles]
  resolution: Aplicado.

- date: 2026-08-01
  talk: claude-cowork
  location: slide 4.5
  feedback: "Metodo 2: Crear una Skill desde el prompt -> Rename Metodo 2: Crear desde el prompt"
  tags: [titles]
  resolution: Aplicado.

- date: 2026-08-01
  talk: claude-cowork
  location: slide 4.6
  feedback: "Metodo 3: Grabar una Skill -> Metodo 3: Crear grabando una skill una Skill."
  tags: [titles]
  resolution: Aplicado como "Metodo 3: Crear grabando una Skill", normalizando la repeticion de tipeo del pedido original. PENDIENTE DE CONFIRMAR con el presentador.
- talk: orquestacion-de-agentes
  date: 2026-08-24
  location: Slide "3. Qué es un token"
  feedback: "Borrar slide 5"
  resolution: Lámina "1.3 Qué es un token" eliminada completa (Content, Sources, Speaker notes) y archivada verbatim en Cut material. Barrido: goal de la sección 1 reescrito, láminas 1.4-1.7 renumeradas a 1.3-1.6, y las cuatro referencias cruzadas actualizadas (2.8, 3.6, C.2 y Open questions). Mitigación del blocker del Composer: la definición de token baja a una línea de lámina en 2.8, la primera que gasta el número, sin reintroducir lámina de definición; la nota de 3.6 que desambiguaba los dos sentidos de "token" se reescribió para valerse sola.
  tags: [cut, restructure, slide-content, terminology]
- talk: orquestacion-de-agentes
  date: 2026-08-24
  location: Agenda
  feedback: "pasar los quotes a español"
  resolution: 17 citas traducidas al español rioplatense en 16 láminas (1.1, 1.2, 1.3, 1.5, 2.6, 2.8, 3.5, 4.5 con dos citas, 5.3, 6.1, 6.3, 7.2, 7.3, 7.4, 7.5 y C.4); cada original en inglés bajó a Speaker notes rotulado **Original:** con su fuente y fecha, y cada lámina conservó su atribución corta visible. Los nombres de producto quedaron en inglés por la regla de casa. Los dos veredictos de figura ("Almost Surely Unreliable" y "Still Unreliable") siguen en inglés en lámina porque están renderizados dentro de los SVG de 2.2 y 2.5 y son el gancho del par enfrentado; donde la prosa los repite (2.4 y 2.5) se les agregó glosa en español.
  tags: [rewrite, terminology, audience, slide-content]
- talk: orquestacion-de-agentes
  date: 2026-08-24
  location: Slide "7. La concesión de Anthropic"
  feedback: "El ASCII de esta lámina en draft.md sigue siendo el diagrama de secuencia viejo mientras el render es un grafo de comunicación. Reconciliar antes de que Polish regenere la figura descartada."
  resolution: Bloque ASCII de 2.7 reemplazado por el grafo de comunicación que se renderizó: cuatro nodos (Lead agent (orquestador), Subagente de citas, Subagente 1, Subagente 2), tres aristas (dos bidireccionales "asigna y recibe" y una "pide las citas") y ninguna arista entre los dos subagentes, con el epígrafe al pie. El ascii-note se reescribió con la instrucción de NO volver a dibujarlo como diagrama de secuencia y por qué. Content, Sources y Speaker notes de 2.7 quedaron alineados con final.md; el orden de mensajes, el save plan, el loop de reentrada y las citas como pasada terminal viven ahora como narración hablada marcada como lo que describe el paper.
  tags: [visual, accuracy, rewrite]
- talk: orquestacion-de-agentes
  date: 2026-08-24
  location: Section "5. La capa de abajo"
  feedback: "Borrar "Qué es MCP", ya lo explicamos"
  resolution: Lámina "5.2 Qué es MCP" eliminada completa y archivada verbatim en Cut material. Antes de cortar se verificó que "Skills, Plugins y MCP" no llevaba la definición: se amplió ahí el bullet de MCP para desplegar la sigla (Model Context Protocol), definir el estándar y nombrar los permisos por agente, y la analogía del enchufe y el hueco del modelo de permisos bajaron a sus notas. Sección renumerada a 4 láminas y referencias barridas.
  tags: [cut, merge-incorporation, terminology]
- talk: orquestacion-de-agentes
  date: 2026-08-24
  location: Section "3. El ticket"
  feedback: "Borrar el slide "Radio de daño, en concreto""
  resolution: Lámina "3.7 Radio de daño, en concreto" eliminada completa y archivada verbatim en Cut material. Para que "Qué es blast radius" siguiera aterrizando, su tercer bullet ahora nombra los tres destinos permitidos y el deny por defecto, con etiqueta · mock-up; la advertencia sobre proveedores de sandbox y el gancho hacia la Brecha 3 pasaron a sus notas. Sección renumerada a 8 láminas; las dos referencias cruzadas a la tabla de egress (5.4 y 6.5) reapuntadas a 3.6.
  tags: [cut, merge-incorporation, slide-content]
- talk: orquestacion-de-agentes
  date: 2026-08-24
  location: Slide "3. Compartir el contexto no alcanza"
  feedback: ""Compartir el contexto no alcanza" es un slide critico, no mencionar Cognition pero dejarlo"
  resolution: Lámina conservada por pedido explícito y reescrita para sostenerse sin narrador: el Content pasa de "Cognition anticipa la corrección obvia" a enunciar la regla directa (dar todo el contexto del lead no alcanza; cada subagente sigue sin ver al hermano y el choque aparece al combinar). Las notas dejan de citar los dos principios como material de Cognition y los dan como regla, con el ejemplo de Flappy Bird como ilustración de sala. La atribución `Cognition, jun-2025` y la cita de corpus quedan en la lámina. El ASCII de las pilas de contexto no cambió de contenido.
  tags: [rewrite, slide-content, positioning]
- talk: orquestacion-de-agentes
  date: 2026-08-24
  location: Section "2. Repartir el trabajo"
  feedback: "dejar solo "Anthropic: +90,2% con la misma forma" y no Cognition. Ni lo mencionemos"
  resolution: Cognition sale de la narración: cortadas las láminas 2.2 (Cognition: "Almost Surely Unreliable") y 2.4 (La misma figura, dos veredictos), archivadas verbatim. La lámina de Anthropic se retitula "La forma que funciona" y queda parada sola como la arquitectura de referencia, sin el par enfrentado. Las atribuciones de fuente a Cognition se conservan en las láminas que usan su material (2.3) y en Sources, por la regla de casa de fuente visible.
  tags: [cut, positioning, rewrite, sources]
- talk: orquestacion-de-agentes
  date: 2026-08-24
  location: Agenda
  feedback: "Toda la seccion 2 y 3 hace una sola mucho mas sintetica. El contenido en general esta muy bien pero me enfocaria mas en dar la receta de lo que sirve que explicar el por que"
  resolution: Secciones 2 (¿Conviene paralelizar?) y 3 (Formas de coordinar) fusionadas en una sola sección "2. Repartir el trabajo" de 11 láminas, contra 16 previas, re-derivada con encuadre de receta. Cortadas y archivadas verbatim seis láminas cuyo objeto era montar o resolver el desacuerdo (2.2, 2.4, 2.6, 2.7, 2.9, 2.10) más 3.4, fusionada en la tabla. Nuevas: "Cuándo repartir, y cuándo no", que convierte la regla del dominio en receta, y "La receta, en cinco líneas" como cierre. Secciones 4-7 renumeradas a 3-6; Agenda, arco narrativo, goals de sección y 48 referencias cruzadas barridos. Deck de 59 a 52 láminas.
  tags: [restructure, split-talk, compact, cut, bad-order]
- talk: orquestacion-de-agentes
  date: 2026-08-24
  location: Agenda
  feedback: "Borrar la seccion 7"
  resolution: Sección "Promesa y evidencia" (la 7 del deck que vio el presenter, la 6 tras la fusión de esta misma ronda) eliminada completa: 9 láminas más su Goal, archivadas verbatim en Cut material. Deck de 52 a 43 láminas y de 6 secciones a 5. Barrido: tesis, arco narrativo, Agenda, goals de las secciones 4 y 5, y las trece referencias que apuntaban adentro. Las salvedades que la sección sostenía y que siguen siendo ciertas se enunciaron en línea en las notas de la lámina que hace cada afirmación (3.6, 3.8, 4.2, 4.9, 4.10, 5.4) en vez de diferirse a una sección que ya no existe; el límite del self-hosting y el alcance del runtime pasaron además al cuerpo de sus láminas. Conclusions 1 suma una quinta idea para que la mitad de Paperclip aterrice en el cierre. Se pierden sin reemplazo el método de lectura crítica de una página de producto y todo el material de madurez del proyecto.
  tags: [cut, restructure, positioning, time-budget]
- talk: orquestacion-de-agentes
  date: 2026-08-24
  location: Slide "5. Missions y linaje de objetivos"
  feedback: ""El trabajo huérfano, el que no sirve a ningún objetivo, queda marcado." Parece mas algo para poner como subtitle."
  resolution: La línea "El trabajo huérfano, el que no sirve a ningún objetivo, queda marcado." pasa a ser la primera línea de prosa del Content, antes del bloque ASCII, que es el slot que el render toma como subtítulo (lead) de la lámina. La línea que ocupaba ese slot, "Cada tarea remite a la misión de la compañía por una cadena de cuatro niveles.", se elimina por decisión del presenter: es redundante con el diagrama, que ya muestra los cuatro niveles con sus rótulos. No se conserva en notas ni como tarjeta; queda registrada verbatim en esta resolución. El resto de la lámina no se toca (ASCII y su ascii-note, la atribución `Paperclip, ago-2026 · mock-up`, Sources y Speaker notes).
  tags: [slide-content, layout, redundancy, cut]
- talk: orquestacion-de-agentes
  date: 2026-08-25
  location: Slide "5. Ciclo de vida de un ticket"
  feedback: "En el digrama falta cancelled ?. Revisa los estados, creo que no esta completo."
  resolution: Diagrama rehecho entero, no parcheado: el layout viejo no aguantaba dos cajas mas sin cruces. Las tres salidas de IN PROGRESS ahora bajan por columnas separadas (entrega a la izquierda, cancelar al medio, tope de gasto a la derecha) y giran a la derecha en orden inverso, asi que ninguna linea cruza a otra. Se agregaron PARKED (llega al tope de gasto) y CANCELLED (un humano cancela), dibujados con corchetes en vez de caja para que se lean como lo que son: rotulos de la clase, no estados que el producto nombre. Paperclip nombra cuatro y solo cuatro; `cancelled` no aparece en ninguna fuente. Las dos salidas si estan documentadas ("Pause, cancel, and rewind controls at every level" y el hard stop que "marks its work with a clear state") pero ninguna fuente dice en que estado dejan el ticket, y eso lo dice el cuerpo de la lamina, la atribucion visible (`Paperclip, ago-2026 · PARKED y CANCELLED, rotulos de la clase`), el ascii-note como directiva de dibujo y las notas del orador. De PARKED no sale flecha de vuelta porque el corpus no documenta el retorno; que el top-up sea una aprobacion queda en notas. La flecha a CANCELLED sale de IN PROGRESS por legibilidad, con la anotacion "desde cualquier estado" al lado. Sources suma `corpus/paperclip-budgets.web.md` y amplia la cita de governance. Se conserva la nota sobre las dos listas incompatibles de estados. Registrado en Open questions.
  tags: [slide-content, diagram, accuracy, add-source, missing-evidence]
- talk: orquestacion-de-agentes
  date: 2026-08-25
  location: Slide "3. Campos principales de un ticket"
  feedback: "No hables de QA verifica los tests etc, el contexto de esto es funcional."
  resolution: Fuera la enumeracion de verificacion de software. El bullet de Definition of done de 3.3 pasa a "los criterios de aceptacion se escriben antes de empezar, y los verifica alguien distinto del que hizo el trabajo", que es el punto de gestion, y conserva el remate sobre el veredicto. En el ASCII de 3.5 se elimino el sublabel "(QA verifica con tests, capturas o un repro)" de la arista approve, que ya se explica sola. En notas de 3.5 la linea equivalente pasa a "alguien verifica el trabajo contra los criterios escritos; la fuente habla de evidencia adjunta". Notas de 3.3 suman una linea con el mismo criterio mas la cita traducida del veredicto. Barrido del deck: se dejan sin tocar los usos donde QA no es jerga sino dato de la fuente, es decir el ticket de demostracion `PAP-1043 QA pass on new routes` en 3.3 y 3.4, `Vera · QA · claude` en 4.4/4.7/4.9, y las citas verbatim en Sources, que nadie lee en voz alta. Senalado para el presenter y NO tocado: la linea de tiempo del cuerpo de 4.7 ("los tests pasan", "abre el PR #212", "QA verifica, con screenshots adjuntos") es la maqueta del sitio y es el ejemplo concreto que sostiene el argumento de gobernanza de esa lamina, asi que se consulta antes de sacarle el registro de software.
  tags: [slide-content, terminology, audience, rewrite]
- talk: orquestacion-de-agentes
  date: 2026-08-25
  location: Slide "7. Una noche sin nadie mirando"
  feedback: "Neutralizar el vocabulario de la linea de tiempo. Conservar la secuencia y los horarios; sacar la jerga de software. El argumento no se toca."
  resolution: Decision del presenter, consultado tras el barrido de la ronda anterior: neutralizar el vocabulario en vez de dejar la linea de tiempo como estaba. Se conservan los cinco horarios y la secuencia, que es lo que hace concreto el argumento, y se va la jerga: "implementa el fix, los tests pasan" pasa a "resuelve el ticket"; "abre el PR #212 y lo entrega a QA" pasa a "lo entrega a revision"; "QA verifica, con screenshots adjuntos" pasa a "otro agente lo aprueba con la evidencia adjunta". Ese ultimo cambio afila el argumento en vez de diluirlo: "QA verifica" es anonimo y un lector de negocios lo lee como tarea de developers, mientras que "otro agente lo aprueba" hace visible en el cuerpo lo que antes vivia solo en notas, que es el punto entero de la lamina. La lectura esta respaldada por el propio registro del Librarian: "the overnight-activity widget shows an agent QA-ing another agent work". `Vera · QA · claude` se conserva y sube de jerarquia en las notas, que ahora abren diciendo que entre las 02:10 y las 02:31 no hubo una sola persona despierta. No se invento evidencia: el cuerpo dice "con la evidencia adjunta" y el detalle (son capturas de pantalla) baja a notas con la aclaracion de por que no va a lamina. Sources suma los cinco eventos verbatim en ingles con sus horarios, asi que el original queda recuperable aunque el cuerpo este traducido y neutralizado.
  tags: [slide-content, terminology, audience, rewrite, emphasis]
- talk: orquestacion-de-agentes
  date: 2026-08-25
  location: Section "4. Controles de Paperclip"
  feedback: ""Qué es un runtime" borrarlo, no es para esta audiencia"
  resolution: Lamina "4.2 Que es un runtime" eliminada completa y archivada verbatim en Cut material. La seccion 4 baja de 10 a 9 laminas y de 4.3 en adelante todo se corre una posicion; el deck baja de 47 a 46. Consultado sobre la consecuencia, el presenter eligio borrar solo la lamina y dictar la definicion de palabra, sabiendo que el termino `runtime` queda usado sin definir en unas ocho partes del deck. Eso NO se arreglo, es deliberado. Lo que si se hizo: (a) los dos punteros a la lamina borrada quedaron reescritos, el de 4.9 ("Es el termino definido en la lamina 4.2") y el de 4.1 ("se definen en la lamina siguiente y en la 6.5"), este ultimo ademas stale desde el corte de la seccion 7 porque la 6.5 no existe; (b) las notas de 4.1, que es la primera lamina que usa el termino, avisan que la definicion ya no esta en el deck y traen la frase corta para decir en sala; lo mismo en 4.3 (rotulos del ASCII del organigrama) y en 4.9 (la salvedad de gobierno, que es la mas cara); (c) bullet nuevo en Open questions que nombra el termino, enumera donde se usa, marca cual es la lamina mas cara y deja escrito que fue decision consciente del presenter, para que una sesion futura no lo "arregle" creyendo que es un descuido. Barrido de referencias completo; ningun puntero quedo apuntando al vacio.
  tags: [cut-slide, audience, restructure, numbering]
- talk: orquestacion-de-agentes
  date: 2026-08-25
  location: Section "3. El ticket"
  feedback: "Mover "Ciclo de vida de un ticket" despues de "Qué es un ticket""
  resolution: Lamina "Ciclo de vida de un ticket" movida de 3.5 a 3.3, inmediatamente despues de "Que es un ticket". Campos principales pasa a 3.4 y Subtickets a 3.5; de 3.6 en adelante nada se mueve, asi que `s3-8-1-ticket-tres-trabajos` conserva su nombre. El diagrama del ciclo de vida pasa de `s3-5-1` a `s3-3-1`: se renombro el triplete `.svg`/`.png`/`.ascii` con `mv` y se verifico que el sello `talksmith-ascii-sha256` sigue correspondiendo al payload, que no cambio ni un caracter. Sin re-render. Costura del hilo narrativo, que el orden viejo justificaba como "hacia adentro, hacia abajo, en el tiempo, hacia arriba": (a) el Goal de la seccion 3 reordena su enumeracion al orden nuevo (el ciclo de vida, los campos, el arbol de subtickets, la cadena de objetivos); (b) la transicion de apertura de Campos, que asumia venir pegada a 3.2, ahora reconoce que el ciclo de vida entro en el medio; (c) la nota de Campos que decia "los cuatro que dibuja la lamina 3.5" pasa a "los cuatro que dibujo la lamina 3.3", con el tiempo verbal corregido porque ahora es una referencia hacia atras. Beneficio lateral del orden nuevo: la nota de 3.3 que dice "la lamina 3.2 ya fijo la lista de estados" ahora apunta a la lamina anterior en vez de a una de tres atras. Barrido de referencias cruzadas completo, sin tocar las que viven dentro de Resolutions cerradas ni de Cut material.
  tags: [restructure, bad-order, move, visual, narrative]
- talk: orquestacion-de-agentes
  date: 2026-08-25
  location: Agenda
  feedback: "Revisar agregar links a paginas que referencianmos/sources. Me refiero a que hay varias notas que hacen referencias a sources pero no hay links."
  resolution: Barrido de links sobre `### Speaker notes`, con las URLs declaradas en el bloque `## Provenance` de cada registro del corpus. Regla aplicada, para que las notas no se llenen de links: **un link por bloque de notas, en la primera mencion que resuelva a una URL**, y las lineas `**Original:**` tienen prioridad porque son las que el presenter puede querer chequear en sala. Las 14 lineas `**Original:**` llevan ahora su atribucion linkeada. Resultado medido: de 46 bloques de Speaker notes, 40 nombran una fuente y **39 quedaron con al menos un link** (50 links en total; algunos bloques llevan dos porque citan dos paginas distintas, por ejemplo la de gobernanza y la de presupuestos en 3.3, o Tasks y Org Chart en la lamina de subtickets). Queda **uno sin link a proposito**: las notas de Conclusions 1, donde "Paperclip" aparece como nombre de producto y no como referencia a una pagina. `### Sources` NO se toco: su formato `corpus/<archivo>.web.md` es procedencia de autoria y no cambia. Tampoco se agregaron links al cuerpo de ninguna lamina. Ninguna URL inventada: todas salen de la tabla de los 17 registros. `github-paperclip-repo` se linkea en las tres notas que lo citan pero siempre junto a la salvedad que ya estaba, que su contenido es una lectura asistida del README y no una captura verbatim (GitHub devolvio 403).
  tags: [speaker-notes, sources, rewrite]
- talk: orquestacion-de-agentes
  date: 2026-08-25
  location: Section "3. La Task"
  feedback: ""Missions y linaje de objetivos". Mover "Missions y linaje de objetivos" antes de la defincion de cada uno de estos elementos."
  resolution: Movida "Missions y linaje de objetivos" de la sección 4 a la sección 3 como lámina 3.6, justo antes de "Qué es una mission y qué es un goal" (3.7). Sección 3 pasa a 13 láminas y sección 4 a 8; renumeradas ambas y actualizadas 11 referencias cruzadas. Reescritos el Goal de la sección 3 (ahora nombra la figura de dibujar-y-después-definir, que aparece dos veces) y el arco narrativo; el Goal de la sección 4 ya no anuncia Missions. La 3.7 pierde el cierre que apuntaba hacia adelante y ahora abre nombrando lo ya visto en la 3.6. Diagrama s4-5-1-linaje-objetivos pasa a s3-6-1 y s4-9-1-tarjeta-aprobacion a s4-8-1.
  tags: [restructure, bad-order, move, narrative, numbering]
- talk: orquestacion-de-agentes
  date: 2026-08-25
  location: Agenda
  feedback: "No hablamos de ticket, unifiquemos como Task en todos lados y aclaramemso qen alguna lado que se usa el termino ticket."
  resolution: Unificado el término como **Task** (femenino: la Task, las Tasks) en títulos, cuerpo, speaker notes y rótulos de los ASCII: 51 reemplazos con concordancia de género, artículo y participio. La sección 3 pasa a llamarse "La Task". La 3.2 suma una línea de cuerpo que nombra los tres nombres del mismo objeto (clase: Task; sitio de Paperclip: ticket; newsletter de abril: Issue). La cita del sitio se adapta a "Tasks con dueño, no mensajes con onda" y su nota dice explícitamente que el título está adaptado, con el original en inglés intacto. No se tocaron ### Sources, las citas **Original:**, # Cut material ni las Resolutions cerradas.
  tags: [terminology, rewrite, slide-content, consistency, visual]
- talk: orquestacion-de-agentes
  date: 2026-08-26
  location: Agenda
  feedback: "Mover todo esto despues del cut line: "Qué es un agente", "Qué ve cada agente, y qué se valida", "La receta, en cinco líneas", "«Tickets con dueño, no mensajes con onda.» · «"Terminado" es un veredicto, no algo que el agente se autoproclama. Cada tarea tiene un solo dueño, un estado que significa algo, y un hilo que se lee como el registro que es.»", "Qué es blast radius", "Los tres requisitos", "Qué es un runtime". Mo"
  resolution: Siete láminas cortadas completas y archivadas verbatim en Cut material: 1.2 "Qué es un agente", 2.10 "Qué ve cada agente, y qué se valida", 2.11 "La receta, en cinco líneas", 3.10 "Tasks con dueño, no mensajes con onda", 3.11 "Qué es blast radius" y 3.12 "Los tres requisitos" en este bullet, más 5.1 "Qué es un adapter" en el siguiente. La octava del pedido, "Qué es un runtime", ya estaba cortada el 2026-08-25 y sigue en Cut material; no había nada que mover. Deck de 46 a 39 láminas y secciones de 6/11/13/8/4/4 a 5/9/10/8/3/4. Renumeradas 1.3-1.6 a 1.2-1.5, 3.13 a 3.10 y 5.2-5.4 a 5.1-5.3. Ningún bloque ASCII se movió: las cortadas no llevaban diagrama y todas caían después del último bloque de su sección, así que los ocho slide_id conservan su nombre y no hay re-render extra en el próximo Polish. Barrido de referencias: tres punteros a láminas cortadas reescritos para valerse solos (la promesa que 4.5 se cobraba, los tres destinos de red en las notas de 5.2 y la política de red en las de 5.3), uno renumerado (1.4 a 1.3) y uno stale de antes corregido (la tarjeta de aprobación decía "lámina 4.9", que no existe desde el corte del runtime; ahora dice 4.8). Costuras de contenido, porque tres de las cortadas eran definiciones y dos eran remates: las notas de 1.1 llevan la definición de agente en una línea con sus dos fronteras; las de 2.8 traen el remate de Kore.ai que cerraba la receta; las de 2.9 absorben las dos decisiones de gobierno del caso del préstamo y la bisagra del registro hacia la sección 3; las de 5.2 traen la definición de radio de daño, la analogía de la puerta cortafuego y los tres destinos permitidos; Conclusions 3 glosa el radio de daño en el cuerpo. Reescritos los Goals de las secciones 1, 2 y 5. Tres entradas nuevas en Open questions (agente, blast radius y adapter usados sin definir, con dónde vive cada término y qué se perdió sin reemplazo) y cinco actualizadas (recuento de láminas, cita de Brinsa, cantidad de adapters, runtime y las salvedades en notas). Se pierde sin reemplazo en lámina: la advertencia de que api.anthropic.com figura entre los destinos permitidos de la maqueta de red, y el criterio de los tres requisitos con el que la sección 3 cerraba su método.
  tags: [agenda, slide-content, cut, length, redundant]
- talk: orquestacion-de-agentes
  date: 2026-08-26
  location: Agenda
  feedback: "Agregar a esa lista "Qué es un adapter"."
  resolution: Sumada al mismo corte: lámina 5.1 "Qué es un adapter" eliminada y archivada verbatim en Cut material. La sección 5 baja a 3 láminas y su Goal ya no promete definir adapter ni runtime. La definición corta bajó a las notas de 4.3 (donde aparece el adapter `process` corriendo comandos de shell) y a las notas de 5.1 "Skills, Plugins y MCP", que además avisan de no dar un número si la sala pregunta cuántos adapters hay, porque el corpus trae tres listas distintas. Actualizada la entrada de Open questions sobre la cantidad de adapters, que apuntaba a la lámina cortada.
  tags: [agenda, slide-content, cut, section-goal]
- talk: orquestacion-de-agentes
  date: 2026-08-27
  location: Slide "3. Cómo se publica un blog en Atlas"
  feedback: "El diagrama no parece correcto del recorrido. Escribe draft esta d2 veces. Fijate si falta info ..."
  resolution: Diagrama rehecho entero contra las fuentes, que hasta hoy no estaban en el corpus: la sección 6 citaba cinco registros (`cmo-blog-request-procedure`, `blog-content-manager-procedure`, `atlas-org-setup`, `atlas-instancia-viva`, `mision-vigia-regulatorio`) y ninguno existía; el presenter los dejó en `research/articles/` y pasaron por el Librarian antes de tocar el dibujo. Tres errores de fondo corregidos, los tres del lado del Blog Content Manager. (1) La FASE 3 no produce un documento nuevo: es pulido final sobre el MISMO `full-draft` de la fase 2, y por eso el draft se aprueba dos veces. El dibujo anterior la llamaba "revisión final", que tapaba exactamente eso y es lo que el presenter marcó. (2) El bucle de revisiones estaba mal descrito: no se vuelve al paso anterior, se reescribe el mismo documento como nueva revisión y se reabre EL MISMO gate con la versión bumpeada, sin abrir ticket nuevo. (3) Faltaban dos hechos del procedimiento que sí son de gestión: una fase por heartbeat (una corrida hace una fase o una revisión y para, nunca encadena dos gates) y las claves de documento `concept-brief` y `full-draft`, que son lo que vuelve legible que la fase 3 toque el mismo artefacto. Barrido colateral en la 6.2, que decía que el content-reviewer aprueba "cada brief, cada draft y cada publicación": no hay aprobación de publicación aparte, la tercera aprobación del contenido es la que autoriza publicar. El cuerpo de la 6.3 suma la línea que enuncia la corrección, y el lead pasa a contar el recorrido por actores en vez de por pasos.
  tags: [slide-content, visual, rewrite, missing-evidence]
- talk: orquestacion-de-agentes
  date: 2026-08-27
  location: Slide "3. Cómo se publica un blog en Atlas"
  feedback: "Lo que me gusgtaria que usemos el teminos en el diagrama stage 1/stage 2 y que sea un diagrama de frijo de arriba bajo donde lanes son los distintos actores."
  resolution: Diagrama redibujado como flujo de arriba hacia abajo con un carril por actor, cinco en total: BOARD, CMO, CLO, BLOG CONTENT MANAGER, CONTENT-REVIEWER. Cada nodo vive en el carril de quien lo ejecuta, así que toda flecha que cruza de carril es un cambio de manos, que es lo que la lámina quiere mostrar. Adoptado el vocabulario del procedimiento: STAGE 1 / STAGE 2 / STAGE 2.2 / STAGE 2b / STAGE 3 del lado del CMO y FASE 1-3 con GATE 1-3 del lado del Blog Content Manager, sin traducir. Tres especies visuales en vez de dos, porque el CLO no encajaba en ninguna de las anteriores: cajas blancas para trabajo, hexágonos rosados para decisión humana, y caja punteada para el veredicto del CLO, que es advisory pero bloqueante y no es ni una cosa ni la otra. STAGE 2b sigue siendo la única rama condicional, con sus dos condiciones rotuladas y el camino normal bajando derecho. El handoff de STAGE 3 a FASE 1 es la única flecha roja: es el único cambio de dueño del ticket. Al pie, las tres reglas del procedimiento. El dibujo pasa de apaisado a vertical, que es lo que pide un flujo de arriba hacia abajo con cinco carriles.
  tags: [slide-content, visual, rewrite]
- talk: orquestacion-de-agentes
  date: 2026-08-27
  location: Slide "3. Cómo se publica un blog en Atlas"
  feedback: "Borra estos txtos «Instrucciones vivas de los agentes, ago-2026»"
  resolution: Eliminada la atribución `Instrucciones vivas de los agentes, ago-2026` del cuerpo de la 6.3. Las Sources de la lámina siguen citando los tres registros del corpus, así que la procedencia no se pierde: sale de lámina, no del archivo. Quedan sin tocar las otras tres atribuciones de la sección 6 (`Misión del curso` en 6.1 y 6.4, `Instancia del curso` en 6.2), porque el pedido nombró solo esta.
  tags: [slide-content, cut, rewrite]
- talk: orquestacion-de-agentes
  date: 2026-08-27
  location: Slide "2. Quién es quién en Atlas"
  feedback: "Borra «DRI · Vigilancia regulatoria. Un heartbeat semanal barre normativa argentina, mide si el cambio toca el negocio y, cuando lo toca, le delega un blog al CMO.». Este no deberia estar."
  resolution: Eliminada del cuerpo de la 6.3 la línea "El humano aprueba la dirección al principio y el resultado al final; en el medio no aprueba nada. Hay una tercera aprobación excepcional, que se abre sólo cuando Legales marca riesgo alto." El cuerpo queda en dos oraciones y el diagrama sostiene solo el argumento: las dos aprobaciones numeradas se ven rellenas y el escalamiento punteado y sin número, que es la misma distinción que hacía la frase. La formulación sobrevive en las notas del orador, donde la lámina ya la tenía como remate para dictar apurado.
  tags: [slide-content, cut, redundant]
- talk: orquestacion-de-agentes
  date: 2026-08-27
  location: Slide "3. Cómo se publica un blog en Atlas"
  feedback: "Deja en «Cómo se publica un blog en Atlas» solo la imagen, no ponas subtitulo."
  resolution: El cuerpo de la 6.3 queda vacío: fuera también la línea "El pedido de un blog recorre seis pasos y dos aprobaciones. Cambia de dueño una sola vez." La lámina pasa a ser el diagrama a sangre bajo el encabezado, sin subtítulo ni atribución en lámina. Cambia de plantilla: de `content-image` (que exige prosa que encabece) a `image-full`, que es la que el catálogo manda cuando el cuerpo es sólo la imagen. Todo lo que salió de lámina en las tres rondas de hoy sigue en las notas del orador, que llevan el recorrido completo, el argumento en una línea para dictar apurado y la salvedad sobre el corpus desactualizado.
  tags: [slide-content, cut, visual]
- talk: orquestacion-de-agentes
  date: 2026-08-27
  location: Slide "3. Cómo se publica un blog en Atlas"
  feedback: "Borra «El humano aprueba la dirección al principio y el resultado al final; en el medio no aprueba nada. Hay una tercera aprobación excepcional, que se abre sólo cuando Legales marca riesgo alto.»"
  resolution: Eliminada del cuerpo de la 6.3 la línea "El humano aprueba la dirección al principio y el resultado al final; en el medio no aprueba nada. Hay una tercera aprobación excepcional, que se abre sólo cuando Legales marca riesgo alto." El cuerpo queda en dos oraciones y el diagrama sostiene solo el argumento: las dos aprobaciones numeradas se ven rellenas y el escalamiento punteado y sin número, que es la misma distinción que hacía la frase. La formulación sobrevive en las notas del orador, donde la lámina ya la tenía como remate para dictar apurado.
  tags: [slide-content, cut, redundant]
- talk: orquestacion-de-agentes
  date: 2026-08-27
  location: Agenda
  feedback: "Resolve todo lo que falta"
  resolution: Resueltos los tres pendientes que dependían del deck y no de una decisión del presenter. (1) Los tres avisos de ancho en las láminas `editorial` (3.4 Campos principales, 6.2 Quién es quién, C.1 Las cuatro ideas): se acortaron los cuerpos para que entren en el presupuesto de ~100 caracteres en vez de bajarlas a `grid`, que era la otra salida del catálogo, porque la composición plana la fijó el presenter con directiva de autor y bajarlas a tarjetas la habría descartado. Nada se perdió: las nueve precisiones que salieron del cuerpo bajaron a las notas del orador, agrupadas en un párrafo por lámina que dice explícitamente que salieron de lámina. Las tres pasan ahora sin aviso. (2) El icono `error_outline` de la lámina 5.2, que el renderizador no resolvía y sustituía por `info` en silencio, pasa a `warning`, que sí existe. (3) La tarjeta del `index.html` de la raíz decía «por qué el ticket es lo que vuelve gobernable a un equipo», vocabulario anterior a la unificación en Task de la ronda 7; se actualizó y suma la mención a la misión, que es la sección nueva. El link ya apuntaba bien: el `talksmith-index.html` que el renderizador escribe al lado es un listado paralelo, no un reemplazo, porque el índice de la raíz es del presenter y no lleva el marcador de Talksmith. Quedan sin resolver, y no por falta de trabajo: las 3 directivas `generate-image`, la crítica ciega de los 9 diagramas y la revisión independiente de clasificación de las 43 láminas, que necesitan capacidades que esta sesión no expone; y las decisiones de contenido que son del presenter (el precio por millón de tokens de la lámina 2.5, y si la instancia de Atlas se resetea antes de dictar la misión).
  tags: [slide-content, length, rewrite, visual]
- talk: orquestacion-de-agentes
  date: 2026-08-27
  location: Slide "2. CoWork y Paperclip"
  feedback: "cambiemos «OpenClaw es un empleado, Paperclip es la compañía.» por CoWork y sin persona quien lo diga a yo"
  resolution: La lámina 4.2 pasa de cita ajena a afirmación del presenter. El cuerpo queda en «CoWork es un empleado, Paperclip es la compañía.», sin comillas, sin blockquote, sin atribución y sin la etiqueta `Paperclip, ago-2026`. El título de la lámina pasa a "CoWork y Paperclip". Cambia también la plantilla, de `quote` a `statement`, y no es cosmético: el catálogo define la diferencia por de quién son las palabras, y dice explícitamente que enunciar una afirmación propia envuelta en comillas es una atribución falsa que la audiencia lee como cita. Con la línea en primera persona, `quote` sería exactamente ese error. Entra en `statement` sin problema: nueve palabras contra el tope de ~16 que esa plantilla admite por ser a sangre y no achicar el cuerpo. Trazabilidad conservada: las Sources siguen citando los dos registros y ahora dicen en negrita que la lámina ADAPTA el testimonio de Resolver Vicky, cambiando OpenClaw por CoWork y quitando la atribución; las notas del orador abren avisando que la línea es del presenter y no una cita, con el original en inglés intacto y su fuente linkeada. Es el mismo criterio que el deck ya usó con «Tasks con dueño, no mensajes con onda», que también está adaptada y marcada como tal. Las notas suman además por qué la analogía aguanta el cambio de producto: el argumento no es sobre la herramienta sino sobre el nivel, así que sirve con cualquier runtime que la sala conozca. Se cae, por innecesaria, la advertencia sobre el muro de testimonios como evidencia débil: ya no se está citando a nadie.
  tags: [slide-content, rewrite, sources, tone]
- talk: ia-para-equipos
  date: 2026-08-27
  location: Agenda
  feedback: ""Los "qué pasa si..."" cambialo por "Qué pasa si queremos extender estos conceptos a nivel organizacion?""
  resolution: Sección 2 renombrada en la agenda y en su encabezado (con signos de apertura y tilde).
  tags: [rename, positioning]
- talk: ia-para-equipos
  date: 2026-08-27
  location: Agenda
  feedback: ""La misión: Faro es de Atlas" cambialo por "La misión: Faro Enterprise""
  resolution: Sección 7 renombrada en la agenda y en su encabezado. Ojo: el enunciado (missions/Enterprise/mission.md) sigue titulado "Faro es de Atlas"; decidir si también se renombra.
  tags: [rename, positioning]
- talk: ia-para-equipos
  date: 2026-08-27
  location: Slide "1. La escalera de las clases anteriores"
  feedback: ""responde de memoria; no ve tu mundo" cambialo por "La IA responde de su memoria de entrenamiento, no basado en los documentos reales actualizados""
  resolution: Rótulo del peldaño CHAT SOLO reescrito en el diagrama (en dos líneas por ancho).
  tags: [slide-content, rewrite, terminology]
- talk: ia-para-equipos
  date: 2026-08-27
  location: Slide "1. La escalera de las clases anteriores"
  feedback: ""lee y actúa: noticias, mail, calendario" cambialo por "lee y actúa utilizando herramientas reales: noticias, mail, calendario y aplicaciones en general""
  resolution: Rótulo de CONECTORES reescrito con las herramientas reales y "aplicaciones".
  tags: [slide-content, rewrite, terminology]
- talk: ia-para-equipos
  date: 2026-08-27
  location: Slide "1. La escalera de las clases anteriores"
  feedback: ""guias de trabajo invocables, permiten reutilizar trabajo pasado repetitivo""
  resolution: Rótulo de HABILIDADES reemplazado por esa definición.
  tags: [slide-content, rewrite, terminology]
- talk: ia-para-equipos
  date: 2026-08-27
  location: Slide "1. La escalera de las clases anteriores"
  feedback: ""trabaja solo, con cadencia fija" cambialo por "La IA deja de ser reactiva y pasa a ser proactiva (+ autonomía)""
  resolution: Rótulo de TAREAS PROGRAMADAS reescrito.
  tags: [slide-content, rewrite, terminology]
- talk: ia-para-equipos
  date: 2026-08-27
  location: Slide "1. La escalera de las clases anteriores"
  feedback: ""baja a tus carpetas y archivos reales" cambialo por "baja a tus carpetas y trabaja con archivos reales de tu computadora""
  resolution: Rótulo de COWORK reescrito.
  tags: [slide-content, rewrite, terminology]
- talk: ia-para-equipos
  date: 2026-08-27
  location: Slide "2. Cada pieza, su escenario"
  feedback: ""Se agregan de la biblioteca y se autorizan una vez" no es una explicacion de como se usa, es una explicacion burda de como se configuran y como se manejan sus permisos"
  resolution: Celda de uso de Conectores reescrita como uso real: "Se pide en el chat; la IA llama a la app conectada".
  tags: [slide-content, rewrite, accuracy]
- talk: ia-para-equipos
  date: 2026-08-27
  location: Slide "2. Cada pieza, su escenario"
  feedback: "la memoria se puede pedir en cualquier idioma, no solo el castellano. se verifica en un chat nuevo es solo una buena practica que no hace al uso esencial"
  resolution: Celda de Memoria reescrita a "Se le pide que recuerde, en lenguaje natural"; la verificación en chat nuevo bajó a las notas como buena práctica.
  tags: [slide-content, rewrite, accuracy]
- talk: ia-para-equipos
  date: 2026-08-27
  location: Slide "2. Cada pieza, su escenario"
  feedback: ""Armá el reporte con nuestro formato" cambialo por "/reporte-semanal -> Arma el reporte utilizando los conectores financieros, luego escribilos en un archivo y envialo por Gmail a colegas""
  resolution: El ejemplo de Habilidades ahora es el comando `/reporte-semanal` con su flujo completo (conectores financieros, archivo, Gmail).
  tags: [slide-content, rewrite, accuracy]
- talk: ia-para-equipos
  date: 2026-08-27
  location: Slide "2. Cada pieza, su escenario"
  feedback: ""Instrucciones escritas una vez, se invocan por nombre" cambialo por "Flujos de trabajo enteros, invocados con un solo comando""
  resolution: Celda de uso de Habilidades reescrita.
  tags: [slide-content, rewrite, accuracy]
- talk: ia-para-equipos
  date: 2026-08-27
  location: Slide "2. Cada pieza, su escenario"
  feedback: ""Se describe el trabajo y la cadencia; se prueba con Run now" cambialo por "Se describe una secuencia de pasos -puede ser invocando un skill o a traves de un prompt que reutiliza skills (o no)-, luego se ejecuta solo.""
  resolution: Celda de Tareas programadas reescrita; el Run now bajó a las notas como buena práctica.
  tags: [slide-content, rewrite, accuracy]
- talk: ia-para-equipos
  date: 2026-08-27
  location: Slide "2. Cada pieza, su escenario"
  feedback: ""La app de escritorio, sobre una carpeta concedida" cambialo por "Paramos a Claude/ChatGPT en una carpeta para que analice, edite y cree archivos""
  resolution: Celda de Cowork reescrita.
  tags: [slide-content, rewrite, accuracy]
- talk: ia-para-equipos
  date: 2026-08-27
  location: Slide "3. Plugins: el paquete"
  feedback: "Poner conectores de ventas de ejemplo (Apollo, Canva, Gmail, Claude in Chrome) + skills /outreach-diario, /trend-semanales y /engagement-linkedin + el empaquetado en Plugin para evolucionar y compartir esa forma de trabajar (o proveerla como servicio a clientes)"
  resolution: Lámina reescrita con el ejemplo de ventas completo: los cuatro conectores, las tres skills con sus pipelines paso a paso y el remate del paquete compartible o vendible como servicio. Notas actualizadas: recorrer /outreach-diario en voz alta.
  tags: [expand, slide-content]
- talk: ia-para-equipos
  date: 2026-08-27
  location: Slide "1. ...quiero editar un archivo con un colega"
  feedback: "agregar un estimado de tiempo perdido en tareas de transmision/descarga/apertura/carga al chat, esfuerzo cognitivo de comparar versiones, reversion, costo de almacenamiento; y el estimado *compuesto* de años sin solución superadora"
  resolution: Dos ítems nuevos: "el costo de cada vuelta" (el desglose completo, 10-15 min por ciclo) y "el costo compuesto" (una hora semanal por persona, más de una semana laboral al año por archivo). Notas: los números son ilustrativos y se arman en vivo con la sala, componiendo ciclos × semanas × años.
  tags: [expand, slide-content, add-visual]
- talk: ia-para-equipos
  date: 2026-08-27
  location: Slide "1. Las necesidades, destiladas"
  feedback: "agregar una frase que plantee un objetivo: sistema centralizado accesible desde cualquier dispositivo o IA, compartir selectivo decidido por el usuario, y repositorio compartido para las organizaciones"
  resolution: Frase-objetivo agregada en negrita al pie de la lámina, con la explicación del compartir selectivo en las notas.
  tags: [slide-content, positioning]
- talk: ia-para-equipos
  date: 2026-08-27
  location: Slide "3. La tabla de herramientas"
  feedback: "tambien agregar que cada proveedor de IA tiende a evitar que estas funcionalidades puedan ser compartidas para evitar la fuga de usuarios"
  resolution: El encabezado de la lámina ahora trae la lectura de incentivos (a cada proveedor le conviene que nada se comparta fuera de su plataforma), y las notas la desarrollan: la columna Cross-AI no está vacía por accidente.
  tags: [slide-content, positioning]
- talk: ia-para-equipos
  date: 2026-08-27
  location: Slide "1. Un repositorio que no depende de nada tuyo"
  feedback: "en el grafico, cada persona tambien tiene que tener su propio repositorio que puede elegir compartir selectivamente con el equipo (consideracion de seguridad importante)"
  resolution: Diagrama redibujado con la capa de repositorios personales y la flecha de "comparte selectivamente" hacia el repositorio del equipo; ítem nuevo en la lámina y notas con "nada se comparte por defecto".
  tags: [visual, slide-content, accuracy]
- talk: ia-para-equipos
  date: 2026-08-27
  location: Slide "4. Demo: dos IAs, un documento"
  feedback: "la demo en vivo la hago yo como presentador usando claude en mi computadora y chatgpt en mi celular"
  resolution: Demo reescrita para un solo presentador: Claude en la computadora proyectada, ChatGPT en el celular; suma la prueba cross-device a la cross-AI y el guion de notas quedó paso a paso con esa mecánica.
  tags: [rewrite, slide-content]
- talk: ia-para-equipos
  date: 2026-08-27
  location: Slide "3. Repaso: subagentes, delegar hacia adentro"
  feedback: "aclarar que esta slide es de repaso"
  resolution: Título cambiado a "Repaso: subagentes, delegar hacia adentro" y primera línea en negrita marcándolo como repaso que se refresca porque la misión los usa.
  tags: [positioning, slide-content]
- talk: ia-para-equipos
  date: 2026-08-27
  location: Slide "4. Lo que armaron es un sistema multi-agente"
  feedback: "no mezclar subagentes aca porque confunde: los sub-agentes son multiagente a nivel individual; el sistema colaborativo es cuando el agente de una persona se comunica con el de otra, o cuando los agentes de una misma persona (su claude y su chatgpt) comparten conocimiento y se comunican a través de él, en vivo o asincrónico (lo más común, seguro y trazable)"
  resolution: Lámina reescrita con los dos niveles (individual con subagentes vs colaborativo) y el ítem "en vivo o asincrónico"; los subagentes salieron del diagrama, que ahora muestra solo el nivel colaborativo. Notas reescritas para separar los niveles.
  tags: [rewrite, restructure, accuracy]
- talk: ia-para-equipos
  date: 2026-08-27
  location: Slide "4. Lo que armaron es un sistema multi-agente"
  feedback: "agrega una slide posterior: si no somos programadores no queremos autonomía 100% sin supervisión humana por más cool que parezca; trae problemas y es difícil de hacer funcionar bien; con versionado podemos revertir errores y se puede hacer con tareas programadas"
  resolution: Lámina nueva 6.5 "Autonomía, con supervisión": la autonomía total no es el objetivo, el versionado como red de seguridad, y la dosis justa (tareas programadas acotadas + revisión humana).
  tags: [add-slide, slide-content]
- talk: ia-para-equipos
  date: 2026-08-27
  location: Slide "5. Autonomía, con supervisión"
  feedback: "agregar tambien que la autonomía es algo que se obtiene incrementalmente con la correcta evolucion y supervision del sistema, de la mano de la práctica y el aumento del expertise que construyen los miembros de la organización a raíz del uso de herramientas de IA"
  resolution: Ítem nuevo "La autonomía se gana de a poco" con esa idea; las notas suman la trayectoria de las dos curvas (evolución supervisada del sistema + expertise de la gente) como lo que permite soltar la mano gradualmente.
  tags: [slide-content, expand]
- talk: ia-para-equipos
  date: 2026-08-27
  location: Slide "2. Los siete milestones"
  feedback: ""una empresa por empleado" cambialo por "un ticker (accion) por empleado""
  resolution: Milestone 5 de la lámina reescrito como "un ticker (acción) por empleado". El enunciado de la misión sigue diciendo "repartir las empresas"; avisar si también hay que cambiarlo.
  tags: [terminology, slide-content]
- talk: orquestacion-de-agentes
  date: 2026-08-27
  location: Slide "4. El cambio de modelo mental"
  feedback: "Borrar «La pregunta que sigue»"
  resolution: Lámina "1.5 La pregunta que sigue" eliminada y archivada verbatim en Cut material. La sección 1 baja a 4 láminas y el deck a 42; no hubo renumeración porque era la última de su sección. Era la transición que cerraba la sección y abría el desacuerdo entre Anthropic y Cognition que la sección 2 desarrolla, así que el puente bajó verbatim a las notas de "El cambio de modelo mental", que ahora cierra la sección: la pregunta del paralelismo, el aviso de que lo que viene es un desacuerdo real entre dos equipos serios y no una encuesta de opciones, y las dos respuestas (la ingenua y la documentada). Barrido: la 3.1 era su par simétrico y su nota decía "simétrica a la 1.7", puntero que además estaba stale desde el corte de la ronda 8 porque la sección 1 nunca tuvo siete láminas; ahora dice que su par se cortó y que quedó sola haciendo el trabajo de bisagra. Ninguna otra referencia apuntaba a esta lámina.
  tags: [slide-content, cut, length]
- talk: orquestacion-de-agentes
  date: 2026-08-27
  location: Slide "1. Qué es un subagente"
  feedback: "«Qué es un subagente» no esta tan enfocada a Anthropic sino mas una definicion coceptual"
  resolution: La lámina 2.1 pasa de definición ilustrada con el caso de Anthropic a definición conceptual. Salieron del cuerpo los dos anclajes de proveedor: la llamada a herramienta `run_subagent` y el truncado a 200.000 tokens, que quedaban como si fueran propiedades del subagente y no de una implementación. El lead ahora dice lo que sí es general (crear un subagente es una acción del agente principal en marcha, no una pieza configurada antes) y la ventana de contexto se define por lo que importa, que es que sea finita. Suma una cuarta tarjeta, «Por qué existe la figura», que enuncia el para qué en abstracto: un contexto propio por subtarea y un solo lugar donde se juntan los resultados. Nada se perdió: los números y los nombres propios bajaron a notas, con el dato de los 200.000 tokens conservando su función, que es explicar por qué en el diagrama de la lámina siguiente la caja Memory está afuera del agente principal. Las notas suman además la respuesta a la pregunta que la lámina ahora invita: el mecanismo es general, y lo que cambia con cada proveedor es el tamaño de la ventana y el nombre de la herramienta. La atribución `Anthropic, jun-2025` se conserva en lámina porque el material sigue saliendo de ahí y la regla de casa es fuente visible.
  tags: [slide-content, rewrite, too-academic]
- talk: orquestacion-de-agentes
  date: 2026-08-27
  location: Slide "2. La forma que funciona"
  feedback: "Borrar «+90,2% sobre un agente único, en la eval interna de Anthropic (prueba propia, sin rúbrica ni conjunto de prueba públicos).»"
  resolution: Eliminado el +90,2% de la lámina 2.2, en los dos lugares donde estaba. Del cuerpo salió la línea entera con su atribución. Y del diagrama salió el rótulo «+90,2% sobre un agente único», que estaba dibujado adentro del SVG como título en rojo: no venía del ASCII sino que el renderizador lo había levantado de la prosa de la lámina, así que borrar el texto del cuerpo no lo habría sacado del dibujo. Se editó el SVG a mano y se recortó el viewBox 44 unidades desde arriba para cerrar el hueco que dejó el título; el encuadre pasa de un desbalance de 2,27× a 1,14×. El sello del SVG queda intacto porque el ASCII no cambió ni un carácter, así que el próximo Pulido no lo va a re-renderizar ni a pisar la edición. Se revisaron los otros ocho diagramas por el mismo motivo: ninguno lleva texto inyectado desde la prosa, todos sus rótulos vienen del ASCII. El número sobrevive en las notas del orador, con la salvedad de que es prueba propia sin rúbrica ni conjunto de prueba públicos, para que el presenter decida si lo dice.
  tags: [slide-content, cut, visual]
- talk: orquestacion-de-agentes
  date: 2026-08-28
  location: Slide "2. Objetivos"
  feedback: "Estoy pensando en una lista de objetivos como un slide. Que sugeris que seria ?. Ponelo aca."
  resolution: Lámina "Objetivos" agregada como 1.2, después del gancho y no antes: la 1.1 abre con el problema sentido y sus propias notas piden abrir ahí y no con una definición, así que una lista de objetivos delante la habría desactivado. La sección 1 pasa a 5 láminas y el deck a 43; renumeradas 1.2-1.4 a 1.3-1.5 y corregida la única referencia cruzada afectada (la nota de 3.6, que apuntaba a la escalera de la lámina 1.3 y ahora apunta a la 1.4). Los cuatro objetivos se redactaron como CAPACIDADES y no como ideas, a propósito: el deck ya cierra con "Las cuatro ideas de la clase", y si la lámina de apertura listara ideas la sala leería el remate en el minuto tres y el cierre aterrizaría en falso. Cada objetivo sale de un `Goal of this section` que ya estaba escrito, uno por movimiento: decidir si repartir cubre las secciones 1 y 2, escribir una Task la 3, juzgar una herramienta la prueba de orquestación que atraviesa 3 a 5, y sumar un rol la 6. Las Sources dicen explícitamente que el encuadre es del curso y no del corpus, para que nadie busque un registro que no existe. Las notas avisan que el cuarto objetivo depende de que la sección 6 se dicte de verdad, y que si el tiempo aprieta conviene no prometerlo.
  tags: [slide-content, add-slide, agenda]
- talk: orquestacion-de-agentes
  date: 2026-08-28
  location: Slide "2. Objetivos"
  feedback: "Me gustaria que los objectivos esten un poco connectados a las presentaciones de cowork. Es decir, lo que ven es una evolucion"
  resolution: Los cuatro objetivos se conectan con el arco del curso, verificado contra las tesis de las clases anteriores y no inventado: `talks/claude-cowork` dice que el usuario «delega resultados completos combinando sus piezas», y `talks/agent-fundamentals` que «un agente sirve o no sirve según una medida de desempeño definida antes de construirlo». El lead nombra esa continuidad en una línea (en Cowork se aprendió a delegar un resultado completo, en la anterior a medir si el agente sirve, y acá los agentes son varios a la vez) y el segundo objetivo la hace concreta: la Task no es un concepto nuevo, es la misma delegación de Cowork con dueño, estado, hilo y criterio de cierre. La evolución se dice en prosa plana y no como fórmula de arco: `desrobotizar` prohíbe los titulares «De X a Y» y las plantillas «X deja de Y y pasa a Z», que son la forma obvia y la equivocada de escribir esto. Las notas llevan el arco completo con el detalle de cada clase y la instrucción de nombrarlo con tres palabras en orden, delegar, medir, gobernar, que son dos que la sala ya practicó y una que es la de hoy.
  tags: [slide-content, rewrite, tone]
- talk: orquestacion-de-agentes
  date: 2026-08-28
  location: Slide "2. Objetivos"
  feedback: "Creo que tambien el objectino no es solo cowork, es traer es poner en la mesa «Organizaticion Agenticas»"
  resolution: La lámina 1.2 deja de ser sólo la continuación de Cowork y pone el concepto sobre la mesa con nombre: **organización agéntica**. El lead lo enuncia y lo define en la misma línea (varios agentes con puesto, jefe, presupuesto y rastro), y el cuarto objetivo pasa de "Sumar un rol · agregar un agente a una empresa" a "Sumar un puesto · agregarle un rol a una organización que ya corre", que usa el vocabulario nuevo en vez de rodearlo. El término no existía en ninguna parte del deck, aunque la idea es su columna vertebral y estaba construida sin nombre: la lámina 1.1 se llama "Diez agentes, ninguna organización" y plantea la ausencia; la 3.9 la entrega («sin esa pieza hay agentes actuando, con ella hay una organización que se puede inspeccionar y frenar»); la sección 4 recorre sus mecanismos, que son los de cualquier organización (organigrama, presupuesto, aprobaciones, auditoría); y la sección 6 muestra una corriendo. Nombrarlo en la apertura le da a la sala una etiqueta para todo lo que sigue, y las notas listan esos cuatro puntos de aterrizaje para que el término no quede huérfano. Las notas suman además la definición corta para decir en sala y el matiz que hace la diferencia: lo que vuelve organización a un conjunto de agentes es que existan puesto, jefe, presupuesto y rastro, no la cantidad de agentes. Y el arco de tres palabras (delegar, medir, gobernar) ahora dice también qué cambia con la tercera: el sujeto. En Cowork era un agente; acá es una organización.
  tags: [slide-content, rewrite, thesis]
- talk: orquestacion-de-agentes
  date: 2026-08-28
  location: Slide "2. Objetivos"
  feedback: "Revisa la de objecticos y hacela mas compacta."
  resolution: Lámina compactada sin perder nada. El lead baja de 205 a 127 caracteres: dice lo mismo en una oración en vez de dos, conservando las dos cosas que las rondas anteriores le pidieron, la continuidad con Cowork y el concepto de organización agéntica con su definición. Los cuatro cuerpos bajan a 64-70 caracteres y quedan parejos entre sí, que es lo que hace que una fila de cuatro tarjetas se lea de un vistazo; el más largo pasa de 76 a 70. Se conservó la disposición en fila, que ya era la más compacta para cuatro ítems: una sola banda horizontal en vez de una grilla. No se sacó ninguno de los cuatro objetivos ni se movió contenido a notas para adelgazar la lámina, porque el material que se recortó era redundancia de redacción y no información. Las notas suman una línea que dice por qué la lámina es corta a propósito y advierte que no se lee en voz alta: el desarrollo está en las notas y se dicta, y leer la lámina desperdicia el minuto y medio que vale.
  tags: [slide-content, length, rewrite]
- talk: orquestacion-de-agentes
  date: 2026-08-28
  location: Slide "2. Objetivos"
  feedback: "Sigo sin ver en los objectivos el entender que es una empreza virtualizada de agentes. Connectada."
  resolution: Agregado como PRIMER objetivo "Entender la empresa virtualizada", que faltaba: los cuatro que había eran todos de acción (decidir, escribir, juzgar, sumar) y ninguno de comprensión, cuando la comprensión es justamente la pieza de la que cuelgan los otros cuatro. Va primero por eso. El concepto sale del lead, donde estaba como encuadre, y pasa a ser un objetivo declarado; el lead se acorta a 96 caracteres y ahora sólo hace la conexión con Cowork (allá se le delegaba a un agente, hoy son muchos y juntos forman una empresa), que es lo que el pedido llama "conectada". Unificado el nombre: la clase lo llama **empresa virtualizada de agentes** y ya no alterna con "organización agéntica", que era la misma idea con vocabulario más técnico; las notas dicen explícitamente que no se mezclen los dos en sala porque suenan a dos cosas distintas. El cuerpo del objetivo nuevo se acortó de 108 a 76 caracteres para emparejarlo con los otros cuatro (62-70): en una grilla de cinco, uno notoriamente más largo rompe la lectura de un vistazo, y el contraste "y no un grupo de herramientas" era además el patrón "X, no Y" que `desrobotizar` prohíbe, así que bajó a notas donde se dice completo y en negrita. La disposición pasa de fila a grilla, porque cinco ítems con cuerpos de ~70 caracteres exceden el presupuesto de la fila (que a N=5 exige ≤60) y la grilla los acomoda en 3+2 sin achicar la letra. Las notas suman el matiz que el presenter tiene que dejar clavado, que es el error de lectura más común: la diferencia entre una empresa de agentes y un grupo de herramientas es de estructura, no de escala.
  tags: [slide-content, add-slide, rewrite]
- talk: orquestacion-de-agentes
  date: 2026-08-28
  location: Slide "2. Objetivos"
  feedback: "Y como objetivo, ver papercliping"
  resolution: Agregado el objetivo "Ver Paperclip por dentro · los mecanismos que gobiernan una empresa de agentes, con su alcance real". Faltaba y era un hueco real: las secciones 4 y 5 son once láminas de Paperclip y ningún objetivo las cubría. "Juzgar una herramienta" es el criterio abstracto que la sección 3 construye, no el recorrido por el producto. Va quinto, entre el criterio y la misión, porque ese es el orden de la clase: primero se arma el criterio, después se lo aplica a un producto concreto, después se suma un puesto. Con seis objetivos en ese orden la lámina funciona además como mapa del recorrido, y las notas lo dicen. Las dos palabras que hacen el trabajo son «alcance real», que es el vocabulario del Goal de la sección 5: la clase muestra cada mecanismo y también dónde termina, corrigiendo lo que el material del producto exagera. Las notas suman el matiz que hay que decir apenas se nombra el producto, porque es la pregunta que la sala hace: Paperclip es el instrumento y no el tema, y si alguien pregunta si la clase enseña Paperclip, la respuesta honesta es que enseña a mirar cualquier herramienta de orquestación y usa esta como caso. El cuerpo entra en 73 caracteres, dentro del rango de los otros cinco (62-77), así que la grilla pasa de 3+2 a dos filas de tres sin que ninguna tarjeta desentone. Actualizada además la salvedad del final: el que depende de que la sección 6 se dicte de verdad ya no es el cuarto sino el último, y ahora dice que los otros cinco se cumplen aunque la clase termine en la sección 5.
  tags: [slide-content, add-slide, agenda]
- talk: orquestacion-de-agentes
  date: 2026-08-28
  location: Slide "2. Objetivos"
  feedback: "Creo que falta en box de Orquestracion"
  resolution: Agregado el objetivo "Orquestar", que faltaba pese a dar nombre a la clase: estaba escondido dentro de "con qué patrón" en el objetivo de repartir. Su cuerpo es la definición de la lámina 1.3 palabra por palabra (quién hace qué, en qué orden, con qué información y bajo qué tope de gasto), así que la lámina de apertura y la de definición dicen lo mismo y no hay dos versiones del término dando vueltas. Va segundo, después de entender la empresa y antes de decidir si repartir, porque orquestar es el marco y repartir es una decisión adentro de ese marco. El objetivo de repartir queda entonces con lo que le es propio, el cuándo y el cuánto cuesta, y le cede el "con qué patrón" al nuevo. Con siete objetivos la lámina llega a su techo, así que se recortaron los siete cuerpos a 48-65 caracteres (venían de 62-77) y la disposición pasa a la plana, sin tarjetas: es la única que acomoda siete en 4+3 centrado, mientras que la grilla los habría dejado en 3+3+1 con uno colgando solo en la última fila. La composición plana además es la más liviana, que es lo que el presenter pidió dos rondas atrás. Las notas suman que las cuatro decisiones que nombra orquestar son de management y no de arquitectura, que es la tesis de la clase en una línea.
  tags: [slide-content, add-slide, thesis]
- talk: orquestacion-de-agentes
  date: 2026-08-28
  location: Section "3. La Task"
  feedback: "Borrar "De elegir patrón a rendir cuentas""
  resolution: Lámina 3.1 "De elegir patrón a rendir cuentas" eliminada completa y archivada verbatim en Cut material. Era la bisagra que cerraba el movimiento de arquitectura y abría el de gobierno; su par simétrico de la sección 1, "La pregunta que sigue", ya se había cortado el 2026-08-27, así que la sección 3 pasa a abrir directamente en "Qué es una Task" y baja de 10 a 9 láminas. El planteo no se pierde: las dos preguntas del directorio (quién autorizó, cuánto costó) con sus dos respuestas bajaron a las notas de la nueva 3.1, que ahora hereda ese trabajo de apertura. Renumeradas las nueve láminas de la sección (3.2-3.10 a 3.1-3.9) y renombrados los tres tripletes de diagrama por posición, con mv y sin re-render: s3-3-1-ciclo-vida-task a s3-2-1, s3-6-1-linaje-objetivos a s3-5-1 y s3-9-1-task-tres-trabajos a s3-8-1; el sello talksmith-ascii-sha256 sigue correspondiendo al payload, que no cambió. Barrido de las 14 referencias cruzadas vivas (secciones 1, 3 y 5 más cuatro entradas de Open questions), sin tocar las que viven dentro de Resolutions cerradas ni de Cut material. Una referencia se reescribió en vez de renumerarse: la nota de Campos principales que se cobraba "la segunda pregunta de la lámina 3.1" ahora nombra la imputación del gasto por sí sola. Se pierde sin lámina propia la observación de que los tres patrones de coordinación tratan la trazabilidad como propiedad deseable sin darle mecanismo, que era el aporte del registro de Kore.ai a esta lámina.
  tags: [cut, slide-cut, transition]
- talk: orquestacion-de-agentes
  date: 2026-08-28
  location: Section "3. La Task"
  feedback: "Borrar "Con esa cadena escrita, Paperclip promete que «los agentes saben qué hacer y por qué».""
  resolution: Línea de cierre eliminada del cuerpo de la lámina 3.6 "Qué es una mission y qué es un goal". El cuerpo termina ahora en las cuatro tarjetas de la cadena y su atribución; nada más se tocó. La promesa del producto no se pierde: la línea **Original:** de las notas, que existía para dar el inglés de esa cita traducida y quedaba huérfana sin ella, se reescribió como nota de procedencia que dice explícitamente que la promesa ya no va en lámina y queda a mano por si la sala pregunta qué se gana con escribir la cadena entera. Las cuatro entradas de Sources quedan intactas, incluida la del README que reporta la misma frase.
  tags: [cut, body-line, quote]
- talk: orquestacion-de-agentes
  date: 2026-08-28
  location: Section "3. La Task"
  feedback: "Borrar "La cuarta pregunta, revertir lo ya ejecutado, no tiene respuesta seria para acciones externas. Un post publicado o un mail enviado no se deshacen.""
  resolution: Línea de cierre eliminada del cuerpo de la lámina 3.9 "La prueba de la orquestación". El cuerpo queda en las tres preguntas numeradas y su atribución, y la enumeración sigue siendo coherente porque el cuerpo ya decía "las tres preguntas". La corrección al material fuente no se pierde y sigue siendo dictable: el párrafo de notas que empezaba "El cuarto punto es una corrección deliberada" apuntaba a una línea que ya no existe, así que se reescribió para introducir la cuarta pregunta por sí mismo, con el post publicado y el mail enviado como ejemplos, antes de pasar al argumento sobre rewind que ya estaba. Sources sin cambios: el registro sigue marcando que rewind aparece una sola vez y nunca se define. La entrada de Open questions sobre el trabajo cortado y la del paso 1 de la misión, que también nombran rewind, no dependían de esta línea.
  tags: [cut, body-line, source-critique]
- talk: orquestacion-de-agentes
  date: 2026-08-28
  location: Section "1. Agentes descoordinados"
  feedback: "Borrar "AGENTES DESCOORDINADOS" — sería este slide "Agentes capaces. Coordinación cero. Ninguna misión compartida. Ninguna forma de ver de un vistazo qué me estaba costando cada cosa.""
  resolution: Aclarado por el presenter: "AGENTES DESCOORDINADOS" es el rótulo de sección que la lámina 1.1 muestra arriba, y como esa lámina es de tipo cita y no lleva título propio, ese rótulo era el único texto grande en pantalla. El pedido era la lámina, no la sección. Lámina 1.1 "Diez agentes, ninguna organización" eliminada completa y archivada verbatim en Cut material: era la apertura de la clase, con la confesión de Mark R. Hinkle como gancho del problema sentido. La sección 1 pasa a abrir en "Objetivos" y baja de 5 a 4 láminas; renumeradas 1.2-1.5 a 1.1-1.4. Bajó a las notas de la nueva apertura todo lo que era carga de la clase y no de la lámina: la definición de agente con sus dos fronteras y el puntero al 4x de tokens (estaba acá desde el corte de "Qué es un agente" el 2026-08-26 y una entrada de Open questions pide expresamente no perderla), la pregunta de apertura a la sala, la cita de Hinkle como línea dictable con atribución, y la salvedad de que Hinkle es publisher de un newsletter y sirve para el problema y no para evaluar el producto. Reescritas dos notas que se cobraban la lámina cortada: la de "Objetivos" empezaba "Va después del gancho y no antes, a propósito" y ahora explica que es la apertura y cómo instalar el problema de palabra; la del nombre "empresa virtualizada de agentes" citaba la lámina anterior por título y ahora atribuye el planteo de la ausencia a la sección 1. Renumeradas dos referencias cruzadas vivas (1.3 a 1.2 en Objetivos, 1.4 a 1.3 en la sección 3) y actualizadas dos entradas de Open questions, la de la anécdota del fondo de cobertura y la de agente-sin-definir, que apuntaban a la lámina 1.1. Borrado el sidecar images/s1-1-1-aside.imgprompt: la directiva generate-image de esta lámina nunca se había cumplido y quedan dos en el deck. Sin renombres de diagrama: la sección 1 no tiene ninguno.
  tags: [cut, slide-cut, opening]
- talk: orquestacion-de-agentes
  date: 2026-08-31
  location: Slide "2. Quién es quién en Atlas"
  feedback: "Tambien borra en presentacion y slides que solo hay un usuario: austral-admin@example.com. Se solia mencioanr 3."
  resolution: Barrido del segundo usuario humano en las tres láminas de la sección 6 que lo nombraban. En la 6.2: el lead pasa de «cuatro agentes y dos humanos» a «cuatro agentes y un humano», la ficha del Content Reviewer se elimina y la de Austral Admin absorbe su función («El único humano: crea agentes, goals y proyectos, y aprueba cada blog»), el conteo de las notas baja de seis fichas a cinco, y la nota que explicaba la separación admin / content-reviewer se reescribió: ahora dice que la gobernanza no depende de repartir permisos entre personas sino de que el sistema pare y espere a un humano en momentos definidos. En la 6.3 el decisor de la APROBACION 2 pasa a ser el board (ver su propia entrada). En la 6.4 las notas dejan de cambiar de cuenta entre pasos. Salvedad de procedencia, deliberada: las Sources de 6.2 y 6.3 NO se tocaron. Siguen diciendo «las dos cuentas humanas con su rol» y «content-reviewer para el contenido producido» porque eso es lo que los registros del corpus efectivamente dicen —captura de la instancia del 2026-08-27— y las Sources son atribución, no lámina. La discrepancia entre el corpus y la instancia actual queda anotada en Open questions.
  tags: [alcance, exactitud-factual, instancia]
- talk: orquestacion-de-agentes
  date: 2026-09-01
  location: Slide "1. CoWork y Paperclip"
  feedback: "Pone como primer slide «CoWork es un empleado, Paperclip es la compañía.»"
  resolution: Lámina «CoWork y Paperclip» movida de 4.2 a 1.1: ahora abre la clase. Sin hook de conexión en la sección 4, a pedido explícito del presenter, así que la nota que la llamaba «la bisagra entre los dos movimientos de la clase» se reemplazó por la que describe su nuevo trabajo de apertura. Bajaron con ella a sus notas las dos cosas que eran carga de la lámina que abre y no de «Objetivos»: la definición de agente en una línea con sus dos fronteras y el puntero al 4× de tokens, y el ritual de apertura (la pregunta a la sala sobre cuántos tienen herramientas de AI corriendo sin saber qué gasta cada una, más la confesión de Hinkle como cita dictable con su salvedad de publisher). Las notas de «Objetivos» dicen ahora que va tercera y por qué, y ya no repiten nada de eso. La sección 1 pasa de 4 a 6 láminas contando la lámina nueva del pedido siguiente, y la sección 4 baja de 8 a 7; renumeradas 1.1-1.4 a 1.3-1.6 y 4.3-4.8 a 4.2-4.7, deck de 41 a 42 láminas. Renombrados dos tripletes de diagrama por posición, con mv y sin re-render: s4-3-1-org-chart-agentes a s4-2-1 y s4-8-1-tarjeta-aprobacion a s4-7-1; el sello talksmith-ascii-sha256 sigue correspondiendo al payload, que no cambió. Barrido de las 14 referencias cruzadas vivas (secciones 1, 3, 4 y 6 más cuatro entradas de Open questions), sin tocar Cut material —sha1 24c89005 idéntico antes y después— ni las Resolutions cerradas. Una se reescribió en vez de renumerarse: la entrada de Open questions sobre `runtime` decía «La lámina 4.2 "Qué es un runtime"», número que desde hoy ocupa Org Chart, y ahora la nombra por título como hacen las entradas hermanas. También se actualizaron el Goal de la sección 1 y el arco narrativo de la Agenda, que arrancaban en el problema de los agentes descoordinados y ahora arrancan en la diferencia de nivel entre una herramienta y una compañía.
  tags: [move, restructure, bad-order]
- talk: orquestacion-de-agentes
  date: 2026-09-01
  location: Slide "2. Qué hay que definir para armar una compañía"
  feedback: "Necesito trambien otra slide que intente day una introduccion a que seria una compañia virtual y a medida que vamos avanzando lo connecto a papercliping. / Cosas que imagina una compania: Mission y objeticos, Personas con roles, reponsabilidad (agentes), un flujo de trabajo documentado (tasks). Que mas se ocurre que deberia ir ? / Personas con roles (que necesitan un organizational desing). Es decir, es slide es mas: Si empezamos una compañia que es lo que tenemos que definir."
  resolution: Lámina nueva 1.2 «Qué hay que definir para armar una compañía», entre la línea que abre la clase y «Objetivos». El encuadre sigue la aclaración del presenter: no es qué tiene una compañía sino qué hay que definir para arrancar una, así que los seis ítems están escritos como decisiones de fundación y «personas con roles» pasó a **diseño organizacional** (qué roles hacen falta y quién le responde a quién), que es lo que el pedido agregaba. Van los tres que trajo el presenter —misión y objetivos, personas con roles, flujo de trabajo documentado— más tres propuestos y aceptados: presupuesto, quién firma y qué queda escrito, que son las tres piezas del claim de la tesis (dueño, estado, rastro) y las dos preguntas del directorio (cuánto costó, quién autorizó). Cada ítem se paga después en el deck y las notas dicen dónde, para que la lámina funcione como mapa y no como lista: 3.5 y 3.6, 4.2, la sección 3 entera, 4.6 y 2.5, 4.7, y 3.7. Dos ausencias deliberadas quedan escritas en notas para que una sesión futura no las «arregle»: la comunicación entre áreas, porque la clase argumenta justo lo contrario (Tasks con dueño en vez de mensajes con onda), y la supervisión, porque el heartbeat es un mecanismo y no una decisión de fundación. Queda pendiente de decisión del presenter el séptimo ítem candidato, llaves y accesos: es el único que anticiparía la sección 5, que hoy es la única sección sin ítem que la nombre, y se dejó afuera para mantener la lista en seis. Sources declara que el encuadre es del curso y no del corpus, como en «Objetivos».
  tags: [add-slide, slide-content, restructure]
- talk: orquestacion-de-agentes
  date: 2026-09-01
  location: Slide "2. Objetivos para hoy"
  feedback: "Mover slide Objectivos antes de «Qué hay que definir para armar una compañía». Y no se llama «Objectivos» sino Objectivos para Hoy"
  resolution: La lámina de objetivos pasa a ser la 1.2 y «Qué hay que definir para armar una compañía» baja a 1.3; la sección 1 queda en CoWork/Paperclip, objetivos, mapa de la compañía, orquestar, tres niveles y cambio de modelo mental. Retitulada «Objetivos para hoy» — se corrigió la ortografía del pedido (Objetivos, no Objectivos) y se dejó en minúscula la última palabra, que es la caja del resto de los títulos del deck. Cero renumeración de referencias cruzadas: las dos referencias vivas de la sección apuntan a 1.4 y a 1.5, que son las que no se movieron. Barrido de las cuatro costuras que sí cambian con el orden: las notas de la lámina de objetivos decían que iba tercera, después del mapa, y ahora dicen que va segunda y que la siguiente aterriza la promesa; las notas del mapa dicen ahora que llega después de los objetivos y por qué; el Goal de la sección 1 y el arco narrativo de la Agenda invierten los dos movimientos. El título viejo sigue apareciendo dentro de Resolutions cerradas y de Cut material, que no se tocan.
  tags: [move, rename, bad-order]
- talk: orquestacion-de-agentes
  date: 2026-09-01
  location: Slide "4. Qué es orquestar"
  feedback: "Hace mucho mas compacto «Orquestar es decidir quién hace qué, en qué orden, con qué información y bajo qué límite de gasto. La definición de Kore.ai apunta al mismo lugar: el patrón de orquestación «define cómo interactúan los agentes, cómo comparten contexto y cómo colaboran para completar tareas complejas».» esto ..."
  resolution: Cuerpo de la lámina compactado de 322 a 97 caracteres: queda solo la definición propia, «Orquestar es decidir quién hace qué, en qué orden, con qué información y bajo qué límite de gasto». Se saca de lámina la corroboración de Kore.ai, que decía lo mismo con otras palabras y ocupaba dos tercios del cuerpo. No se pierde: baja a las notas del orador en español, con el aviso de que estaba en lámina y de que sirve si alguien pide fuente, justo arriba de la línea **Original:** en inglés que ya estaba. La definición propia no se tocó ni una palabra a propósito: las notas de «Objetivos para hoy» la citan textual ("su cuerpo es la definición de la lámina 1.4, palabra por palabra"), así que reescribirla habría dejado dos versiones del término dando vueltas. Los tres bullets etiquetados, la etiqueta de fuente en lámina y las Sources quedan igual, y Kore.ai se sigue nombrando dos veces en el cuerpo, así que la atribución visible no depende de la frase que salió.
  tags: [compact, slide-content, too-dense]
- talk: orquestacion-de-agentes
  date: 2026-09-01
  location: Slide "3. Qué hay que definir para armar una compañía"
  feedback: "En «Qué hay que definir para armar una compañía» falta un foco grande donde todo esto tiene que estar orquestrado. El «Cómo se trabaja» es algo asi mas Orquestracion del Trabajo / Fijate si tenes alguna sugerencia mejor"
  resolution: El foco entra por el lead, que es el texto más grande de la lámina, y no como un séptimo ítem: «Una compañía se define antes de que alguien trabaje: seis decisiones. **Orquestar es sostener las seis mientras el trabajo corre.**» Esa es la sugerencia distinta que el presenter pidió, y la razón es que orquestar no es una cosa más que se define al fundar, es el verbo que corre sobre las seis; puesto como ítem se leería como par del presupuesto y de las aprobaciones, que es justo lo contrario de lo que la clase argumenta. La lámina además lo puede demostrar y no solo afirmarlo, así que las notas suman el mapeo: las cuatro decisiones de la definición de orquestar caen adentro de la lista —quién hace qué es el diseño organizacional, en qué orden es el flujo de trabajo, bajo qué límite de gasto es el presupuesto, y con qué información es lo que la sección 3 contesta con la Task—, lo que además deja medio dictada la lámina siguiente. El ítem 3 sí se renombró, y con el vocabulario del propio presenter: de «Cómo se trabaja» a **«El flujo de trabajo»**, que es como lo llamó en la lista original («un flujo de trabajo documentado (tasks)»); se prefirió a «Orquestación del trabajo» para no tener la palabra orquestar haciendo dos trabajos distintos en la misma lámina, uno como marco y otro como ítem. El cuerpo del ítem no cambió y las Sources y las notas se barrieron para nombrarlo igual.
  tags: [slide-content, rename, positioning]
- talk: orquestacion-de-agentes
  date: 2026-09-01
  location: Slide "3. Qué hay que definir para armar una compañía"
  feedback: "Agreguemos despues de «Qué hay que definir para armar una compañía» 3 quiz para pregunar: 1) Que es un Agente 2) Que es Sub-Agente . 3) Que es y que se guarda en el contexto de un LLM"
  resolution: Tres láminas de quiz nuevas, 1.4 a 1.6, después del mapa de la compañía: qué es un agente, qué es un subagente, y qué es el contexto de un modelo. Cada una plantea la pregunta con cuatro opciones y revela la respuesta; en el deck HTML la respuesta aparece recién en el clic siguiente, así que la sala vota primero. Los distractores no son relleno: cada uno es un error de lectura que la clase después usa. En agente, el chat que responde y termina, el programa de pasos fijos y la creencia de que la diferencia es de tamaño de modelo. En subagente, la intuición por defecto de que comparten contexto, que es justo lo que la lámina 2.3 desarma. En contexto, la confusión entre entrenamiento y contexto, y la de contexto con una base donde el agente guarda lo que quiere. Las respuestas están enunciadas con las mismas palabras que las láminas 2.1 y 2.3 para que no queden dos versiones del mismo término dando vueltas, y las tres citan el mismo registro del corpus, que es donde vive la definición. Consecuencia que vale anotar: la definición de agente vuelve a estar en pantalla. Se había cortado con su lámina el 2026-08-26 y desde entonces se dictaba de palabra; ahora aparece como respuesta de la sala, que para esta audiencia funciona mejor que una lámina de definición. La entrada de Open questions sobre el término se actualizó en vez de borrarse: dice que quedó resuelto y conserva el historial, porque las dos fronteras del término siguen viviendo solo en notas. La sección 1 pasa de 6 a 9 láminas y el deck de 42 a 45; renumeradas 1.4-1.6 a 1.7-1.9 y barridas las cuatro referencias cruzadas vivas que apuntaban a ellas, dos de las cuales eran punteros de «la lámina siguiente» que el bloque nuevo habría dejado apuntando a un quiz. El Goal de la sección suma el chequeo de entrada.
  tags: [add-slide, audience, slide-content]
- talk: orquestacion-de-agentes
  date: 2026-09-01
  location: Slide "5. Quiz: qué es un subagente"
  feedback: "Aca esta confuso. Subagentes comparte o no el conteto ?"
  resolution: Era una contradicción real de la lámina, no una duda del presenter, y la introdujo la ronda anterior. La respuesta decía «con contexto propio» y enseguida «hereda el contexto del que lo abrió», que son dos cosas distintas; y el distractor A decía «una copia del agente principal, con el mismo contexto», que quedaba medio verdadero contra esa misma respuesta. Chequeado contra el corpus, hay TRES cosas separadas y la lámina ahora las separa: (1) cada subagente tiene siempre su propia ventana de contexto, no un pedazo de la del padre ni la misma ventana; (2) qué le entra a esa ventana lo decide quien lo abrió, y va desde un encargo de dos líneas hasta todo lo que el padre tenía; (3) pase lo que pase, un subagente no ve el trabajo de su hermano mientras ocurre. La respuesta pasa a «con su propia ventana de contexto» —las mismas palabras de la lámina 2.1— y el cuerpo explica qué quiere decir «propia» en esos dos movimientos, cerrando con que cuánto le pasa el padre es una decisión de diseño y que la sección 2 muestra que ni pasarle todo alcanza. El distractor A se reescribió a «El mismo agente corriendo otra vez, sobre la misma ventana de contexto», que es falso por los dos lados y ya no compite con el matiz. Las notas llevan ahora las tres cosas en orden, con el dato que las ata: la lámina 2.3 dibuja justo el caso más generoso, el subagente con TODO el contexto del que planificó, y el veredicto de Cognition en esa figura sigue siendo que no alcanza, porque el trabajo del hermano no está ahí. Se sumó además el remate de la 2.1, que un subagente devuelve hallazgos destilados y no su historial completo. Ninguna otra lámina afirmaba lo contrario: la 2.1 y la 2.3 ya eran consistentes entre sí y no se tocaron.
  tags: [accuracy, slide-content, too-vague]
- talk: orquestacion-de-agentes
  date: 2026-09-01
  location: Slide "2. Objetivos para hoy"
  feedback: "Movel el quiz antes de «Qué hay que definir para armar una compañía»"
  resolution: El bloque de tres quiz sube a 1.3-1.5 y «Qué hay que definir para armar una compañía» baja a 1.6. La sección 1 queda: la línea que abre, los objetivos, el repaso de agente / subagente / contexto, el mapa de la compañía, qué es orquestar, los tres niveles y el cambio de modelo mental. El orden nuevo además hace más fácil el mapa: con agente, subagente y contexto ya contestados por la sala, las seis decisiones se leen sin tener que definir nada en el camino, y eso es lo que dicen ahora las notas de esa lámina. Cero renumeración de referencias: las dos referencias vivas de la sección apuntan a 1.7 y 1.8, que no se movieron. Barridas las cuatro costuras que sí cambian con el orden: las notas de «Objetivos para hoy» decían que la lámina siguiente aterrizaba la promesa mostrando qué hay que definir, y ahora dicen que lo que sigue es el repaso y recién después el mapa; las notas del mapa decían que llegaba justo después de los objetivos y ahora dicen que llega después del repaso, con la razón; el Goal de la sección 1 y el arco narrativo de la Agenda invierten los dos movimientos. Y una referencia se renumeró: la entrada de Open questions sobre el término agente apuntaba al quiz como lámina 1.4 y ahora apunta a 1.3.
  tags: [move, bad-order, restructure]
- talk: orquestacion-de-agentes
  date: 2026-12-10
  location: Slide "6. Patrones de coordinación"
  feedback: "Es lisde "Patrón supervisor" y "Red adaptativa de agentes" ver de ponerlos en un mismo slide donde se introduzca el comcepto de patrones y mostrar estos dos ejemplos. Tomar las images y pasarlas a SVH. Tal vez se puedan simplifcar y animar."
  resolution: Láminas 2.6 «Patrón supervisor» y 2.7 «Red adaptativa de agentes» fusionadas en la 2.6 «Patrones de coordinación»: una línea define el patrón como el lugar donde vive la orquestación (quién parte el trabajo, quién lo reparte y quién junta los resultados) y los dos ejemplos van como ítems con el cuerpo que ya tenían. Las dos imágenes .webp de Kore.ai se reemplazan por un ASCII propio de dos paneles que Polish pasa a SVG: supervisor a la izquierda (USUARIO con pedido y respuesta por separado, ORQUESTADOR con una sola etiqueta orquestación y sus cuatro capacidades, tres agentes) y red adaptativa a la derecha (seis agentes con la etiqueta cada uno, el grafo parcial de la fuente, inicio y agente actual, USUARIO sin conector). Simplificación: salen las filas Scope & Instructions, Knowledge y Tools; la diferencia que queda a la vista es dónde vive la etiqueta. El ascii-note lleva un brief de animación de ocho momentos (el supervisor despacha en paralelo y sintetiza; en la red la tarea salta 1→4→5→3 con el marcador agente actual). Sources y notas fusionadas sin perder ideas, reescritas solo donde el dibujo nuevo las volvía falsas. Originales archivados verbatim en Cut material. Renumeradas 2.8→2.7 y 2.9→2.8; Goal de la sección 2 a «ocho láminas»; tres notas y cuatro entradas de Open questions barridas, más una nueva por el registro con figuras pendientes de fase 2.
  tags: [merge-incorporation, restructure, visual, compact]
- talk: orquestacion-de-agentes
  date: 2026-12-10
  location: Slide "3. Campos principales de una Task"
  feedback: "Tal vez "En el tablero, una Task se ve así: PAP-1043 · QA pass on new routes · Blocked by 1042. Cada campo de adentro habilita una decisión distinta." en vez de texto crear un SVG que es una especie de mockup up de como se veria una tasks y felchas con la defincion de cada una de esas partes."
  resolution: Cuerpo de 3.3 rehecho como maqueta: la línea del tablero y los seis ítems etiquetados salen y entran una línea de apertura («Cada campo de una Task habilita una decisión distinta.») y un único bloque ascii render-driving con la tarjeta de PAP-1043 abierta (clave y título, Assignee, Status Blocked by 1042, tres casillas de Definition of done, dos líneas de hilo y Runs/Cost) y seis llamadas con flecha (Clave, Asignado, Estado, Definition of done, Hilo, Costo) que llevan las seis definiciones viejas acortadas sin perder ninguna idea. ascii-note estática, sin animation, con el acento solo en Definition of done y los términos del producto declarados en terms. Fuera la directiva format: editorial. Del corpus salen solo clave, título y estado; asignado (Vera, del organigrama de demostración), casillas, hilo y costo (US$ 0,38 en 2 corridas) son valores de maqueta y así lo dicen una línea nueva de Sources y las notas. La línea del tablero que se va del cuerpo baja a notas, la apertura de notas que hablaba de lo que salió del cuerpo ahora habla de lo que la maqueta no muestra, y el Goal de la sección 3 deja de contar «dos figuras».
  tags: [add-visual, visual, rewrite, slide-content]
- talk: orquestacion-de-agentes
  date: 2026-12-10
  location: Slide "1. Qué es Paperclip"
  feedback: "Si es asi, creemos un slide despues de "Qué es Paperclip" de modos de correrlo donde este el bajarlo."
  resolution: Lámina nueva 4.2 «Cómo se corre Paperclip», justo después de «Qué es Paperclip»: un lead que dice de dónde se baja, con el link visible a github.com/paperclipai/paperclip, y cuatro tarjetas en orden (Local, para probar, con `npx paperclipai@latest onboard --yes`, Node.js 24.11+, localhost:3100 y test-drive; Servidor propio, con Postgres propio o Docker Compose en modo authenticated; Paperclip Cloud, oficial, beta por invitación y gratis durante la beta, con link a la lista de espera; Hosting de terceros, PaperclipCloud desde US$21 por mes sin afiliación declarada). Atribución `Paperclip y GitHub, dic-2026` · `paperclipcloud.com, dic-2026`, Sources con los cuatro registros de diciembre más la captura de Atlas, y notas con la recomendación para una clase, la confusión de nombres, lo que protege el self-hosting, la telemetría encendida por defecto y las fuentes de abril y agosto que quedaron viejas. La 4.1 cede el comando de instalación a la nueva y su tarjeta «Cómo llega» deja de decir self-hosted. Sección 4 de 7 a 8 láminas y deck de 44 a 45; renumeradas 4.2-4.7 a 4.3-4.8 y barridas las referencias vivas (Agenda, Goal de la sección 4, Sources y notas de 1.6, notas de 3.2, 3.4, 4.5, 5.3 y 6.2, Open questions). Barrido de consistencia con diciembre en 5.1 (el medidor es de cobro; la telemetría existe) y 5.3 (el FAQ del sitio ya reconoce que los prompts salen). Los bloques s4-2-1 y s4-7-1 pasan a s4-3-1 y s4-8-1 sin cambios de dibujo.
  tags: [add-slide, accuracy, restructure]
