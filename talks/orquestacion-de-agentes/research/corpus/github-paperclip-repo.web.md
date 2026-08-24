---
source_file: github-paperclip-repo
source_type: web-capture
ingested_at: 2026-08-24
---

# Paperclip — GitHub README (NOT A VERBATIM CAPTURE)

> ## ⚠ PROVENANCE WARNING — READ BEFORE CITING
>
> **This record is not derived from a verbatim capture.** GitHub returned **HTTP 403** to the fetcher; `original.html` does not exist and `byte_size` is 0. The `page.md` this record restructures was **written by hand from an assisted reading of the README**, in Spanish, by the person who ran the capture.
>
> The `metadata.yaml` note, verbatim: *"GitHub bloqueó el fetch automático (403). page.md fue redactado a mano desde una lectura asistida del README; original.html NO está disponible. Verificar contra el repo antes de citar textual."*
>
> Consequences for every downstream role:
> - **No quotation in this record is verified.** The English phrases below were *reported* as README quotes but have not been checked against the repository.
> - **Do not put a quoted line from this record on a slide** without re-fetching https://github.com/paperclipai/paperclip (or the mirror https://github.com/agencyenterprise/paperclip-ai) and confirming it.
> - Facts here that are corroborated by other corpus records (heartbeats, budgets, org chart, tickets, MIT licence, self-hosting) are safe to *use as facts*, citing the corroborating record instead. Facts unique to this record (Node/pnpm versions, port numbers, the 96% TypeScript figure, the multi-company isolation claim) are **unverified**.

## Provenance
- Original location: `research/web/github-paperclip-repo/`
- Format: hand-written Markdown reconstruction (no HTML capture); `page.md` is 2.341 bytes
- URL: https://github.com/paperclipai/paperclip · mirror cited in the source: https://github.com/agencyenterprise/paperclip-ai
- Author / source: the Paperclip project README, as read and summarized by the capture operator — **not** the README text itself
- Date of original: not recorded; capture attempted 2026-08-24T16:00:00Z
- HTTP status: **403 (blocked)** · `original.html`: **absent**
- Language: the reconstruction is in Spanish with English fragments presented as README quotes

## Key claims

*(Every item below is a second-hand report. Treat as leads, not as citations.)*

- Paperclip is a **Node.js server with a React UI** for orchestrating teams of AI agents that operate a business.
- The README's central line, as reported: **"If OpenClaw is an employee, Paperclip is the company."** — corroborated independently as a community quote in `paperclip-home.web.md` (Resolver Vicky, @resolvervicky), which strengthens the claim that this phrase exists in the project's own framing.
- **Org chart / hierarchy** — agents carry a role, a title, a reporting line and a job description.
- **Missions and goals** — reported quote: *"Every task traces back to the company mission. Agents know what to do and why."* — this exact sentence also appears as the "Goal Alignment" feature copy on paperclip.ing (`paperclip-home.web.md`), so it is very likely genuine product copy.
- **Tickets and persistent state** — work is ticket-based with a threaded conversation; sessions survive reboot. Reported quote: *"Agents resume the same task context across heartbeats instead of restarting from scratch."*
- **Budgets** — monthly budget per agent. Reported quote: *"When they hit the limit, they stop. No runaway costs."* — identical to the Cost Control feature copy on paperclip.ing.
- **Heartbeats and scheduling** — agents wake on a schedule, review their work, act.
- **Governance / approvals** — the human acts as the board: approves hires, reverses strategy, pauses or terminates agents. Changes are versioned and reversible.
- **Audit trail** — every conversation, decision and tool call is traced immutably.
- **Agent support** — reported as *"Any agent with a heartbeat"*: OpenClaw, Claude, Codex, Cursor, Bash, HTTP endpoints. Reported quote: *"If it can receive a heartbeat, it's hired."* — this phrase also appears verbatim on paperclip.ing.
- **Architecture** — local: a single Node.js process with embedded PostgreSQL and local file storage. Production: point at your own Postgres, deploy anywhere. **Multi-company**: one deployment runs N companies with total data isolation.
- **Installation** — `npx paperclipai onboard --yes`; requirements Node.js 20+, pnpm 9.15+. Manual path: clone, install deps, `pnpm dev` brings the API up at `http://localhost:3100`.
- **Licence** — MIT © 2026 Paperclip. Codebase reported as 96% TypeScript.

## Definitions and terminology

- **"Any agent with a heartbeat"** — the project's stated integration criterion: anything that can receive a wake signal can be an employee.
- **Multi-company deployment** — one instance hosting several isolated companies.
- **Ticket-based work with persistent state** — the mechanism by which an agent resumes a task across heartbeats rather than restarting.

## Evidence and examples

*(No primary evidence exists in this record — the capture failed. What follows is the corroboration map: which second-hand claims are independently supported elsewhere in the corpus, and which stand alone.)*

| Claim reported from the README | Corroborated by | Verdict |
|---|---|---|
| "If OpenClaw is an employee, Paperclip is the company." | `paperclip-home.web.md` — the same sentence appears as a community testimonial (Resolver Vicky, @resolvervicky) | very likely genuine project framing |
| "Every task traces back to the company mission. Agents know what to do and why." | `paperclip-home.web.md` — identical text is the "Goal Alignment" feature copy | very likely genuine product copy |
| "When they hit the limit, they stop. No runaway costs." | `paperclip-home.web.md` — identical text is the "Cost Control" feature copy | very likely genuine product copy |
| "If it can receive a heartbeat, it's hired." | `paperclip-home.web.md` (twice) and `paperclip-bring-your-own-agent.web.md` | very likely genuine product copy |
| Ticket-based work with threaded conversation, persistent across heartbeats | `paperclip-tasks.web.md`, `paperclip-heartbeats.web.md` | corroborated as a product property |
| Org chart with role, title, reporting line, job description | `paperclip-org-chart.web.md` | corroborated |
| Monthly per-agent budgets | `paperclip-budgets.web.md`, `aienterprise-run-company-agents.web.md` | corroborated |
| Governance: human approves hires, reverses strategy, pauses/terminates | `paperclip-governance.web.md`, `paperclip-home.web.md` FAQ | corroborated, but see the scope caveat below |
| Immutable audit trail of conversations, decisions, tool calls | `paperclip-home.web.md`, `paperclip-governance.web.md` | corroborated as a claim (never as a verified property) |
| MIT licence | `paperclip-open-source.web.md`, `aienterprise-run-company-agents.web.md`, `rywalker-paperclip-research.web.md` | corroborated |
| Multi-company deployment with total data isolation | `paperclip-home.web.md` FAQ, `aienterprise-run-company-agents.web.md` | corroborated |
| Node.js 20+ / pnpm 9.15+ requirements | `aienterprise-run-company-agents.web.md` states the same versions | corroborated by one third party |
| `npx paperclipai onboard --yes` | `paperclip-home.web.md` shows the identical command | corroborated |
| API on `http://localhost:3100` via `pnpm dev` | **contradicted**: `paperclip-security.web.md` / `paperclip-open-source.web.md` show `docker compose up` → `http://localhost:3000` | unresolved |
| React UI / Node.js server, 96% TypeScript | nothing | **stands alone, unverified** |
| Agents supported "OpenClaw, Claude, Codex, Cursor, Bash, HTTP endpoints" | `aienterprise-run-company-agents.web.md` lists a compatible but differently-worded adapter set | broadly corroborated, exact list unverified |
| "Changes are versioned and reversible" | `paperclip-governance.web.md` describes versioned plans and approvals binding to a revision | partially corroborated |

**The scope caveat that survives every corroboration**: `aienterprise-run-company-agents.web.md` states that Paperclip's governance "controls hiring, not behavior", and Paperclip's own FAQ (`paperclip-home.web.md`) limits governance to "what your agents can do to modify Paperclip". The README's governance language, as reported here, does not carry that limit — so the reconstruction reads stronger than the product's own documented scope.

## Inconsistencies / open questions

- **The record's core weakness is its provenance, restated once more: nothing here is verbatim.** Any slide quoting it needs a re-fetch first.
- **Port conflict**: this record reports `pnpm dev` serving the API at `http://localhost:3100`; `paperclip-security.web.md` and `paperclip-open-source.web.md` show a terminal transcript with `docker compose up` and "Paperclip running at http://localhost:3000". Two different install paths (pnpm dev vs. docker compose) and two different ports. Unresolved; probably dev-server vs. container, but unverified.
- **Two repository URLs** appear — `paperclipai/paperclip` and a mirror `agencyenterprise/paperclip-ai`. Which is canonical is not established. Every Paperclip page in the corpus links to `github.com/paperclipai/paperclip`.
- The "96% TypeScript" and Node/pnpm version figures come from GitHub's own repository chrome, which the fetcher never saw. Unverified.
- No star count is recorded here, which is fortunate — the corpus's three star figures disagree (see `aienterprise-run-company-agents.web.md`).
- The README's own claims about governance being complete are not qualified here; `aienterprise-run-company-agents.web.md` supplies the important limit — governance gates hiring, not per-heartbeat behavior.

## Images / diagrams

No images. The fetch was blocked before any asset could be retrieved, and the hand-written reconstruction carries none. The companion folder `github-paperclip-repo.web/images/` exists and is empty, which is a valid state.

## Raw / preserved excerpts

The full hand-written `page.md`, preserved verbatim in its original Spanish so that the reconstruction's own hedging is not lost in restatement:

> # Paperclip — README (lectura asistida, no verbatim)
>
> _Source: <https://github.com/paperclipai/paperclip> (espejo: https://github.com/agencyenterprise/paperclip-ai)_
> _ADVERTENCIA: este archivo NO es una captura verbatim. GitHub devolvió 403 al fetcher. El contenido de abajo proviene de una lectura asistida del README. Las frases entre comillas fueron reportadas como citas del README pero deben re-verificarse contra el repo antes de ir a una lámina._
>
> ## Qué es
>
> Servidor Node.js con UI en React para orquestar equipos de agentes AI que operan un negocio.
> Frase central del README: **"If OpenClaw is an employee, Paperclip is the company."**
>
> ## Conceptos centrales
>
> - **Org chart / jerarquía** — los agentes tienen rol, título, línea de reporte y job description.
> - **Missions and goals** — "Every task traces back to the company mission. Agents know what to do and why."
> - **Tickets y estado persistente** — el trabajo es ticket-based con conversación hilada; las sesiones sobreviven al reboot. "Agents resume the same task context across heartbeats instead of restarting from scratch."
> - **Budgets** — presupuesto mensual por agente. "When they hit the limit, they stop. No runaway costs."
> - **Heartbeats y scheduling** — los agentes despiertan en un horario, revisan trabajo y actúan.
> - **Governance / approvals** — el humano actúa como directorio: aprueba contrataciones, revierte estrategia, pausa o termina agentes. Los cambios son versionados y reversibles.
> - **Audit trail** — cada conversación, decisión y tool call queda trazada de forma inmutable.
>
> ## Agentes soportados
>
> "Any agent with a heartbeat": OpenClaw, Claude, Codex, Cursor, Bash, endpoints HTTP.
> "If it can receive a heartbeat, it's hired." La plataforma es agent-agnostic — cada uno trae su propio agente y runtime.
>
> ## Arquitectura
>
> - **Local** — un solo proceso Node.js con PostgreSQL embebido y storage local de archivos.
> - **Producción** — apuntás a tu propio Postgres; deploy donde quieras.
> - **Multi-company** — un deployment corre N compañías con aislamiento total de datos.
>
> ## Instalación
>
> `npx paperclipai onboard --yes` · Requisitos: Node.js 20+, pnpm 9.15+.
> Manual: clonar el repo, instalar deps, `pnpm dev` levanta la API en http://localhost:3100.
>
> ## Licencia
>
> MIT © 2026 Paperclip. Codebase 96% TypeScript.
