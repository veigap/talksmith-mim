---
source_file: paperclip-open-source-2026-12
source_type: web-capture
ingested_at: 2026-12-10
---

# Paperclip — Open Source, December 2026 re-capture ("Open-source, self-hosted AI agent management")

## Provenance
- Original location: `research/web/paperclip-open-source-2026-12/`
- Format: web capture (`page.md` from `original.html`, 208.354 bytes; 8 unique assets). `page.md` is 21.437 characters with headings; no fallback to `original.html` was needed.
- URL: https://paperclip.ing/product/open-source/
- Page title: "Open-Source, Self-Hosted AI Agent Platform | Paperclip AI"
- Author / source: Paperclip (vendor's own product page — Paperclip Labs, Inc per the README licence line).
- Date of original: fetched 2026-12-10T13:22:14Z (HTTP 200). The page dates its own figures "checked Nov 2026" (stars) and "Checked against public repositories and docs on November 23, 2026" (comparison table).
- **Supersedes in time** `paperclip-open-source.web.md` (same URL, captured 2026-08-24). The page has been rewritten: the old "Your company. Your servers. Your keys." copy, the `docker compose up` → `:3000` terminal and the "no waitlist" line are gone. Both records are kept; cite this one for the current state of the product.
- **Vendor marketing.** Star counts and "works with any agent" are the vendor's claims.

## Key claims

- **Positioning**: "Paperclip is an MIT-licensed, self-hosted control plane for AI agent teams. Install it on Node.js 24.11+ with one command, keep task records and encrypted secrets on your own server, and orchestrate Claude Code, Codex, Gemini CLI, OpenCode, Cursor and Hermes under one shared org chart."
- **Install requirement: Node.js 24.11 or newer.** Stated five times on the page (hero, stat strip, install section, comparison table, closing CTA).
- **Three install modes** (section "Install locally, test-drive or deploy with Docker"):
  1. **Quickstart** — `npx paperclipai@latest onboard --yes`. "The default install starts a single Node process with an embedded PostgreSQL database and local storage under `~/.paperclip`, bound to `127.0.0.1` in `local_trusted` mode at `http://localhost:3100` with no Paperclip account required."
  2. **Temporary trial** — `npx paperclipai test-drive` "runs an isolated foreground instance with a CEO agent."
  3. **Production / containers** — "set `DATABASE_URL` to your own PostgreSQL or deploy with Docker using Compose."
- **Managed hosting exists only as a beta**: "If you prefer managed hosting, Paperclip Cloud is an invite-only beta with a waitlist." FAQ: "Paperclip Cloud is currently an invitation-only hosted beta, free during the beta, with a public waitlist." The waitlist is linked at `/waitlist/` (captured as `paperclip-cloud-waitlist-2026-12.web.md`).
- **Nothing is paywalled behind Cloud or an enterprise tier**: "Everything required to run multi-player teams, private tasks, review stages, connectors and budgets is already available today in the MIT-licensed self-hosted release." And: multi-user `authenticated` mode, roles, private projects, approval stages, per-action connector rules and hard-stop budgets "all ship free under the MIT license."
- **What stays vs. what leaves (the page now says this plainly)**: "Self-hosting keeps your company record, tasks, threads, approvals, documents, and encrypted secrets in your own database and file storage. **Paperclip does not run the model loop itself.** Each agent runtime … sends prompts, read files, and tool results to the model provider you configured, and connectors call the external apps you attach."
- FAQ "Does self-hosting Paperclip keep all prompts and code inside my network?" — answered **"No."**
- **Telemetry is on by default**: "Anonymous usage telemetry is enabled by default and collects no prompts, issue text, file paths, or secrets. Turn it off with `DO_NOT_TRACK=1` or `PAPERCLIP_TELEMETRY_DISABLED=1`."
- **Two operating modes**: `local_trusted` (single trusted machine, `127.0.0.1`, `http://localhost:3100`) and `authenticated` (with `--bind lan` or `--bind tailnet`; "place HTTPS in front before exposing the server to the public internet").
- **Self-hosting = operational ownership**: "back up your PostgreSQL database, stored files, and secrets master key, and upgrade when you choose."
- **No native app**: "responsive installable web UI, with no native desktop or mobile app today (a Desktop App is on the roadmap)."
- **Governance from one control plane**: four human roles (**Owner**, **Admin**, **Operator**, **Viewer**); private projects and tasks; one approval queue and audit log; per-action **Off / Ask first / Allowed** rules across "46 catalog connectors and MCP servers"; "Active actions on a new connection start as **Allowed**… while newly discovered actions stay quarantined."
- **Budgets**: "company, agent, and project caps warn at 80% and pause at 100% of recorded spend (in-flight runs can overshoot)."
- **Category claim**: "Most open-source AI agent tools are frameworks for writing custom agent code in Python or TypeScript. Paperclip is an open-source multi-agent control plane that coordinates the coding and work agents your team already runs." Pick a framework (LangGraph, CrewAI, Mastra) "when you want to write custom agent execution logic"; pick Paperclip "when your team wants one open-source control plane to assign tasks, enforce budgets, and approve work across existing agents."
- **Community figures**: "116k+ stars on GitHub (checked Nov 2026), 2,700+ merged PRs."
- **New pull-quote** (replaces the August one): "The honest answer to 'where does our data go' is a list, not a slogan: the company record stays on your server, and whatever an agent reads goes with its model calls to the provider you chose. Open source is how you verify that list yourself."

## Definitions and terminology

- **`local_trusted` mode** — default deployment mode; single trusted local machine bound to `127.0.0.1`, no login.
- **`authenticated` mode** — multi-user mode for team/network access; enabled with `--bind lan` or `--bind tailnet`, HTTPS in front for public exposure.
- **`onboard`** — the one-command installer (`npx paperclipai@latest onboard --yes`).
- **`test-drive`** — a temporary, isolated, foreground instance pre-initialized with a CEO agent.
- **`DATABASE_URL`** — env var pointing Paperclip at an external PostgreSQL instead of the embedded one.
- **Embedded PostgreSQL** — the default local database; data under `~/.paperclip`.
- **Paperclip Cloud** — the vendor's own managed hosting; invite-only, free during beta, waitlist.
- **Control plane vs. framework** — the page's central distinction: frameworks build agent loops in code; a control plane coordinates existing agents (tasks, budgets, approvals, org chart).
- **Execution Policy** — review and approval stages applied to work.
- **Off / Ask first / Allowed** — per-action rule states for connector and MCP tool calls; new actions are quarantined.
- **Isolated Workspaces** — opt-in isolated execution for coding agents.
- **Adapters** (FAQ list): Claude Code, Codex, Gemini CLI, Grok Build, Kimi Code, Hermes, Hermes Gateway, OpenCode, Pi, Cursor, Cursor Cloud, OpenClaw Gateway, Process and HTTP, plus external adapter packages.

## Evidence and examples

**Terminal shown on the page (replaces the August `docker compose up` terminal):**

```
$ node --version
v24.11.0
$ npx paperclipai onboard --yes
✓ Paperclip running at http://localhost:3100
→ Hire your first agent to get started
```

Note the hero command uses `paperclipai@latest`; the terminal illustration omits `@latest`.

**Stat strip**: "MIT license — open source, self-host with no Paperclip account" · "Node.js 24.11+ — one-command install, embedded Postgres or Docker" · "116k+ stars — on GitHub (checked Nov 2026), 2,700+ merged PRs" · "Self-host".

**Illustrative org chart** (HTML mock-up, not an image): You (CEO · Human) → Atlas (CTO · claude) → CodexCoder (Engineer · codex), Vera (QA · claude), Sable (Designer · hermes).

**Illustrative approval request**: "Publish 'Comparing agent runtimes' to the blog — Requested by Scribe (Content) · final render attached · goal: Organic growth — Approve / Request changes."

**Illustrative task board**: PAP-1042 "Add rate limit to webhooks" (Dotta → CodexCoder, In Review); PAP-1043 "Migrate sessions table" (Devin → CodexCoder, In progress); PAP-1044 "Fix flaky checkout test" (Atlas → Vera, Todo); PAP-1046 "Rotate the payments API keys" (Dotta → Atlas, In progress; private to Dotta and Atlas). Thread: Devin "Reuse the limiter helper in lib/ratelimit.ts." → CodexCoder "Done. Tests pass, PR #218 is open." → "PR #218 opened as Dotta · managed GitHub · Review: Vera (QA) · Approval: Devin".

**Illustrative secret references**: `ANTHROPIC_API_KEY` (agent scope), `GITHUB_TOKEN` (project), `DEPLOY_KEY` (user · private), each "resolved at runtime".

**Comparison table (vendor's, "checked against public repositories and docs on November 23, 2026")** — preserved in full under Raw excerpts. Summary: Paperclip = multi-agent control plane (MIT); LangChain/LangGraph = agent framework (MIT core); CrewAI = agent framework (MIT core); AutoGen/AG2 = agent framework (MIT / Apache 2.0); OpenHands = coding agent and control center (MIT core); Mastra = TypeScript agent framework (Apache 2.0 core + `ee/`). Paperclip's self-listed limitation: "Does not build custom agent loops. Recorded-spend budgets can overshoot on in-flight runs."

## Inconsistencies / open questions

**Contradictions with older corpus records (December 2026 capture vs. August 2026 captures):**

- [verified] **Node.js requirement changed: 20+ → 24.11+.** Older records state Node.js 20+ (`aienterprise-run-company-agents.web.md` line "Requires Node.js 20+ and pnpm 9.15+"; `github-paperclip-repo.web.md` "Node.js 20+, pnpm 9.15+"). This page states "Node.js 24.11+" five times, and the December README capture (`github-paperclip-readme-2026-12.web.md`) states "Node.js 24.11+, pnpm 9.15+" — checked by reading both new captures against the two older records. The 20+ figure is outdated as of 2026-12-10.
- [verified] **Install path and port changed: `docker compose up` → `:3000` is gone; today's default is `npx paperclipai@latest onboard --yes` → `http://localhost:3100`.** The August capture of this same URL (`paperclip-open-source.web.md`) and `paperclip-security.web.md` show `cd paperclip && docker compose up` / "Paperclip running at http://localhost:3000". This capture shows `npx paperclipai onboard --yes` / "Paperclip running at http://localhost:3100"; Docker Compose survives only as the production-server option. `localhost:3000` occurs zero times in all four December captures (grep of `page.md` and `original.html`). This also resolves the old "port conflict" open question recorded in `github-paperclip-repo.web.md` and `paperclip-security.web.md`: 3100 is the port in every current Paperclip source.
- [verified] **"Self-hosted only, no managed cloud" is no longer accurate.** `aienterprise-run-company-agents.web.md` ("It's self-hosted only. No managed cloud.", April 2026) and `rywalker-paperclip-research.web.md` ("self-hosted only, with no commercial entity providing support") predate this page, which states "Paperclip Cloud is currently an invitation-only hosted beta, free during the beta, with a public waitlist." Checked against this page's text and the waitlist capture. Precise current wording: self-hosting is the only generally-available path; a vendor-run hosted beta exists by invitation. (Separately, a third-party paid host exists — see `paperclipcloud-home-2026-12.web.md`.)
- [verified] **"No waitlist" (August) vs. a waitlist link (December) on the same page.** `paperclip-open-source.web.md` quotes "No sales call, no waitlist, no usage meter phoning home"; this capture links `/waitlist/` three times. That record's open question ("A hosted offering appears to be coming; nothing in the corpus describes it") is now answered: it is Paperclip Cloud.
- [verified] **"No usage meter phoning home" (August) vs. "Anonymous usage telemetry is enabled by default" (December).** Same URL, two captures. The December page and README both document default-on anonymous telemetry with `DO_NOT_TRACK=1` / `PAPERCLIP_TELEMETRY_DISABLED=1` opt-outs. Whether "usage meter" in August meant billing metering rather than telemetry is ambiguous, but the plain reading of the old line is contradicted.
- [verified] **The vendor corrected its own data-path claim.** August pull-quote: "where does our data go should be: nowhere it wasn't already." December pull-quote: "a list, not a slogan … whatever an agent reads goes with its model calls to the provider you chose," and the FAQ answers "No" to "keep all prompts and code inside my network?". This is the correction `paperclip-open-source.web.md` and `paperclip-security.web.md` flagged as a defect; the vendor now states it. Checked by comparing the two pull-quotes.
- [open question] **Deployment-mode count: two vs. three.** `paperclip-security.web.md` (August) lists three modes (localhost-only, private over Tailscale/VPN, authenticated public). This page and the README describe two modes (`local_trusted`, `authenticated`) with bind presets (`lan`, `tailnet`) and HTTPS in front for public exposure. These may be the same three exposure levels mapped onto two modes; the linked deployment-modes doc (not captured) would settle it.
- [open question] **Star counts move fast and are vendor-dated.** 116k+ "checked Nov 2026" here; 120.8k on the GitHub repo page captured the same day; 44k (April, `aienterprise-run-company-agents.web.md`); 53.487→69.955 (April–June, `rywalker-paperclip-research.web.md`). Not a contradiction — growth — but any slide figure needs its date. Stars measure attention, not adoption.

**Within this page:**

- [open question] "46 catalog connectors and MCP servers" is unsourced on this page; the connectors catalog (not captured) would confirm.
- [open question] The comparison table's statements about competitors (AutoGen "in maintenance mode", OpenHands team features on paid plans, LangSmith Enterprise licensing) are the vendor's characterization "checked … November 23, 2026"; not verified against those projects.

## Images / diagrams

Bytes are on disk in the companion folder. No explanatory diagrams: the org chart, approval card, task board and secret list are HTML/CSS mock-ups re-tabulated under Evidence. The images are runtime logos, author avatars and agent avatars.

- `paperclip-open-source-2026-12.web/images/OpenAI-white-monoblossom.svg`
  - Provenance: "Works with any agent" logo row, alt "OpenAI" (labelled Codex).
  - <!-- pending: process_images -->
- `paperclip-open-source-2026-12.web/images/google-gemini.svg`
  - Provenance: "Works with any agent" logo row, alt "Gemini".
  - <!-- pending: process_images -->
- `paperclip-open-source-2026-12.web/images/opencode-logo-dark.svg`
  - Provenance: "Works with any agent" logo row, alt "OpenCode".
  - <!-- pending: process_images -->
- `paperclip-open-source-2026-12.web/images/dotta.jpg`
  - Provenance: `/authors/dotta.jpg`; avatar for "Dotta · Owner" in the org-chart / task-board mock-up.
  - <!-- pending: process_images -->
- `paperclip-open-source-2026-12.web/images/devin-foley.jpg`
  - Provenance: `/authors/devin-foley.jpg`; avatar for "Devin · Operator" in the mock-up.
  - <!-- pending: process_images -->
- `paperclip-open-source-2026-12.web/images/arctic-blue-rest.svg`
  - Provenance: `/agent-avatars/`; avatar for agent "Atlas · CTO" in the mock-up.
  - <!-- pending: process_images -->
- `paperclip-open-source-2026-12.web/images/coral-mint-rest.svg`
  - Provenance: `/agent-avatars/`; avatar for agent "CodexCoder · Engineer" in the mock-up.
  - <!-- pending: process_images -->
- `paperclip-open-source-2026-12.web/images/golden-hour-rest.svg`
  - Provenance: `/agent-avatars/`; avatar for agent "Vera · QA" in the mock-up.
  - <!-- pending: process_images -->

## Raw / preserved excerpts

> # Open-source, self-hosted AI agent management
>
> Paperclip is an MIT-licensed, self-hosted control plane for AI agent teams. Install it on Node.js 24.11+ with one command, keep task records and encrypted secrets on your own server, and orchestrate Claude Code, Codex, Gemini CLI, OpenCode, Cursor and Hermes under one shared org chart.
>
> $`npx paperclipai@latest onboard --yes`

> ## Install locally, test-drive or deploy with Docker
>
> Run `npx paperclipai@latest onboard --yes` on Node.js 24.11 or newer. The default install starts a single Node process with an embedded PostgreSQL database and local storage under `~/.paperclip`, bound to `127.0.0.1` in `local_trusted` mode at `http://localhost:3100` with no Paperclip account required. Want an isolated sandbox run first? Run `npx paperclipai test-drive` to launch a temporary foreground instance initialized with a CEO agent. For production servers, set `DATABASE_URL` to your own PostgreSQL or deploy with Docker using Compose. If you prefer managed hosting, Paperclip Cloud is an invite-only beta with a waitlist.
>
> - Quickstart: `npx paperclipai@latest onboard --yes` opens `http://localhost:3100` with no account needed
> - Temporary trial: `npx paperclipai test-drive` runs an isolated foreground instance with a CEO agent
> - Database and containers: uses embedded PostgreSQL by default, or set `DATABASE_URL` or use Docker Compose

> ## Know what stays on your server and what leaves
>
> Self-hosting keeps your company record, tasks, threads, approvals, documents, and encrypted secrets in your own database and file storage. Paperclip does not run the model loop itself. Each agent runtime (such as Claude Code, Codex, Gemini CLI, OpenCode, Cursor, or Hermes) sends prompts, read files, and tool results to the model provider you configured, and connectors call the external apps you attach. Anonymous usage telemetry is enabled by default and collects no prompts, issue text, file paths, or secrets. Turn it off with `DO_NOT_TRACK=1` or `PAPERCLIP_TELEMETRY_DISABLED=1`.
>
> - Stays on your server: task records, threads, approvals, documents and encrypted secrets
> - Leaves to your providers: prompts, read files and tool results sent by configured runtimes and connectors
> - Opt out of telemetry: set `DO_NOT_TRACK=1` or `PAPERCLIP_TELEMETRY_DISABLED=1`

> ## Govern self-hosted agents from one control plane
>
> Paperclip governs many self-hosted agents across machines and teams from one shared control plane. People and agents share one company workspace with four human roles (**Owner**, **Admin**, **Operator**, **Viewer**) and private projects and tasks. Policies apply across Claude Code, Codex, Gemini CLI, Cursor, OpenCode, Hermes, and HTTP agents through one approval queue and audit log. Active actions on a new connection start as **Allowed**, so teams tighten sensitive writes to **Ask first** or **Off**, while newly discovered actions stay quarantined. Install the full MIT server with `npx paperclipai@latest onboard --yes`, while Paperclip Cloud remains an invite-only beta on the waitlist.
>
> - Shared roles and privacy: four human roles, per-member grants, and private projects and tasks in one org chart
> - One approval and audit view: Execution Policy review and approval stages plus company-wide activity logs across machines and teams
> - Tool governance: **Off**, **Ask first**, or **Allowed** per-action rules across 46 catalog connectors and MCP servers, with new actions quarantined
> - Hard-stop budgets: company, agent, and project caps warn at 80% and pause at 100% of recorded spend (in-flight runs can overshoot)

> ## Local trusted mode vs authenticated team servers
>
> Start in `local_trusted` mode on `http://localhost:3100` when testing on your own machine. Before teammates connect over a network, switch to `authenticated` mode with `--bind lan` or `--bind tailnet`, and place HTTPS in front before exposing the server to the public internet. Paperclip ships as a responsive installable web UI, with no native desktop or mobile app today (a Desktop App is on the roadmap). Self-hosting puts operational ownership in your hands: back up your PostgreSQL database, stored files, and secrets master key, and upgrade when you choose.
>
> - Use `authenticated` mode (`--bind lan`, `--bind tailnet`, or behind HTTPS) for team access
> - Back up your database, stored files and secrets master key so encrypted credentials remain recoverable
> - Supply your own API keys or subscription logins and upgrade on your own schedule

> ## Orchestrate self-hosted AI agents across frameworks and runtimes
>
> Most open-source AI agent tools are frameworks for writing custom agent code in Python or TypeScript. Paperclip is an open-source multi-agent control plane that coordinates the coding and work agents your team already runs: Claude Code, Codex, Gemini CLI, OpenCode, Cursor, Hermes, plus custom Process and HTTP agents. People and agents share one org chart, task board, review workflow, and budget system inside a single self-hosted server.
>
> You do not have to choose between a framework and a control plane. Build a custom agent service with LangGraph, CrewAI, or Mastra if you need custom graph logic, or run off-the-shelf coding agents through Paperclip for coding agents with opt-in Isolated Workspaces.

**Comparison table** ("These projects serve different layers of a self-hosted AI agent stack. Checked against public repositories and docs on November 23, 2026."):

| Project | Category & license | What you self-host | Multi-agent coordination | Governance & budgets | Key limitation |
|---|---|---|---|---|---|
| Paperclip | Multi-agent control plane (MIT). | Node.js 24.11+ server, embedded or external PostgreSQL, and your agent CLIs. | Shared team org chart, tasks, blockers, routines and multi-vendor runtimes (Claude Code, Codex, Gemini CLI, OpenCode, Cursor, Hermes). | Review and approval stages, budgets with hard stops, per-action connector rules and scoped secrets in the MIT core. | Does not build custom agent loops. Recorded-spend budgets can overshoot on in-flight runs. |
| LangChain / LangGraph | Agent framework (MIT core). | Your Python or TypeScript app plus a checkpointer database (SQLite or PostgreSQL). | Stateful graphs, subgraphs and parallel nodes written in application code. | Checkpointed human interrupts where developers add them. No built-in org chart or team budget pause. | Self-hosted LangSmith tracing and deployment require a paid Enterprise license. |
| CrewAI | Agent framework (MIT core). | Python 3.10 to 3.13 project (uv, `crewai` CLI), API keys and Flow state. | Role-based Crews and event-driven Flows built in Python. | Human feedback steps in code. Commercial AMP cost policies send alerts without stopping runs. | Builds custom Python agents rather than coordinating coding CLIs. AMP and Factory are separate commercial products. |
| AutoGen / AG2 | Agent framework (MIT for Microsoft AutoGen, Apache 2.0 / MIT for AG2). | Python 3.10+ application code and model-client extensions. | Conversational multi-agent group chats and nested agent patterns. | Application-level human proxy agents and termination rules set in code. | Microsoft AutoGen is in maintenance mode (bug and security fixes only) and points new builds to Microsoft Agent Framework. Community AG2 continues separately. |
| OpenHands | Coding agent and control center (MIT core). | Agent Canvas frontend, agent server and backend across local, Docker, VM or cloud hosts. | Runs the OpenHands agent plus Claude Code, Codex, Gemini CLI and ACP agents with automations. | Action confirmation policies and API-key protection. Multi-user roles and spend limits sit on paid Teams and Enterprise plans. | Free Agent Canvas uses a single shared login rather than multi-user team roles and private projects. |
| Mastra | TypeScript agent framework (Apache 2.0 core, enterprise license for `ee/`). | Standalone Node.js server (`mastra build`) connected to your own PostgreSQL or LibSQL storage. | Code-defined agents, workflows, memory and RAG pipelines in TypeScript. | Developer-defined guardrails and workflows in core. Enterprise RBAC and fine-grained authorization live under `ee/`. | A framework for building custom TypeScript apps, not an out-of-the-box team workspace for external coding CLIs. |

> **License boundaries (checked November 23, 2026).** Paperclip, LangGraph, CrewAI, Microsoft AutoGen, and OpenHands Agent Canvas publish MIT-licensed cores, while Mastra publishes an Apache 2.0 core with proprietary enterprise extensions in `ee/`. Hosted and enterprise add-ons (such as LangSmith Enterprise, CrewAI AMP or Factory, OpenHands Teams, and Mastra Enterprise) carry separate commercial terms.
>
> Pick a framework when you want to write custom agent execution logic in Python or TypeScript. Pick Paperclip when your team wants one open-source control plane to assign tasks, enforce budgets, and approve work across existing agents.

**FAQ (verbatim):**

> ### How do I self-host Paperclip on my own laptop or server?
> With Node.js 24.11 or newer installed, run `npx paperclipai@latest onboard --yes`. It starts a local server with embedded PostgreSQL at `http://localhost:3100` and needs no Paperclip account. To try an isolated temporary instance first, run `npx paperclipai test-drive`. For production servers, set `DATABASE_URL` to your own PostgreSQL or deploy with Docker Compose.

> ### What is the difference between Paperclip and open-source frameworks like LangGraph, CrewAI or Mastra?
> LangGraph, CrewAI, AutoGen and Mastra are developer frameworks for writing your own agents in code. Paperclip is a deployable multi-agent control plane that orchestrates agents you already use, such as Claude Code, Codex, Gemini CLI, OpenCode, Cursor and Hermes, with a shared org chart, tasks, review stages and budgets. You can also connect a custom framework service through Paperclip's HTTP adapter.

> ### Does self-hosting Paperclip keep all prompts and code inside my network?
> No. Self-hosting keeps your company database, task threads, approvals and encrypted secrets on your own server. However, each configured agent runtime sends prompts, read files and tool results to its model provider (such as Anthropic or OpenAI), and connectors call their external services. Anonymous usage telemetry is on by default and can be disabled with `DO_NOT_TRACK=1` or `PAPERCLIP_TELEMETRY_DISABLED=1`.

> ### When should I switch from local_trusted mode to authenticated mode?
> Use `local_trusted` only on a single trusted local machine bound to `127.0.0.1`. Switch to `authenticated` mode with `--bind lan` or `--bind tailnet` before teammates connect over a local network or Tailscale, and put HTTPS in front before exposing Paperclip to the internet.

> ### Which AI agents and coding tools can I run in self-hosted Paperclip?
> Paperclip includes built-in adapters for Claude Code, Codex, Gemini CLI, Grok Build, Kimi Code, Hermes, Hermes Gateway, OpenCode, Pi, Cursor, Cursor Cloud, OpenClaw Gateway, Process and HTTP, plus external adapter packages.

> ### Is there a hosted version of Paperclip if I do not want to manage a server?
> Paperclip Cloud is currently an invitation-only hosted beta, free during the beta, with a public waitlist. Everything required to run multi-player teams, private tasks, review stages, connectors and budgets is already available today in the MIT-licensed self-hosted release.

> ### How does Paperclip provide centralized governance for self-hosted agent deployments?
> One self-hosted Paperclip server governs Claude Code, Codex, Gemini CLI, Cursor, OpenCode, Hermes, and HTTP agents across machines and teams. You manage four human roles (Owner, Admin, Operator, Viewer), private projects and tasks, Execution Policy review and approval stages, per-action **Off**, **Ask first**, or **Allowed** rules across 46 catalog connectors and MCP servers, and hard-stop budgets from one approval and audit view.

> ### Do centralized roles, approvals, and hard-stop budgets require a paid enterprise tier?
> No. Multi-user `authenticated` mode, shared roles, private projects and tasks, review and approval stages, per-action connector rules, and company, agent, and project hard-stop budgets all ship free under the MIT license with one-command setup (`npx paperclipai@latest onboard --yes`). Managed Paperclip Cloud is an invite-only hosted beta with a waitlist.

> ### Does Paperclip have a native desktop or mobile app?
> No. Paperclip runs as a local or self-hosted server with a responsive web UI that you can install as a web app on your phone or desktop browser. A native Desktop App is on the public roadmap.

> ## Built in the open under MIT
>
> Paperclip is MIT-licensed and actively developed in public, with over 116,000 GitHub stars (checked November 2026) and more than 2,700 merged pull requests. Adapters, skills, and plugins come from both the core team and the community. Inspect the source when you need exact behavior, open issues, and contribute integrations directly.
>
> - 116,000+ GitHub stars (checked November 2026) and 2,700+ merged PRs
> - MIT-licensed server, UI, adapters, skills and plugin SDK
> - Public roadmap and real contribution workflow in `CONTRIBUTING.md`

> "The honest answer to "where does our data go" is a list, not a slogan: the company record stays on your server, and whatever an agent reads goes with its model calls to the provider you chose. Open source is how you verify that list yourself."

> ## Install it and own it
>
> One command to a running company on Node.js 24.11+, and the MIT source to inspect every line.
