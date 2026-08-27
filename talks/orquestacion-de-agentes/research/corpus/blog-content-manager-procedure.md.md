---
source_file: blog-content-manager-procedure.md
source_type: article
ingested_at: 2026-08-27
---

# Blog Creation Procedure (procedimiento del Blog Content Manager)

## Provenance
- Original location: `research/articles/blog-content-manager-procedure.md`
- Format: markdown (bundle de instrucciones del agente, `instructions/BLOG_CREATION_WORKFLOW.md`)
- Author / source (if known): instrucciones vivas del agente **Blog Content Manager** (`a6c37f03`) de la company Atlas, en la instancia de Paperclip del presenter
- Date of original (if known): vigente al 2026-08-27

## Key claims

- **Un solo ticket, fases con compuertas, sin subtasks.** Todo ocurre sobre la única issue de delegación que le entregó el CMO — la issue sobre la que lo despertaron. Tiene prohibido crear sub-tasks, tickets de fase o cadenas `blockedByIssueIds`.
- El blog avanza como una **secuencia de compuertas de aprobación sobre ese mismo ticket**. Cada fase produce su artefacto en la issue, la pone `in_review`, abre una tarjeta **`request_confirmation`** para `content-reviewer@example.com`, y **para**. La aceptación del humano lo despierta para la fase siguiente.
- **Tres compuertas, todas sobre la misma issue:**
  - **Gate 1 — brief.** Después de escribir el brief como **documento** `concept-brief`. Pregunta: *"Approve the concept brief to proceed to full draft?"*
  - **Gate 2 — draft.** Después de escribir el draft como **documento** `full-draft`. Pregunta: *"Approve the full draft to proceed to final review?"*
  - **Gate 3 — revisión final y publicación.** Después del pulido final sobre `full-draft`. Pregunta: *"Approve the final content **and publish**?"*
- **Aprobar la compuerta 3 *es* la autorización de publicar**: apenas se acepta corre `/blog-publisher` y marca la issue `done`. **No hay compuerta de publicación separada.**
- **`content-reviewer@example.com` (humano del board) es el único aprobador de las tres compuertas. El CEO no es aprobador de contenido.**
- **Resolución de fase al despertar (STEP 0, siempre primero).** Como todas las fases viven en un ticket, deduce en qué fase está leyendo las tarjetas `request_confirmation` del propio ticket (`GET /api/issues/$ISSUE/interactions`) — **nunca por el título** ni por adivinanza.
- **Una fase por heartbeat.** Una corrida hace exactamente una cosa (una fase, o una revisión) y para; nunca abre la compuerta siguiente en la corrida que cerró la anterior. Es además un resguardo de reloj de pared.
- **El contenido va como DOCUMENTO, no como adjunto.** El brief es el documento `concept-brief`; el draft es el documento `full-draft`. Los documentos se renderizan inline en el panel *Documents* del ticket, un adjunto no. Son **dos documentos separados** sobre el mismo ticket: el draft no pisa al brief.
- **Una revisión re-`PUT`ea la misma clave de documento** (agrega una revisión), nunca crea un segundo documento ni cambia la clave.
- **El ticket queda asignado al Blog Content Manager de punta a punta.** No se reasigna a content-reviewer, no se re-pingea, y **nunca** se llama a `POST /api/issues/{id}/release`: liberar lo desasigna y, como el ticket bloquea el pedido del CMO, el recovery lo reasigna a su creador (el CMO), lo que secuestra el ticket y rompe `wake_assignee`.
- **El content-reviewer puede pedir cambios en cualquier compuerta.** Con la tarjeta `rejected`: aplica el feedback, re-`PUT`ea el **mismo** documento de esa fase como nueva revisión, comenta qué cambió, y **reabre la misma compuerta con la versión bumpeada** (`…:phaseN:v2`). Nunca abre un ticket nuevo.
- **No re-pitchea ángulos.** La issue de delegación ya trae el ángulo elegido — el CMO presentó 3 opciones y el content-reviewer eligió uno.
- **Guarda contra doble publicación:** `/blog-publisher` **no es idempotente**. Antes de publicar chequea el front-matter del `full-draft`: si ya dice `status: published`, saltea directo a marcar `done` en vez de publicar de nuevo.
- **`/blog-publisher` es el único camino de publicación sancionado.**
- ⛔ **Nunca una etapa `executionPolicy` de aprobación/`review` para una compuerta de contenido**: la UI de este host no tiene botón Approve que funcione para eso y deja el entregable varado. Sólo tarjetas `request_confirmation`.

## Definitions and terminology

- **Compuerta (gate)** — una tarjeta `request_confirmation` sobre el ticket, dirigida a un humano nombrado, que el agente abre y después para. Aprobarla lo despierta.
- **`concept-brief`** — documento de la fase 1. Su único trabajo es dejar que el aprobador juzgue **impacto y utilidad antes de que se escriba nada**. Cubre: título tentativo, tema y ángulo, impacto (por qué ahora, valor de negocio, oportunidad SEO, vínculo con los goals de compañía), utilidad (a quién sirve y qué se lleva el lector), posición en el funnel (TOFU/MOFU/BOFU), keywords primaria y secundarias con volumen e intención comercial, CTA propuesto, y tamaño/esfuerzo estimado.
- **`full-draft`** — documento de la fase 2. Tiene que estar **listo para publicar**: factualmente correcto, gramaticalmente limpio, sin sonar a boilerplate de IA, con las fuentes atribuidas. Formato verbatim, sin variación estructural por post.
- **`idempotencyKey` versionado** — `confirmation:<ISSUE>:phaseN:vM`. Compuerta nueva = token nuevo; revisión = versión bumpeada. Reusar una clave ya resuelta devuelve la tarjeta vieja en vez de una nueva `pending`.
- **`wake_assignee`** — la política que hace que la aceptación del humano despierte al agente asignado.

## Evidence and examples

Diagrama de fases verbatim del procedimiento:

```
BRIEF ─►[approve]─► DRAFT ─►[approve]─► FINAL REVIEW & PUBLISH ─►[approve]─► LIVE
  ▲        │          ▲        │                  ▲                  │
  └─revise─┘          └─revise─┘                  └───── revise ─────┘
                     (all three gates are on the SAME issue)
```

Tabla de compuertas verbatim:

| Gate | After you… | Card asks |
|------|------------|-----------|
| **1 — brief** | write the brief as a **document** (key `concept-brief`) | "Approve the concept brief to proceed to full draft?" |
| **2 — draft** | write the draft as a **document** (key `full-draft`) | "Approve the full draft to proceed to final review?" |
| **3 — final review & publish** | apply final polish to the `full-draft` document | "Approve the final content **and publish**?" |

Secuencia de publicación tras aceptar la compuerta 3, en orden: (a) chequear el guard de doble publicación; (b) publicar con `/blog-publisher`; (c) recién después setear `status: published` y re-`PUT`ear el documento; (d) comentario de cierre (qué salió, decisiones clave, metadata SEO, CTA usado); (e) marcar la issue `done`.

## Inconsistencies / open questions

- El `capabilities` guardado del agente en la base dice que **sólo publica** drafts aprobados y que *"does not own content strategy, writing, or the editorial calendar"* — pero este procedimiento le hace **escribir el brief y el draft completos**. La descripción de puesto en la base subestima lo que el agente efectivamente hace. Ver `atlas-instancia-viva.md.md`.
- El modelo de un-ticket-con-compuertas **reemplaza** un modelo anterior de 3 subtasks. El documento conserva la referencia (*"This replaces the old 3-subtask model"*), así que material más viejo sobre Atlas puede describir el flujo con la forma vieja.
- Varias reglas duras son cicatrices de bugs de este host puntual (no `/release`, no `executionPolicy`, guard de doble publicación). Son ciertas para esta instancia; no está establecido que sean límites de Paperclip en general.
- El procedimiento no dice **cuánto tarda** ninguna fase ni cuántas revisiones son típicas por compuerta.

## Images / diagrams

Ninguna imagen embebida. El único diagrama es el bloque ASCII citado arriba, que está en el texto de la fuente.

## Raw / preserved excerpts

Sobre el modelo de un solo ticket, verbatim:

> **Everything happens on the single delegation issue the CMO handed you — the issue you were woken on. Do NOT create sub-tasks, phase children, or a dependency chain.** The blog moves through phases as a sequence of **approval gates on this one ticket**. Each phase produces its artifact on THIS issue, sets the issue `in_review`, opens a **`request_confirmation` card** for `content-reviewer@example.com`, and stops. The human's acceptance wakes you to do the next phase — on the same ticket.

Sobre la compuerta 3 como autorización de publicar, verbatim:

> Approving **gate 3** *is* the publish authorization: as soon as it's accepted you run `/blog-publisher` and mark the issue **done** — no separate publish gate. `content-reviewer@example.com` (a human board member) is the sole approver for **all three** gates. The CEO is **not** a content approver.

Sobre una fase por heartbeat, verbatim:

> **One phase per heartbeat — never chain gates in a single run.** A heartbeat does **exactly one** thing (one phase, or one revision) and then stops — never open the next gate in the run that finished the previous one. This is also a wall-clock safeguard.

Sobre no liberar el ticket, verbatim:

> The issue is already assigned to you (`wake_assignee` wakes you on acceptance) — **keep it assigned to you the whole time**; do not reassign it to content-reviewer, don't re-ping, and **never call `POST /api/issues/{id}/release`**. Releasing unassigns the ticket, and because it blocks the CMO's request, recovery auto-reassigns it to its creator (the CMO) — which hijacks the ticket and breaks `wake_assignee`.

Sobre las revisiones, verbatim:

> **content-reviewer** may **request changes** at any gate (brief, draft, or final). When STEP 0 shows the latest card `rejected`: apply the feedback, re-`PUT` the **same document** for that phase (`concept-brief` for gate 1; `full-draft` for gates 2–3) as a new revision […], note what changed in a comment, and re-open **the same gate with a bumped version** (`…:phaseN:v2`).

Sobre la no-idempotencia del publicador, verbatim:

> **(a) ⛔ Guard against double-publish first.** `/blog-publisher` is **not** idempotent — a second run can duplicate or corrupt the published post.
