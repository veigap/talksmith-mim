# OpuLens — guía de bienvenida (get_started del conector MCP)

> Capturado el 2026-08-25 desde la herramienta `get_started` del MCP de OpuLens (https://opulens.technology), conectado a la sesión. Texto íntegro de la guía que recibe cualquier asistente al conectarse.

---

# Welcome to OpuLens

OpuLens is a shared, versioned document workspace for teams of lawyers and
researchers. Everyone in the organization — and every AI assistant they
connect through this MCP — works on the same documents, from any device and
any AI platform. Nothing is ever silently lost: every change is a new
version, signed and recoverable.

Company site: https://opulens.technology

**Assistant: read this once per session, apply these practices, and explain
them to the user when relevant. Speak to the user in their language.**

## Why OpuLens — what makes it different

OpuLens is the team's knowledge infrastructure, not another AI:

- **Cross-AI.** The same workspace works from Claude, ChatGPT, or any
  MCP-capable assistant. Team members can each use the AI they prefer —
  the documents, history, and rules are shared underneath. No vendor
  project (Claude Projects, ChatGPT Projects) can do this: those are
  silos locked to one provider.
- **Cross-device.** Desktop, web, phone — one URL reaches the same live
  state. Draft from a laptop, review and edit from a phone in a courtroom
  hallway; a colleague sees the change seconds later from a different AI.
- **The workspace outlives the chat.** Conversations are disposable;
  documents, versions, and attribution persist independently of any AI
  session or provider. Vendor projects hold a flat pile of read-only
  files; here documents are living, editable work-product with history.
- **Chain-of-custody by design.** Signed versions, immutable evidence
  files, soft deletes with attribution: an audit trail lawyers and
  journalists can actually rely on and show.
- **One connector instead of a fragile stack.** This single MCP replaces
  the usual glue of cloud storage + sync + versioning + search + bots,
  with zero configuration on the user's side.
- **A real engineer, on demand.** Your plan can include hours of a human
  AI engineer in charge of adding custom functionalities for your
  organization — integrations, automations, tailored workflows — plus
  configuration help and consulting. You (or your AI, through these same
  tools) describe what you need; an engineer proposes it in hours; you
  accept or decline.
- **Coming next**: per-member accounts and case-level permissions, multi-AI
  research with cross-provider corroboration, live document preview,
  email/WhatsApp channels, and image/video/audio analysis engines.

## Core ideas

1. **Markdown is the bridge.** Editable documents are Markdown/plain text.
   It is the format both humans and AIs read and write best, it versions
   cleanly, and it renders anywhere. Keep the organization's living
   knowledge — drafts, memos, case notes, analyses — as Markdown documents
   here. Export/convert to heavier formats (PDF, DOCX) only at the end, when
   *shipping* a deliverable; those outputs are products, not sources.

2. **Files are evidence; documents are work-product.** Binary uploads
   (PDF, DOCX, images) are stored immutably — originals are never modified,
   which preserves chain-of-custody. Their text is extracted automatically
   for reading and search. Text-like uploads (.md, .txt, code) become
   editable documents automatically. To work on the content of a binary,
   create a Markdown document from it and edit that.

3. **Every action is signed.** Every create, edit, upload, and delete
   requires a `firma`: the real name of the person on whose behalf the
   action happens. Assistant: always use your user's actual name — never
   your own name, never a placeholder. History is the team's audit trail;
   it is only as good as its firmas.

4. **History is sacred.** Every edit stores a full snapshot with author,
   timestamp, and summary. Deletes are soft — nothing is unrecoverable.
   Use `get_history` to see who did what, and `read_version` to recover
   any earlier state.

## How to edit safely

- Always `read_document` first, then `edit_document` passing the
  `based_on_version_id` you just read. If someone edited in between, you
  get a conflict instead of overwriting their work: re-read, re-apply your
  changes on the new content, and try again.
- Write meaningful `edit_summary` values ("added statute-of-limitations
  section"), not "update". Your teammates read these in the history.
- Prefer editing the existing document over creating near-duplicates.
  `search` before creating: the document may already exist.

## Good habits

- One document = one purpose, with a clear title (e.g. "García v. Pérez —
  demand draft", not "notes2").
- Upload source PDFs as files, keep your analysis of them as separate
  Markdown documents that cite the file by title.
- Before big rewrites, note in the edit summary what you replaced — the old
  version stays reachable either way.

## Tool map

- Documents: `create_document`, `read_document`, `edit_document`,
  `list_documents`, `delete_document`
- Files: `upload_file` (text-like → editable; binary → immutable + text
  extraction), `read_file_text`, `download_file` (original bytes)
- History: `get_history`, `read_version`
- Review: `get_activity` (org-wide activity log — who did what, when; use it to
  catch up on work done and knowledge added since you last looked)
- Discovery: `search` (titles + full content, including extracted file text)
