# memory.md — ia-para-equipos

**Current step:** 7 — Render complete (html-strict) · deck en `output/html/index.html` (29 láminas); a la espera del Paso 8 (Aprendizajes)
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
- What was decided: borrador completo escrito de punta a punta — 7 secciones + Conclusions, 22 láminas, siguiendo el arco del briefing. Thesis y agenda redactadas; frontmatter completo (3.5 h, viernes 28/8, presentadores Paulo Veiga, Marco Sorondo y Claudio Righetti).
- Key inputs: los 9 registros de corpus; los dos hallazgos de contraste Projects (RAG + permisos) a validar en Review.
- Files created/modified: `draft.md` (617 líneas, 22 láminas, 0 bullets de feedback pendientes).
- Pending open questions: cerrar el Paso 4 nunca se registró en la sesión previa; el borrador quedó listo pero sin señal de "listo" del presentador. Validar en Review los dos claims de contraste (Claude Projects con RAG/permisos; ChatGPT Projects con edit/chat desde oct 2025).

## 2026-08-25 — Step 5 (Review)
- Status: in_progress (ronda 1)
- What was decided: el presentador pidió pasar a Review y luego a Polish. Vista HTML en vivo disparada en segundo plano (render html-strict desde draft.md con /usr/bin/python3, que tiene jinja2; el python3 por defecto de homebrew 3.14 no lo tiene).
- Pending open questions: esperar feedback del presentador o señal de "listo" para congelar draft.md y correr Polish.
- What was decided (cierre): el presentador revisó los dos puntos de contraste Projects (3.2 y 3.3) y aprobó ("perfecto"); pidió pasar a Polish. Los dos puntos de contraste ya estaban correctos en el draft (doc oficial de julio incorporada al redactar). draft.md congelado. Vista HTML en vivo (draft) renderizada: `output/html/index.html`, 29 láminas (cover + 7 roadmaps + 21 de contenido).

## 2026-08-25 — Step 6 (Polish)
- Status: complete
- What was decided: `cp draft.md final.md`; 2 diagramas ASCII dibujados a SVG+PNG con crítica ciega; `final.md` limpiado.
- Key inputs: `final.md` (byte-copia de draft.md); 2 fences ascii render-driving (láminas 3.1 y 4.4).
- Diagramas: `s3-1-1-conocimiento-estatico-dinamico` (limpio tras 1 revisión — colisión de labels de rama con las flechas, corregida; aspect ok) y `s4-4-1-ias-convergen-conocimiento` (limpio al primer intento; aspect ok). Ambos SVG estampados con su sha256; PNG deliverables presentes. Refs en final.md reescritas a `.png` (Keynote-safe); 0 refs `.svg`.
- Feedback: rescue-open sin bullets `[open]`; strip_feedback quitó 31 bloques (9 labels de párrafo). 0 campos Presenter feedback en final.md.
- Degradación declarada (no defecto): sin capacidad de generación de imágenes en esta sesión → las 2 directivas `<!-- generate-image -->` (láminas 2.1 y 4.3) quedan SIN cumplir; las láminas conservan su texto; las directivas siguen en draft.md y final.md para una futura corrida con capacidad de imagen.
- Entorno: el pipeline de Polish corre con `/usr/bin/python3` (tiene cairosvg+jinja2; rasterize.py sortea el bloqueo SIP de libcairo cargando el dylib de homebrew por ruta absoluta). El `python3` por defecto (homebrew 3.14) NO tiene esos módulos. Venv de respaldo en `~/.talksmith-venv` (cairosvg+jinja2+pillow, requiere DYLD_FALLBACK_LIBRARY_PATH=/opt/homebrew/lib).
- final.md: 557 líneas, 7 secciones + Conclusions, 22 láminas, 2 refs de imagen que resuelven, sin riesgos setext.
- Files created/modified: `final.md` (creado + limpiado); `images/s3-1-1-*.{svg,png}`, `images/s4-4-1-*.{svg,png}`; `images/.critique/*`.
- Pending open questions: decisión de Render (Paso 7) — estilo o saltear.

## 2026-08-25 — Step 7 (Render)
- Status: complete
- What was decided: el presentador eligió **html-strict** (las opciones pptx no corren acá: sin Cowork).
- Key inputs: `final.md`; `output/slide-model.json` (modelo final, estampado desde final.md).
- Output: `talks/ia-para-equipos/output/html/index.html` (deck Reveal.js autocontenido, 548 KB, **29 láminas** = 7 separadores + 20 de contenido + "¿Preguntas?" + placa de conclusiones). Índice de decks escrito a `talksmith-index.html` (el `index.html` raíz es hecho a mano, sin marcador talksmith → intacto, correcto).
- Crítica visual: 1 pasada de clasificación sobre las 20 láminas de contenido (ciega, en paralelo). 16 confirmadas; 4 ajustadas: "El estándar existe hace décadas" (titular muy largo → layout que entra), "Dos tipos de conocimiento" y "El conocimiento se comparte a través de las IAs" (se colocó el diagrama al lado del contenido), y ajustes de metadata sin cambio visible en Colaboradores / El encargo del jefe / El dinámico sigue abierto / Empaquetar el trabajo de Faro.
- Diferido para revisión (no bloqueante): láminas 5 ("Todo depende de una persona") y 15 ("Versiones") esperan ilustración sin generar (las 2 directivas generate-image) → renderizan solo texto por ahora.
- Nota: ~mitad de las láminas de contenido usan grilla de tarjetas; es inherente al material (secuencias de conjuntos de conceptos rotulados), cada una re-verificada como correcta, no artefacto de default. Variedad visual = edición de contenido en final.md + re-render, si se quiere.
- Files created/modified: `output/html/index.html`, `output/slide-model.json`, `talksmith-index.html`.
- Pending open questions: Paso 8 (Aprendizajes) — decisiones de promoción.
