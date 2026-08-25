---
source_file: opulens-get-started.md
source_type: article
ingested_at: 2026-08-25
---

# OpuLens — guía de bienvenida del conector MCP (get_started)

## Provenance
- Original location: research/articles/opulens-get-started.md
- Format: markdown (captura íntegra de la herramienta `get_started` del MCP, 2026-08-25)
- Author / source (if known): OpuLens (https://opulens.technology) — producto de Marco
- Date of original (if known): 2026-08-25 (estado vigente del conector)

## Key claims
- OpuLens es "a shared, versioned document workspace for teams" — todos en la organización, y **toda IA que conecten por este MCP**, trabajan sobre los mismos documentos, desde cualquier dispositivo y cualquier plataforma de IA. "Nothing is ever silently lost: every change is a new version, signed and recoverable."
- Es "the team's knowledge infrastructure, not another AI". Diferenciales:
  - **Cross-AI**: mismo workspace desde Claude, ChatGPT o cualquier asistente MCP. "No vendor project (Claude Projects, ChatGPT Projects) can do this: those are silos locked to one provider."
  - **Cross-device**: una URL, mismo estado vivo desde desktop/web/teléfono.
  - **El workspace sobrevive al chat**: "Conversations are disposable; documents, versions, and attribution persist". Los vendor projects tienen "a flat pile of read-only files"; acá los documentos son "living, editable work-product with history".
  - **Chain-of-custody by design**: versiones firmadas, archivos de evidencia inmutables, soft deletes con atribución.
  - **Un conector en vez de un stack frágil**: reemplaza cloud storage + sync + versionado + búsqueda + bots, sin configuración del usuario.
  - **Ingeniero humano a demanda** en el plan: funcionalidades a medida propuestas en horas.
- **Core ideas**: (1) Markdown es el puente — el conocimiento vivo en `.md`, PDF/DOCX solo como productos de salida al final; (2) archivos = evidencia (inmutables, texto extraído), documentos = work-product (editables); (3) **toda acción exige `firma`** — nombre real de la persona, nunca el de la IA; (4) la historia es sagrada — snapshot completo con autor, timestamp y resumen; borrados blandos; `get_history` y `read_version`.
- **Edición segura**: `read_document` primero, `edit_document` con `based_on_version_id`; si alguien editó en el medio, conflicto en vez de pisada — releer y reaplicar. `edit_summary` con contenido real, no "update".
- Herramientas: documentos (create/read/edit/list/delete), archivos (upload/read_file_text/download), historia (get_history/read_version), `get_activity` (log org-wide: quién hizo qué, cuándo), `search` (títulos + contenido completo).

## Definitions and terminology
- **firma** — nombre real de la persona en cuyo nombre ocurre cada acción; el historial "is only as good as its firmas".
- **Files vs documents** — evidencia inmutable vs work-product editable.

## Evidence and examples
- El flujo read → edit(based_on_version_id) → conflicto → re-read es exactamente la mecánica que la misión M2/M3 ejercita ("leé antes de editar").
- `get_activity` respalda el "reporte de actividad" del M4 de la misión.

## Inconsistencies / open questions
- La guía se posiciona para "lawyers and researchers"; la clase la usa para un equipo de análisis de mercado (Atlas) — el framing genérico de "equipos que trabajan sobre documentos" aplica sin cambios.
- Roadmap ("coming next": cuentas por miembro, permisos por caso, corroboración multi-IA, preview, canales email/WhatsApp) — mencionar solo si preguntan.
- Ventaja logística para la clase (dicha por Marco, coherente con la guía): colaboración inmediata sin credenciales por alumno y sin pagar.

## Images / diagrams
(ninguna)

## Raw / preserved excerpts
> **Cross-AI.** The same workspace works from Claude, ChatGPT, or any MCP-capable assistant. Team members can each use the AI they prefer — the documents, history, and rules are shared underneath. No vendor project (Claude Projects, ChatGPT Projects) can do this: those are silos locked to one provider.

> **The workspace outlives the chat.** Conversations are disposable; documents, versions, and attribution persist independently of any AI session or provider.

> **Every action is signed.** Every create, edit, upload, and delete requires a `firma`: the real name of the person on whose behalf the action happens. [...] History is the team's audit trail; it is only as good as its firmas.

> **History is sacred.** Every edit stores a full snapshot with author, timestamp, and summary. Deletes are soft — nothing is unrecoverable.
