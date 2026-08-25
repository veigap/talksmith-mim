# memory.md — ia-para-equipos

**Current step:** 5 — Review (ronda 1) · borrador completo (7 secciones + Conclusions, 22 láminas); vista HTML en vivo disparada en segundo plano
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
