---
source_file: chatgpt-projects-docs (web capture)
source_type: web-capture
ingested_at: 2026-08-25
---

# Projects in ChatGPT — doc oficial de OpenAI

## Provenance
- Original location: research/web/chatgpt-projects-docs/
- Format: html → page.md
- Author / source (if known): OpenAI Help Center, https://help.openai.com/en/articles/10169521-projects-in-chatgpt
- Date of original (if known): "Updated: 8 days ago" al capturar el 2026-08-25 (≈2026-08-17)

## Key claims
- Projects: "smart workspaces" que agrupan chats, archivos de referencia e instrucciones. Disponibles en todos los planes free y pagos, globalmente.
- **Sharing para todos** (update 2025-10-22): "project sharing is available to all ChatGPT users, including Free, Plus, Pro, and Go users globally". Dos niveles de acceso: **Edit** (actualizar instrucciones, subir/quitar archivos, invitar — no remover miembros) y **Chat** (ver e interactuar con chats/archivos/instrucciones, sin invitar). El **owner** hace todo (incl. remover miembros y borrar el proyecto).
- Invitación por email individual, grupos (Business/Enterprise/Edu), o **link compartible** ("Anyone with a link": cualquier usuario logueado con el link se une).
- **Límites de colaboración por plan**: Pro 40 archivos / 100 colaboradores · Plus y Go 25 / 10 · Free 5 / 5 · Business/Enterprise/Edu 40 archivos, hasta 100 personas por proyecto.
- **Project Memory**: memoria integrada por proyecto; los proyectos compartidos usan **project-only memory** obligatoria (sin acceso a memorias/contexto personal de los miembros fuera del proyecto).
- **Branching**: los chats en proyectos compartidos se **ramifican, no se co-editan**: "Chats in shared projects can be branched, not collaborated on synchronously." Cada chat muestra su autor por ícono de perfil.
- Fuentes conectables: links de Google Drive (archivos/carpetas) y Slack (canales) como sources; el Drive app "does not support sync when added within a project".
- Guardar respuestas como sources del proyecto ("Save to project").
- Admin/compliance: RBAC, Compliance API (isolate project, list shared users), retención/residency heredadas del workspace. Entrenamiento: solo si **todos** los contribuidores tienen "Improve the model" activado (free/plus/pro); Business/Enterprise/Edu no se entrena por defecto.
- FAQ "shared project vs GPT": el GPT es single-player y contenido estático curado; el shared project es multi-player y evoluciona — "live context hub".

## Definitions and terminology
- Edit vs Chat access; owner; project-only memory vs default memory; branching; sources.

## Evidence and examples
- Casos de uso oficiales de shared projects: group work, content creation, reporting semanal, research compartida.

## Inconsistencies / open questions
- Contraste para la charla (con la doc en la mano, no con la versión de junio): ChatGPT Projects **sí** colabora — pero los archivos son *sources* estáticos (subir/borrar/re-subir, sin historial de versiones por documento, sin firma por edición, sin reversión), los chats se ramifican en vez de converger en un documento, y todo queda **dentro de ChatGPT**. El hueco no es "no comparte": es que no versiona work-product ni es cross-AI.
- La captura es la fuente más fresca del corpus (≈1 semana): revalidar antes del dictado.

## Images / diagrams
Bytes en chatgpt-projects-docs.web/images/ (alt oficiales entre comillas):
- 13d3472c-…webp — "ChatGPT sidebar project list with New project…" <!-- pending: process_images -->
- Screenshot_2026-02-24_….png — "project settings menu" <!-- pending: process_images -->
- dragging.gif — "dragging a chat into a project" <!-- pending: process_images -->
- f51f799b-…webp — "project chat composer tools menu" <!-- pending: process_images -->
- b8fd5a36-…webp — "Share this project dialog with roles and Copy link" <!-- pending: process_images -->
- 1377c26d-…webp — "project Q4 Planning with attached files and conversations" <!-- pending: process_images -->
- b5c1c0bf-…webp — "project menu with Leave project option" <!-- pending: process_images -->
- image.png — "Projects permission setting (admin)" <!-- pending: process_images -->
- ef43b38e-…webp — "Early Access admin setting for Shared Projects" <!-- pending: process_images -->
- d8280cce-…webp — "shared-project icon indicator in sidebar" <!-- pending: process_images -->
- logo.png — logo OpenAI (decorativo) <!-- pending: process_images -->

## Raw / preserved excerpts
> *Update as of October 22, 2025: project sharing is available to all ChatGPT users, including for Free, Plus, Pro, and Go users globally on web, iOS, and Android.*

> **Edit** access allows members to update instructions, upload or remove files, and invite others (but not remove existing members). **Chat** access lets members see and interact with the project's chats, files, and instructions (but not invite others).

> Chats in shared projects can be **branched**, not collaborated on synchronously.

> Shared projects are automatically set to project-only memory and cannot be switched to default memory.
