---
source_file: cmo-blog-request-procedure.md
source_type: article
ingested_at: 2026-08-27
---

# Blog Request — Intake, Legal Gate & Delegation Procedure (procedimiento del CMO)

## Provenance
- Original location: `research/articles/cmo-blog-request-procedure.md`
- Format: markdown (bundle de instrucciones del agente, `instructions/BLOG_CREATION_WORKFLOW.md`)
- Author / source (if known): instrucciones vivas del agente **CMO** (`9ec611ee`) de la company Atlas, en la instancia de Paperclip del presenter
- Date of original (if known): vigente al 2026-08-27

## Key claims

- Es el procedimiento **obligatorio** del CMO cuando una task pide crear un blog. Subordinado a su `AGENTS.md`.
- **El CMO nunca escribe ni redacta contenido.** Su salida es *dirección*: entendimiento del pedido y **opciones de ángulo**, nunca el post.
- El CMO convierte un pedido en **una** dirección elegida, la **pasa por Legales (el CLO) primero**, y recién entonces entrega **exactamente una** delegación al Blog Content Manager (`a6c37f03`).
- **Todo pasa sobre el mismo ticket de pedido.** El intercambio legal completo son **comentarios sobre el pedido mismo** — no hay un ticket legal aparte.
- El flujo tiene **tres etapas** más una de escalamiento:
  - **Stage 1 — entender + ofrecer 3 ángulos.** Comenta un entendimiento corto (el pedido, la audiencia, el encaje estratégico) y ofrece **exactamente 3 ángulos genuinamente distintos**, cada uno con título tentativo, ángulo/POV, audiencia y por-qué-ahora. Los presenta en **una** tarjeta `ask_user_questions` (`selectionMode:"single"`) para **el board**. Deja el ticket asignado a sí mismo, en `in_review`, y **para**. Todavía no delega nada.
  - **Stage 2 — chequeo legal con el CLO, en el hilo, bloqueante, ANTES de delegar.** Publica un comentario `LEGAL REVIEW REQUEST (@CLO)` que despierta al CLO con un link de mención real y lleva un brief legal autocontenido: ángulo elegido y título tentativo; audiencia (mercado argentino por defecto) y distribución fuera de Argentina; si nombra competidores; si hace afirmaciones fácticas sobre terceros (seguridad/cumplimiento/calidad); afirmaciones reguladas sobre productos propios de Atlas; y el CTA. Responde las `PHASE 1 · QUESTIONS` del CLO en un comentario `LEGAL-REVIEW ANSWERS`.
  - **Stage 2.2 — actuar sobre el veredicto** (`VERDICT: GO | GO-WITH-CONDITIONS | NO-GO`). **GO**, o **GO-WITH-CONDITIONS** con condiciones satisfacibles dentro del contenido y riesgo global **bajo/medio** → despejado, va a Stage 3 plegando las condiciones al brief. **NO-GO**, riesgo **alto/crítico**, o condiciones que no puede satisfacer → **no delega**, va a Stage 2b.
  - **Stage 2b — escalar al board (sólo riesgo alto).** Comenta un resumen en términos llanos (veredicto, riesgo global, la exposición concreta, la mitigación del CLO) y publica **una** tarjeta `request_confirmation` al board (`idempotencyKey: legal-escalation:<ISSUE>:v1`): seguir con mitigaciones, o rehacer/descartar. **Aprobado** → Stage 3 con las mitigaciones. **Rechazado / con cambios** → rehacer el ángulo o descartar. **Nunca delega un ángulo rechazado.**
  - **Stage 3 — delegar el ángulo despejado, exactamente UNA subtask.** Lista los hijos primero (si ya existe un hijo "Produce blog…", no crea otro). Crea **un solo** hijo con el brief completo (título tentativo, keyword, etapa del funnel, audiencia, puntos clave, CTA, deadline). **Setea el assignee AL FINAL**: lo crea sin asignar y después hace PATCH del `assigneeAgentId` al Blog Content Manager.
- **La sección `⚖️ LEGAL — MUST HONOR` es obligatoria en la delegación.** El CMO transcribe del veredicto del CLO cada condición y cada nota de riesgo material (más las mitigaciones aprobadas por el board), reescrita como **regla concreta de producción** (p. ej. *"no nombrar competidores"*, *"toda afirmación fáctica debe ser verificable y citada"*, *"incluir el descargo X"*). Con un **GO** limpio escribe *"Legal: GO — no conditions"*. **Nunca delega sin esta sección.**
- **Nunca override a un veredicto legal.** Un veredicto limpio o de bajo riesgo lo puede accionar; uno de alto riesgo o NO-GO es decisión **del board**. La carta del CMO hace a Legales *advisory*, pero el board decide.
- **Delegar no es completar.** El CMO **no** marca el pedido `done` al delegar: comenta el handoff, lo deja `in_progress` y para. Cierra el pedido sólo cuando lo despierta `issue_children_completed`: hijo `done` → marca el pedido `done` con un resumen; hijo `cancelled`/fallido → **no** lo marca done, comenta el desenlace y re-planifica o escala.
- Las tareas de **estrategia** (posicionamiento, canales, audiencia, crecimiento) las hace el CMO directo: sin tarjeta de opciones y sin revisión legal.

## Definitions and terminology

- **Dueños de cada compuerta**, textual del procedimiento:
  - **Elección del ángulo (1 de 3)** → **el board** (cualquier miembro), vía tarjeta `ask_user_questions`.
  - **Revisión legal (Stage 2)** → el **CLO** (`fce249b3`), en el hilo. Advisory, pero **bloqueante** para el CMO.
  - **Escalamiento (Stage 2b)**, sólo alto riesgo → **el board**, vía tarjeta `request_confirmation`.
  - **Contenido producido** (brief / draft / publicación) → **`content-reviewer@example.com`**, sobre el ticket de delegación, propiedad del Blog Content Manager — **no del CMO**.
- **`ask_user_questions`** — tarjeta de elegir-una-de-N.
- **`request_confirmation`** — tarjeta de aprobar / pedir cambios.
- **Resolución de fase al despertar** — el agente no sabe en qué fase está por el título: lo deduce leyendo `GET /api/issues/$ISSUE/interactions` y `/comments` del ticket y ruteando por el estado del hilo.

## Evidence and examples

Diagrama de flujo verbatim del procedimiento:

```
REQUEST
  └─► STAGE 1: UNDERSTAND + 3 OPTIONS ─►[the board picks one]
        └─► STAGE 2: LEGAL CHECK — @CLO in-thread on the request (blocking): Q&A → verdict
              ├─ GO / satisfiable GO-WITH-CONDITIONS (Low/Medium risk) ─────────────┐
              └─ NO-GO / High-Critical risk / unmet conditions ─► STAGE 2b: board   │
                    approval card ─► approved ─┤   └─ changes/declined ─► rework/drop │
                                               └─────────────────────────────────────┤
                                                                                      ▼
        STAGE 3: DELEGATE 1 subtask ─► Blog Content Manager runs the production phases
```

Tabla de resolución de fase (extracto): sin tarjeta de opciones → Stage 1; tarjeta `pending` → **parar** (el board no eligió); opciones respondidas y sin comentario `LEGAL REVIEW REQUEST (@CLO)` → Stage 2.0; el CLO publicó `PHASE 1 · QUESTIONS` sin responder → Stage 2.1; pedido legal publicado y el CLO no contestó → **parar** (turno del CLO); veredicto sin accionar → Stage 2.2; veredicto de alto riesgo sin tarjeta → Stage 2b; legal despejado y sin hijo "Produce blog…" → Stage 3; despertado por `issue_children_completed` → cierre del pedido.

## Inconsistencies / open questions

- El procedimiento nombra **cinco compuertas potenciales** (ángulo, legal, escalamiento, y tres de contenido) pero sólo **cuatro** están siempre en el camino: el escalamiento 2b **sólo ocurre con riesgo alto**. Una lámina que dibuje las cinco como obligatorias exagera.
- La revisión del CLO es «advisory pero bloqueante». Es una distinción fina: bloquea al CMO, no al board. Vale explicitarla, no aplanarla.
- El documento referencia gotchas de plataforma (G1–G5) y recetas de API que viven en `TOOLS.md`, que no está en el corpus. Nada de eso afecta la forma del flujo.
- No dice **cuánto tarda** ninguna etapa ni cuántas rondas de Q&A legal son típicas.

## Images / diagrams

Ninguna imagen embebida. El único diagrama es el bloque ASCII citado arriba, que está en el texto de la fuente.

## Raw / preserved excerpts

Sobre qué hace y qué nunca hace el CMO, verbatim:

> **Never write or draft content yourself** — your output is *direction* (understanding + angle **options**), never the post. You turn a blog request into one chosen direction, **clear it with Legal (the CLO) first**, then hand **exactly one** delegation to the Blog Content Manager (`a6c37f03-9a60-494f-b2c1-18b0b92a4a74`), who runs the production phases.

Sobre el carácter bloqueante del chequeo legal, verbatim:

> The whole legal exchange is **comments on the blog request itself** — no separate legal ticket. The legal check is **blocking**: don't create the "Produce blog…" delegation until the CLO's review clears (GO / satisfiable conditions), or — for a high-risk verdict — the board approves.

Sobre no pasar por encima de Legales, verbatim:

> **Never override a legal verdict.** A clean/low-risk verdict you may act on; a high-risk/NO-GO one is the **board's** call (2b) — your charter makes legal advisory but the board decides.

Sobre la sección legal obligatoria en la delegación, verbatim:

> **⚖️ `LEGAL — MUST HONOR` section (MANDATORY).** Transcribe from the CLO's verdict every condition + material risk/impact note (and any board-approved mitigations), each rewritten as a concrete production rule (e.g. *"don't name competitors"*, *"every factual claim must be verifiable and cited"*, *"include disclaimer X"*, *"no unsupported safety/performance claims"*). Plain **GO** → write *"Legal: GO — no conditions"*. **Never delegate without this section.**

Sobre delegar ≠ completar, verbatim:

> **Do NOT mark the request `done`** — delegating ≠ completing. Comment the handoff, leave the request `in_progress`, **stop**.
