# memory.md — ia-para-equipos

**Current step:** 8 — Learnings complete (workflow terminado)
**Topic:** IA para equipos de trabajo — Día 5 del MiM ("Cowork for the Enterprise"): de la automatización personal a la IA compartida a nivel organización.
**Folder:** talks/ia-para-equipos/
**Started:** 2026-08-25

---

## Talk briefing

Clase Día 5 del MiM: "Cowork for the Enterprise" / IA para equipos de trabajo. El salto de la automatización personal a la IA compartida a nivel organización. Arco delineado con el presenter en conversación previa (2026-08-24/25):

1. Recap de la clase anterior: Skills, Conectores, Schedule, Artifacts como piezas ya conquistadas (recap explícito, no re-enseñanza).
2. El problema del equipo: cada uno ya automatizó su trabajo; ¿cómo lo comparte una organización?
3. Conocimiento estático (documentos fijos: manuales, protocolos, instrucciones) vs dinámico (donde se plasma el trabajo y evoluciona) + taxonomía de casos y niveles de adopción del material de junio (`Claude Enterprise/`: dos preguntas — ¿interno/externo? ¿individual/colaborativo? — 4 casos, combinaciones ③+①). El estático está resuelto con lo ya visto (Team Projects y su letra chica); el dinámico es el problema abierto: los conectores existentes (GitHub, Notion, Box, Drive) tienen huecos porque no fueron hechos específicamente para esto. GitHub, Notion y Box se MENCIONAN, no se usan.
4. La forma "github-like" de trabajar como ESTÁNDAR (la herramienta es intercambiable): colaboradores (personas identificadas con permiso de escritura), archivos versionados (ancla: History de Google Docs — revertir, ver versiones sin copias con nombres raros, ver quién cambió qué), compartir conocimiento a través de IAs (el colaborador es la persona + su asistente; la conversación es descartable, el documento versionado persiste).
5. OpuLens como implementación del estándar (conector MCP de Marco, https://opulens.technology): workspace compartido versionado, cross-AI (Claude, ChatGPT o cualquier IA con MCP), firma obligatoria en cada acción, historial recuperable, sin credenciales por persona ni costo. Ventaja de clase: colaboración inmediata de todos sin crear cuentas ni pagar. Demo colaborativa en vivo.
6. Plugins SOLO como concepto en la charla (no en la práctica, porque no se transfieren a ChatGPT): "paquetes de skills y conectores que se comparten para reutilizar un paquete de trabajo".
7. La misión: "Faro es de Atlas" (`missions/Enterprise/mission.md`, ya escrita) — Parte 3 del arco Faro. 2 empleados por grupo (A en Claude, B en ChatGPT; más opcionales), 5 milestones: migración estático/dinámico → colaboradores cross-AI → incidente con reversión (signo de variación invertido, verificable por cálculo (cierre−apertura)/apertura, impacto: el directorio leería que el mercado sube cuando cae) → producción distribuida (Massive, YPF/Vista/Tenaris, consolidación, reporte de actividad) → prueba de sucesión (B continúa el trabajo de A en sesión limpia, solo con el workspace).

Fuera de alcance: Claude Tag; Notion/Box/GitHub en uso; redundancia con clases previas.

Sesión presencial de 3.5 h (viernes 28/8 según README del repo), misión incluida. Material previo: los 3 .md de `Claude Enterprise/` (deck marp de niveles de adopción, escenarios con 5 organizaciones ficticias, ejercitación práctica — junio 2026, a modernizar).

---

## 2026-08-25 — Step 1 (Frame)
- Status: complete
- Asks log:
  - 2026-08-25 — "Nombre de la carpeta: 1. claude-enterprise 2. ia-para-equipos 3. cowork-enterprise" → "2" (ia-para-equipos)
  - 2026-08-25 — "Briefing propuesto desde la conversación previa, ¿ajustes?" → sin ajustes pedidos
- What was decided: carpeta `talks/ia-para-equipos/`; briefing tomado de la conversación de diseño de la clase y la misión (2026-08-24/25).
- Key inputs: estructura de la clase y misión ya delineadas en conversación; misión escrita en `missions/Enterprise/mission.md`.
- Files created/modified: árbol completo de la Talk; memory.md.
- Pending open questions: none

## 2026-08-25 — Step 2 (Collect)
- Status: complete
- Asks log:
  - 2026-08-25 — "¿Cargo las 5 fuentes identificadas y algo más?" → "carga los 5 y busca la documentacion mas actualizada sobre Projects de Claude y Projects de ChatGPT"
- What was decided:
- Key inputs: 6 artículos en research/articles/ (3 .md de Claude Enterprise/, misión Faro es de Atlas, final.md de claude-cowork-part2 como referencia de recap, sección Día 5 del README, guía get_started de OpuLens) + 2 capturas web (docs oficiales de Claude Projects, support.claude.com 2026-07-23, y de ChatGPT Projects, help.openai.com, act. ago 2026).
- Files created/modified: research/articles/ (7 archivos), research/web/claude-projects-docs/, research/web/chatgpt-projects-docs/
- Pending open questions: la doc oficial de Claude Projects (jul 2026) contradice dos claims del material de junio: los proyectos pagos tienen RAG ("Enhanced project knowledge with RAG", hasta 10x) y en Team/Enterprise hay niveles de permiso de colaboración (no "solo el creador edita"). Revalidar la "letra chica" de Team Projects al redactar.

## 2026-08-25 — Step 3 (Corpus)
- Status: complete
- Asks log:
  - 2026-08-25 — "Imágenes pendientes (12 capturas de UI de docs de Projects): ¿procesar ahora / saltear / diferir?" → "1" (diferir; stubs quedan pending)
- What was decided: Phase 1 completa, 9 registros; transcripción de imágenes diferida.
- Key inputs: las 9 fuentes de Step 2.
- Files created/modified: research/corpus/ — 9 registros + carpetas companion; bytes de imágenes copiados a claude-projects-docs.web/images/ (1) y chatgpt-projects-docs.web/images/ (11, .bin renombrados a .webp).
- Pending open questions: hallazgo mayor consolidado en los registros: ChatGPT Projects comparte con niveles edit/chat para TODOS los planes desde oct 2025 (con branching, no co-edición, y archivos como sources sin versionado por documento); Claude Projects con RAG y permisos view/edit en Team/Enterprise. El contraste de la charla debe ser "colaboran, pero sin versionado de work-product, sin firma por acción y dentro de un solo proveedor" — no "no colaboran".

## 2026-08-25 — Step 4 (Draft)
- Status: complete
- Asks log:
  - 2026-08-25 — "class / fecha / modo" → "IA para equipos de trabajo" · "Viernes 28 de agosto de 2026" · modo B
- What was decided: draft completo en modo B; pusheado a pedido del presenter antes del pase del Composer (pendiente).
- Key inputs: corpus (9 registros) + estructura acordada en conversación.
- Files created/modified: draft.md
- Pending open questions: pase del Composer sin correr.

## 2026-08-25 — Step 5 (Review)
- Status: complete
- Asks log:
  - 2026-08-25 — "feedback por chat (misión): skill del pasante" → aplicado (M4 nuevo en misión + lámina 8.2 + corpus)
  - 2026-08-25 — "feedback por chat: comunicación entre IAs, tareas programadas, subagentes, lectura multi-agente" → aplicado (misión: canal en M5, M6 piloto automático, Extra cartelera; draft: sección 6 nueva "El sistema multi-agente", renumeración 7/8)
  - 2026-08-25 — "topología de workspaces para inter-grupos (¿por grupo + cartelera común, o único?)" → pending
  - 2026-08-27 — "feedback por chat: reestructura de la mitad frontal" → aplicado: draft reescrito completo. Nueva estructura: 1 Recap uso personal (escalera + tabla de ejemplos por pieza + plugins repaso + Faro hasta hoy) · 2 Los "qué pasa si" (bucle WhatsApp/Drive, revertir/dispositivos, compartir memoria/skills, cambiar de IA, caso límite con lámina propia) · 3 Lo que hace falta (necesidades destiladas, Projects 2026, tabla grande con fila OpuLens) · 4 La solución superadora (repositorio independiente, qué entra, gramática) · 5 OpuLens (cierre nuevo: "los qué pasa si, resueltos") · 6 multi-agente · 7 misión. Niveles de adopción a Cut material; plugins al recap; misión pasa a sección 7.
- What was decided: (2026-08-27, por chat) el incidente del M3 pasa de saboteador secreto a error honesto de uno de los dos empleados (moraleja blameless); producción con 2 tickers, uno por empleado (YPF/Vista; Tenaris con más empleados); lámina nueva de repaso .md en la sección 4.
- Key inputs: desrobotizar aplicado a mission.md (43/50); 4 rondas de feedback en draft (13+5+4+2 viñetas) todas cerradas y espejadas.
- Files created/modified: missions/Enterprise/mission.md, draft.md, corpus/mission-faro-es-de-atlas.md.md
- Pending open questions: topología inter-grupos; texto de la skill auditar-pulso a precargar; pase del Composer.

## 2026-08-28 — Step 6 (Polish)
- Status: complete
- Asks log:
- What was decided: final.md derivado de draft.md y limpiado.
- Key inputs: 5 bloques ASCII; 2 directivas generate-image.
- Files created/modified: final.md; images/ (5 SVG + 5 PNG + sidecars); images/.critique/ (logs y PNGs de crítica).
- Pending open questions: s1-1-1-escalera-uso-personal quedó unresolved tras 2 iteraciones (defecto menor: el cabezal de la flecha del eje vertical no lee claramente "hacia arriba"; causa probable marker orient=auto sobre chevron pre-rotado; fix sugerido: cabezal como path explícito sin marker). Log en images/.critique/s1-1-1-escalera-uso-personal.md. Los otros 4 bloques clean on first pass (s2-1-1, s4-1-1, s6-1-1, s6-4-1). Las 2 directivas generate-image (s2-5 silla vacía, s4-4 capas de versiones) quedaron sin generar: la sesión no expone capacidad de generación de imágenes; las láminas conservan su texto.

## 2026-08-28 — Step 7 (Render)
- Status: complete
- Asks log:
  - 2026-08-28 — "¿estilo de render?" → "html-strict"
- What was decided: render html-strict.
- Key inputs: final.md (48725 bytes, sha e3ab222a759f…), slide-model.json (36 slides).
- Files created/modified: output/slide-model.json (FILL manual + fix: lámina del bucle reclasificada de content+cards+image con 1 card a content-image con 2 facts, tras fallo de degenerate_enum), output/html/index.html (940KB).
- Pending open questions: la tabla grande (3.3) se modeló como comparison de 7 columnas (el contrato sugiere 2-3): verificar visualmente que no desborde; reveal:together aplicado. Export a PDF pendiente si se pide (chrome headless con reintentos).

## 2026-08-28 — Ronda post-render (feedback por chat, 9 ítems)
- Aplicado sobre draft+final+modelo+deck: barra vacía de la escalera resuelta (fact con contenido); láminas "me quiero cambiar" y "cómo se trabaja adentro" pasadas a icon-list (grilla 2x3 asimétrica); título "Projects: la solución a medias (y cerrada a propósito)..."; tabla con Notion (solo .md, muy limitado) y Drive (versiona a medias según archivo, autoría parcial, muy lento); láminas nuevas "Git y GitHub: la solución de los programadores" + statement "Lo que necesitamos"; canal s6-1-1 re-estilado (tipografía 11.5→22 en flechas, clean); lámina nueva "Arquitecturas multi-agente" (5 diseños, process); "Lo que van a armar es un sistema multi-agente" (futuro) con diagrama s6-5-1 nuevo (tareas programadas dentro de cada dupla, clean 1ª iteración; s6-4-1 viejo movido a _to_delete/); ítem "Empezar simple" en Autonomía. Deck re-renderizado: 39 slides, audits ok.

## 2026-08-28 — Ronda "Equipos aumentados" (feedback por chat)
- Título de la clase: "Equipos aumentados: colegas humanos, colegas artificiales" (elegido entre 4 propuestas; frontmatter + modelo).
- Escenarios de la sección 2 numerados en el título ("Escenario N: ...") para que las referencias de 3.1 cierren.
- Sección 6 renombrada "Sumando múltiples agentes a nuestro equipo" y reordenada en 9 láminas: Repaso .md (movida desde la sección 4) → CLAUDE.md: agentes como carpetas (NUEVA: el archivo es su cerebro, la carpeta su espacio/memoria; highlight "dar de alta un colega artificial es escribirle su CLAUDE.md y darle una carpeta") → Repaso subagentes → Arquitecturas → Los agentes se comunican a través de un medio (NUEVA: principio general; misma computadora = carpeta común; personas distintas = nube: OpuLens u otra de la tabla) → Las IAs se hablan por el workspace → Tareas programadas que hablan con el workspace (renombrada) → Lo que van a armar → Autonomía.
- Pasada narrativa "colegas": tesis reescrita (colega artificial del equipo), highlight en Faro hasta hoy ("el primer colega artificial que contrataron"), Escenario 5 como el colega humano del que todo depende, fact del "punto de encuentro del equipo aumentado" en 4.1, "Faro pasa a ser un colega de Atlas" en 7.1, highlight de cierre en Conclusiones.
- Deck re-renderizado: 41 slides, audits ok.

## 2026-08-28 — Ronda interacción + quizzes + objetivos
- 4 láminas de interacción (1-4 de las 5 propuestas): "¿Cuál usaste esta semana?" (1.9, statement), "Confesionario de versiones" (2.2, 2 cards), "¿De qué depende tu equipo?" (2.7, statement, siembra la prueba de fuego), "¿Qué usa tu equipo hoy?" (3.4, statement post-tabla).
- Ejemplo Talksmith en el repaso de subagentes (fila nueva + notas meta: "el deck que están viendo es el resultado de esa arquitectura").
- "Objetivos de la clase" como primera lámina tras la portada, sin pill (icon-list de 4 objetivos, uno por tramo del arco).
- Quizzes de repaso (template quiz con reveal): ronda de 5 antes de la escalera (chat solo, conectores, habilidades, tareas, Cowork; memoria excluida a pedido; correctas en posiciones variadas), quiz de plugins (puente a 1.11), quiz de formato .md (abre sección 6), quiz de CLAUDE.md, y ronda rápida de 4 sin opciones para subagentes (qué es / cómo se creaba / con quién se comunica / cuánto dura ZZZ, con la nota "los subagentes no se hablan entre sí: esa limitación es la que el workspace supera").
- Deck re-renderizado: 58 slides, audits ok. Los diagramas re-anclados a ids s1-7-1, s6-12-1, s6-14-1 (sin re-render, digests intactos).

## 2026-08-28 — Step 8 (Learnings)
- Status: complete
- Asks log:
  - 2026-08-28 — "¿promover regla de terminología? ¿promover a knowledge-library?" → "no hay aprendizajes, promovelo a knowledge library"
- What was decided: sin promoción de reglas a learnings.md; Talk promovida a la knowledge-library.
- Key inputs: corpus + final.md + imágenes.
- Files created/modified: knowledge-library/equipos-aumentados-y-conocimiento-compartido/ (nuevo, con 2 diagramas), knowledge-library/opulens-workspace-compartido/ (nuevo), knowledge-library/arquitecturas-multiagente-y-autonomia/ (nuevo, con 2 diagramas), mision-faro-el-caso-del-curso/index.md (extendido: Parte 3), plugins-y-extensiones-de-claude/index.md (extendido: lectura de equipo + límite cross-AI). PDF exportado: output/equipos-aumentados.pdf (59 páginas; el export de chrome sigue intermitente, salió al 4º intento).
- Pending open questions: ver # Open questions de final.md (workspace demo, seeding, topología inter-grupos, README del repo desactualizado).

## Nota de merge (2026-08-28)
Hubo una historia paralela: una sesión en la máquina de Paulo (commits del 25/8, "Update teminology" / "ai for teams") corrió Review→Polish→Render sobre el draft temprano de 22 láminas y dejó 2 diagramas propios (`images/s3-1-1-conocimiento-estatico-dinamico.*`, `images/s4-4-1-ias-convergen-conocimiento.*`) y un deck de 29 láminas. Esta línea (58 láminas) la supersede por completo; en el rebase se conservó la nuestra para final.md, memory.md y el deck. Los 2 diagramas de esa corrida quedaron en images/ sin referenciar: candidatos a _to_delete si Marco confirma.
