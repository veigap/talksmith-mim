---
source_file: github-paperclip-readme-2026-12
source_type: web-capture
ingested_at: 2026-12-10
---

# Paperclip — GitHub repository page and README, December 2026 (verbatim capture)

## Provenance
- Original location: `research/web/github-paperclip-readme-2026-12/`
- Format: web capture (`page.md` from `original.html`, 517.476 bytes; 19 unique assets). `page.md` is 42.154 characters with headings; no fallback needed.
- URL: https://github.com/paperclipai/paperclip
- Page title: "GitHub - paperclipai/paperclip: The open-source app everyone uses to manage agents at work · GitHub"
- Author / source: Paperclip team (README); repository chrome by GitHub. Licence line: "MIT © 2026 Paperclip Labs, Inc".
- Date of original: fetched 2026-12-10T13:22:44Z (**HTTP 200** — a real, verbatim capture).
- **Replaces, for citation purposes, `github-paperclip-repo.web.md`**, which carries a provenance warning: GitHub returned HTTP 403 in August, and that record was reconstructed by hand from an assisted reading. Several facts that record marked "unverified" can now be checked against this capture (see Inconsistencies).
- Repository chrome at capture time: **120.8k stars** (button shows "121k"), **20.2k forks**, **537 watching**, **9,259 commits**, default branch `master`.

## Key claims

- **Tagline**: "The open-source app everyone uses to manage agents at work." README H1: "Paperclip is the app people use to manage AI agents for work." Sub-line: "Open-source orchestration for teams of AI agents."
- **Analogy**: "**If OpenClaw is an *employee*, Paperclip is the *company*.**"
- **What it is**: "Paperclip is a Node.js server and React UI that orchestrates a team of AI agents to run a business. Bring your own agents, assign goals, and track work and costs from one dashboard." "It looks like a task manager. Under the hood: org charts, budgets, governance, goal alignment, and agent coordination."
- **Cloud waitlist link at the top of the README**: "Sign up for the Paperclip Cloud waitlist →" (links `https://paperclip.ing/waitlist/`).
- **Roadmap — "🟡 Cloud deployments"** (🟡 = in progress; ✅ = done; ⚪ = not started). Also 🟡 Memory / Knowledge, 🟡 Agent Chat; ⚪ Desktop App, ⚪ MAXIMIZER MODE, ⚪ Work Queues, ⚪ Self-Organization, ⚪ Automatic Organizational Learning, ⚪ Bring-your-own-ticket-system. Separate ✅ item: "Cloud / Sandbox agents (e2b, Cloudflare, Daytona, Modal, Novita, boxd, self-hosted Kubernetes)" — i.e. running *agents* in cloud sandboxes is done; *Cloud deployments* of Paperclip itself is in progress.
- **Two deployment modes** (Identity & Access system): "Two deployment modes (trusted local or authenticated), human roles and permissions, agent API keys, short-lived run JWTs, company memberships, and invite flows."
- **Quickstart**: "Open source. Self-hosted. No Paperclip account required." With **Node.js 24.11 or newer**: `npx paperclipai@latest onboard --yes`. "That quickstart path now defaults to trusted local loopback mode for the fastest first run." Authenticated/private start: `--bind lan` or `--bind tailnet`.
- **`test-drive`**: "an isolated manual test instance that is already initialized with a CEO agent … stays in the foreground, never installs a service or creates a first task." Harness options shown: default (Anthropic), `--harness codex`, `--harness opencode`.
- **Manual / source path**: `git clone … && pnpm install && pnpm dev` — "This starts the UI and API at `http://localhost:3100`. An embedded PostgreSQL database is created automatically — no setup required."
- **Requirements**: "**Node.js 24.11+, pnpm 9.15+**." Local Claude/Codex subscription sign-in also needs Python 3 and the provider CLI ("The Docker image includes them"). Source development builds the native **Paperclip Runner** (Rust toolchain, or `PAPERCLIP_RUNNER_BINARY`).
- **Typical setup (FAQ)**: "Locally, a single Node.js process manages an embedded Postgres and local file storage. For production, point it at your own Postgres and deploy however you like." Remote access: "use authenticated mode with a private-network bind such as Tailscale, or deploy the persistent server with Docker."
- **Not an agent framework**: "We don't tell you how to build agents. We tell you how to run a company made of them." "Not a prompt manager. Agents bring their own prompts, models, and runtimes."
- **Multi-organization**: "One deployment, many organizations. Separate tasks, agents, permissions, and activity histories for each." (FAQ: "company-scoped data and access checks.")
- **Agents do not run continuously by default**: "Agents wake for assigned work and follow-up messages. Optional timer heartbeats let them check for work periodically … A mention alone does not assign work or wake another agent."
- **Budgets honestly caveated**: "Enforcement uses recorded spend; usage reporting and in-flight work can delay a stop."
- **Telemetry enabled by default**; disable with `PAPERCLIP_TELEMETRY_DISABLED=1`, `DO_NOT_TRACK=1`, automatically when `CI=true`, or `telemetry.enabled: false` in config.
- **Maintenance claim**: "Paperclip is maintained by the Paperclip team. We've merged over 2,700 pull requests."

## Definitions and terminology

- **Four pillars** — Agentic Task Manager · Org Chart for Agents · Agent Employee Training · Agentic OS (tabulated under Raw excerpts).
- **Heartbeat** — wake signal; "If it can receive a heartbeat, it's hired."
- **Atomic task checkout** — "A single assignee and execution locks prevent competing runs from claiming the same task."
- **Runtime skill injection** — "Agents can learn Paperclip workflows and project context at runtime, without retraining."
- **Goal ancestry** — "Linked tasks and projects carry goal ancestry so agents see the 'why,' not just a title."
- **Trusted local (loopback) mode / authenticated mode** — the two deployment modes; bind presets `lan`, `tailnet`.
- **`onboard`**, **`test-drive`**, **`configure`** — CLI subcommands (`npx paperclipai …`).
- **Paperclip Runner** — native runner built from source when enabled ("the self-hosted default").
- **Company Portability** — export/import of organization packages with secret scrubbing.
- **Routines** — recurring tasks with cron, webhook and API triggers; each run creates a tracked issue.
- **Tool gateway / Allowed · Ask first · Off** — governed connection actions.
- **Supported adapters (logo row)**: OpenClaw, Claude Code, Codex, Cursor (+ Cloud), Gemini CLI, OpenCode, Pi, Hermes (+ Gateway), Grok Build, Kimi Code; plus custom processes, HTTP endpoints and external adapter packages.

## Evidence and examples

**Install commands, verbatim:**

```
npx paperclipai@latest onboard --yes
```

```
ANTHROPIC_API_KEY=... npx paperclipai test-drive
OPENAI_API_KEY=... npx paperclipai test-drive --harness codex
OPENROUTER_API_KEY=... npx paperclipai test-drive \
  --harness opencode \
  --model openrouter/anthropic/claude-sonnet-4.5
```

```
npx paperclipai@latest onboard --yes --bind lan
# or:
npx paperclipai@latest onboard --yes --bind tailnet
```

```
git clone https://github.com/paperclipai/paperclip.git
cd paperclip
pnpm install
pnpm dev
```

**Example goal** (three-step table): 01 Define the goal — "Build the #1 AI note-taking app to $1M MRR." · 02 Hire the team — "CEO, CTO, engineers, designers, marketers — any bot, any provider." · 03 Approve and run — "Review strategy. Set budgets. Hit go. Monitor from the dashboard."

**"Paperclip is right for you if"**: "You have **20 simultaneous Claude Code terminals** open and lose track of what everyone is doing"; "You want agents running **autonomously 24/7**, but still want to audit work and chime in when needed"; "You want to **monitor costs** and enforce budgets"; "manage your autonomous businesses **from your phone**".

**Problems / solutions table** — preserved under Raw excerpts (20 Claude Code tabs; manual context gathering; disorganized agent configs; runaway loops "waste hundreds of dollars of tokens"; recurring jobs; babysitting a coding agent).

**Architecture diagram** — an ASCII block in the README (preserved verbatim under Raw excerpts): one PAPERCLIP SERVER box with twelve subsystems (Identity & Access, Work & Tasks, Heartbeat Execution, Governance & Approvals, Org Chart & Agents, Workspaces & Runtime, Plugins, Budget & Costs, Routines & Schedules, Secrets & Storage, Activity & Events, Company Portability) fed by four agent kinds (Claude Code, Codex, CLI agents, HTTP/web bots).

**Development scripts** include `pnpm dev:mobile` — "Serve prebuilt UI on :3101 for phones/tablets (proxies /api → :3100)", which corroborates 3100 as the API port.

**Observability**: opt-in OpenTelemetry (traces only, via `OTEL_EXPORTER_OTLP_ENDPOINT`); opt-in Sentry (`SENTRY_DSN_FRONTEND`, `SENTRY_DSN_BACKEND`; `@sentry/node@10.71.0`).

## Inconsistencies / open questions

**Contradictions / resolutions against older corpus records:**

- [verified] **Node.js requirement: 20+ (older records) vs. 24.11+ (this capture).** `github-paperclip-repo.web.md` (hand-reconstructed, August) and `aienterprise-run-company-agents.web.md` (April) both state "Node.js 20+, pnpm 9.15+". This verbatim README states "Node.js 24.11+, pnpm 9.15+", matching `paperclip-open-source-2026-12.web.md`. Checked by reading the Requirements line here against both older records. pnpm 9.15+ is unchanged; only the Node floor moved.
- [verified] **Port 3100 confirmed; the old 3000 vs. 3100 conflict is resolved in favour of 3100.** `github-paperclip-repo.web.md` and `paperclip-security.web.md` recorded an unresolved conflict (`pnpm dev` → 3100 vs. `docker compose up` → 3000). This README says `pnpm dev` "starts the UI and API at `http://localhost:3100`", `pnpm dev:mobile` proxies to `:3100`, and the December product page shows `onboard` → `http://localhost:3100`. No December capture mentions port 3000 (grep, zero hits). The 3000 terminal in the August pages is outdated.
- [verified] **Primary install path changed from "clone + docker compose up" to `npx paperclipai@latest onboard --yes`.** August product pages (`paperclip-open-source.web.md`, `paperclip-security.web.md`) showed `cd paperclip && docker compose up`. This README leads with `npx … onboard`, offers `test-drive`, and keeps `git clone` + `pnpm dev` as "Or manually"; Docker appears only for "the persistent server" / remote access. (`npx paperclipai onboard --yes` itself is not new — `paperclip-home.web.md` already showed it in August; `@latest` is new.)
- [verified] **"Self-hosted only, no managed cloud" is outdated.** `aienterprise-run-company-agents.web.md` ("It's self-hosted only. No managed cloud.") and `rywalker-paperclip-research.web.md` ("self-hosted only") are contradicted by this README's "Sign up for the Paperclip Cloud waitlist" link and roadmap item "🟡 Cloud deployments". Accurate December wording: generally available as self-hosted only; the vendor's managed cloud is in progress (invite-only beta per `paperclip-open-source-2026-12.web.md`).
- [verified] **Facts `github-paperclip-repo.web.md` marked unverified, now checked:** `npx paperclipai onboard --yes` (confirmed, now with `@latest`); "pnpm dev → http://localhost:3100" (confirmed); multi-company isolation (confirmed: "One deployment, many organizations… company-scoped access checks"); MIT licence (confirmed, "MIT © 2026 Paperclip Labs, Inc"); Node/pnpm versions (pnpm confirmed, Node **changed**). The "96% TypeScript" figure cannot be checked — this capture's Languages section rendered empty.
- [verified] **Leadership / entity: "pseudonymous leadership, unfunded … no commercial entity providing support"** (`rywalker-paperclip-research.web.md`, mid-2026) vs. this README's licence holder "Paperclip Labs, Inc" and "We're hiring". A legal entity exists as of this capture; whether it offers commercial support is not stated. Checked against the License section.
- [open question] **Two deployment modes vs. three.** This README says "Two deployment modes (trusted local or authenticated)"; `paperclip-security.web.md` lists three (localhost-only, private Tailscale/VPN, authenticated public). Probably the same three exposure levels expressed as two modes plus bind presets; the deployment-modes doc (linked, not captured) would settle it.
- [open question] **Star count**: 120.8k on the repo page (2026-12-10) vs. "116k+ (checked Nov 2026)" on the product page — consistent with growth, not a contradiction. Older figures 44k (April) and 53.487→69.955 (April–June) are dated snapshots.
- [open question] **"Cloud deployments" in progress vs. "Cloud / Sandbox agents" done** — two different things that a slide could conflate. Done = agents executing in third-party sandboxes (e2b, Daytona, Modal…); in progress = Paperclip itself hosted by the vendor. ROADMAP.md (linked, not captured) would give detail.

**Within the capture:**

- [open question] The page's "Releases", "Packages", "Used by", "Contributors" and "Languages" sections rendered empty in the logged-out capture; contributor counts (compare `rywalker-paperclip-research.web.md`'s "105 historical contributors") cannot be updated from this capture.
- The test-drive example names the model `openrouter/anthropic/claude-sonnet-4.5` — an OpenRouter route to an Anthropic model; recorded as-is, no claim made about it.

## Images / diagrams

Bytes are on disk in the companion folder. The README's architecture diagram is ASCII text (preserved under Raw excerpts), not an image. One image is likely explanatory (`four-pillars-light.png`); the rest are a banner, badges, a star-history chart, the org avatar and runtime logos.

- `github-paperclip-readme-2026-12.web/images/banner.jpg`
  - Provenance: README banner, `doc/assets/banner.jpg`; alt "Paperclip is the app people use to manage AI agents for work."
  - <!-- pending: process_images -->
- `github-paperclip-readme-2026-12.web/images/four-pillars-light.png`
  - Provenance: "The four pillars" section, `doc/assets/four-pillars-light.png`; alt "The four pillars of Paperclip". Likely the visual for the pillars table preserved under Raw excerpts.
  - <!-- pending: process_images -->
- `github-paperclip-readme-2026-12.web/images/f6874e10f0ef.svg`
  - Provenance: "Star History" section, star-history.com chart via GitHub camo; alt "Star History Chart".
  - <!-- pending: process_images -->
- `github-paperclip-readme-2026-12.web/images/91c5247cc48e.svg`
  - Provenance: star-history.com rank badge via camo; alt "Star History Rank".
  - <!-- pending: process_images -->
- `github-paperclip-readme-2026-12.web/images/a1bdeebc17e4.svg`
  - Provenance: shields.io GitHub-stars badge via camo; alt "Stars".
  - <!-- pending: process_images -->
- `github-paperclip-readme-2026-12.web/images/68747470733a2f2f696d672e736869656c64732e696f2f62616467652f6c6963656e73652d4d49542d626c7565.svg`
  - Provenance: shields.io badge via camo; alt "MIT License".
  - <!-- pending: process_images -->
- `github-paperclip-readme-2026-12.web/images/68747470733a2f2f696d672e736869656c64732e696f2f62616467652f646973636f72642d6a6f696e2d373238396461.svg`
  - Provenance: shields.io badge via camo; alt "Discord".
  - <!-- pending: process_images -->
- `github-paperclip-readme-2026-12.web/images/5b52a9a770ef.svg`
  - Provenance: superagent.sh badge via camo; alt "Security posture verified by Superagent".
  - <!-- pending: process_images -->
- `github-paperclip-readme-2026-12.web/images/264498616.png`
  - Provenance: GitHub avatar of the `paperclipai` organization (repository header).
  - <!-- pending: process_images -->
- `github-paperclip-readme-2026-12.web/images/openclaw.svg`
  - Provenance: "Works with" logo row, `doc/assets/logos/openclaw.svg`; alt "OpenClaw".
  - <!-- pending: process_images -->
- `github-paperclip-readme-2026-12.web/images/claude.svg`
  - Provenance: "Works with" logo row, `doc/assets/logos/claude.svg`; alt "Claude Code".
  - <!-- pending: process_images -->
- `github-paperclip-readme-2026-12.web/images/codex-color.svg`
  - Provenance: "Works with" logo row; alt "Codex".
  - <!-- pending: process_images -->
- `github-paperclip-readme-2026-12.web/images/cursor.svg`
  - Provenance: "Works with" logo row; alt "Cursor and Cursor Cloud".
  - <!-- pending: process_images -->
- `github-paperclip-readme-2026-12.web/images/gemini-color.svg`
  - Provenance: "Works with" logo row; alt "Gemini CLI".
  - <!-- pending: process_images -->
- `github-paperclip-readme-2026-12.web/images/opencode-logo-light-square.svg`
  - Provenance: "Works with" logo row; alt "OpenCode".
  - <!-- pending: process_images -->
- `github-paperclip-readme-2026-12.web/images/pi.svg`
  - Provenance: "Works with" logo row; alt "Pi".
  - <!-- pending: process_images -->
- `github-paperclip-readme-2026-12.web/images/hermesagent.svg`
  - Provenance: "Works with" logo row; alt "Hermes and Hermes Gateway".
  - <!-- pending: process_images -->
- `github-paperclip-readme-2026-12.web/images/grok.svg`
  - Provenance: "Works with" logo row; alt "Grok Build".
  - <!-- pending: process_images -->
- `github-paperclip-readme-2026-12.web/images/kimi-color-light.svg`
  - Provenance: "Works with" logo row; alt "Kimi Code".
  - <!-- pending: process_images -->

The README also embeds a video, `full-tour.webm`, which the capture did not download (no bytes on disk).

## Raw / preserved excerpts

> **Sign up for the Paperclip Cloud waitlist →** (https://paperclip.ing/waitlist/)

> # Paperclip is the app people use to manage AI agents for work.
>
> Open-source orchestration for teams of AI agents.
>
> **If OpenClaw is an *employee*, Paperclip is the *company*.**
>
> Paperclip is a Node.js server and React UI that orchestrates a team of AI agents to run a business. Bring your own agents, assign goals, and track work and costs from one dashboard. Choose models and harnesses per agent while keeping your team's tasks, skills, permissions, and history in one place.
>
> It looks like a task manager. Under the hood: org charts, budgets, governance, goal alignment, and agent coordination.
>
> **Manage business goals, not pull requests.**

> *If it can receive a heartbeat, it's hired.*
>
> Custom processes, HTTP endpoints, and external adapter packages extend the roster.

> ## Paperclip is right for you if
> - ✅ You want to build **autonomous AI organizations**
> - ✅ You **coordinate many different agents** (OpenClaw, Codex, Claude, Cursor) toward a common goal
> - ✅ You have **20 simultaneous Claude Code terminals** open and lose track of what everyone is doing
> - ✅ You want agents running **autonomously 24/7**, but still want to audit work and chime in when needed
> - ✅ You want to **monitor costs** and enforce budgets
> - ✅ You want a process for managing agents that **feels like using a task manager**
> - ✅ You want to manage your autonomous businesses **from your phone**

> ## The four pillars
>
> Four things have to work for an organization of AI agents to actually produce: the tasks, the org, the training, and the infrastructure. Paperclip is built around exactly those four pillars.

| Pillar | Built for | What it covers |
|---|---|---|
| **Agentic Task Manager** — Declare intent. Agents work. You verify the output. | Everyone, daily | Tasks, approvals & review gates · proactive agent coworkers · auditable routines & workflows · verify from diffs, screenshots & tests |
| **Org Chart for Agents** — Roles, permissions & boundaries for humans and agents. | Managers | Mixed human + agent org chart · responsibilities, delegation, specialization · governance: who can do what · scoped secrets & company boundaries · connection permissions & responsible-user identities |
| **Agent Employee Training** — Design, train & evaluate your AI employees. | Enablers | Skill Studio & shared org-wide skills · evals & saved test runs · active learning loops & quality metrics · performance reviews for agents · saved test inputs · skill version history & restore · reusable team templates |
| **Agentic OS** — The infrastructure that makes the work run. | IT & platform | Cross-provider runtime: any model, any agent · sandboxing, integrations & MCP servers · SSO, GRC, RBAC & cost controls · data privacy, internal trace collection, compounding data value · personal & shared app connections · run history & opt-in tracing |

> ## Features
> - **Bring Your Own Agent** — Any agent, any runtime, one org chart. If it can receive a heartbeat, it's hired.
> - **Goal Alignment** — Link tasks and projects to your organization goals. Agents receive the goal context behind their work.
> - **Heartbeats** — Agents wake for assigned work, follow-up messages, or configured schedules. Delegation flows up and down the org chart.
> - **Cost Control** — Company, agent, and project budgets. Track reported spend, get threshold alerts, and pause work at configured limits.
> - **Multi-Organization** — One deployment, many organizations. Separate tasks, agents, permissions, and activity histories for each.
> - **Task Threads** — Keep conversations, plans, blockers, files, and run history attached to the work. Assign tasks to agents or people.
> - **Governance** — Configure review and approval stages, approve hires, and pause, reassign, or stop work when needed.
> - **Org Chart** — Hierarchies, roles, reporting lines. Your agents have a boss, a title, and a job description.
> - **Mobile Ready** — Monitor and manage your autonomous businesses from anywhere.
> - **Apps & Connections** — Connect services such as GitHub, Notion, and Railway, or your own MCP server. Set gateway actions to Allowed, Ask first, or Off.
> - **Shared Agents, Personal Accounts** — Choose who can use a connection and which agents can access it. Managed GitHub operations can use the account of the person directing the work.
> - **Skills & Skill Studio** — Install or write shared skills, test them with saved inputs, inspect results, and restore earlier versions.
> - **Scheduled Routines** — Run recurring work on a schedule or trigger it through an API or webhook. Each run has a task, an owner, and a history.
> - **Artifacts & Feedback** — Find the files and documents agents produce. Preview supported formats and leave comments on specific passages in documents.
> - **Ready-Made Teams** — Preview and install teams with roles, skills, projects, and routines. Choose their runtimes and make the setup your own.
>
> Experimental **Agent Chat** and **chat/email connectors** add conversations with agents in Paperclip and through configured services such as Slack, Discord, Telegram, and AgentMail. Enable the relevant instance settings to try them.

**Problems Paperclip solves** (two-column table, verbatim):

| Without Paperclip | With Paperclip |
|---|---|
| ❌ You have 20 Claude Code tabs open and can't track which one does what. On reboot you lose everything. | ✅ Tasks are ticket-based, conversations are threaded, sessions persist across reboots. |
| ❌ You manually gather context from several places to remind your bot what you're actually doing. | ✅ Context flows from the task up through the project and company goals — your agent always knows what to do and why. |
| ❌ Folders of agent configs are disorganized and you're re-inventing task management, communication, and coordination between agents. | ✅ Paperclip gives you org charts, ticketing, delegation, and governance out of the box — so you run a company, not a pile of scripts. |
| ❌ Runaway loops waste hundreds of dollars of tokens and max your quota before you even know what happened. | ✅ Spend tracking, budget alerts, and automatic pauses help you control the cost of ongoing work. |
| ❌ You have recurring jobs (customer support, social, reports) and have to remember to manually kick them off. | ✅ Routines create assigned tasks on a schedule, with outputs and run history you can inspect. |
| ❌ You have an idea, you have to find your repo, fire up Claude Code, keep a tab open, and babysit it. | ✅ Add a task in Paperclip. Your coding agent works on it until it's done. Management reviews their work. |

> ## Why Paperclip is special
>
> Paperclip handles the hard orchestration details correctly.
>
> **Atomic task checkout.** A single assignee and execution locks prevent competing runs from claiming the same task. **Persistent work context.** Tasks, comments, and documents stay in Paperclip. Supporting adapters resume saved sessions across runs. **Runtime skill injection.** Agents can learn Paperclip workflows and project context at runtime, without retraining. **Governance with rollback.** Approval gates are enforced, config changes are revisioned, and bad changes can be rolled back safely. **Accountable connections.** Human access, agent eligibility, and gateway action permissions are separate controls. Approve a call once or save a revocable rule. **Goal-aware execution.** Linked tasks and projects carry goal ancestry so agents see the "why," not just a title. **Portable company templates.** Export/import orgs, agents, and skills with secret scrubbing and collision handling. **Organization boundaries.** Company-scoped access checks keep each organization's work, agents, and activity separate within one deployment.

> ## What's Under the Hood
>
> Paperclip is a full control plane, not a wrapper. Before you build any of this yourself, know that it already exists:

```
┌──────────────────────────────────────────────────────────────┐
│                       PAPERCLIP SERVER                       │
│                                                              │
│  ┌───────────┐  ┌───────────┐  ┌───────────┐  ┌───────────┐  │
│  │Identity & │  │  Work &   │  │ Heartbeat │  │Governance │  │
│  │  Access   │  │   Tasks   │  │ Execution │  │& Approvals│  │
│  └───────────┘  └───────────┘  └───────────┘  └───────────┘  │
│                                                              │
│  ┌───────────┐  ┌───────────┐  ┌───────────┐  ┌───────────┐  │
│  │ Org Chart │  │Workspaces │  │  Plugins  │  │  Budget   │  │
│  │ & Agents  │  │ & Runtime │  │           │  │ & Costs   │  │
│  └───────────┘  └───────────┘  └───────────┘  └───────────┘  │
│                                                              │
│  ┌───────────┐  ┌───────────┐  ┌───────────┐  ┌───────────┐  │
│  │ Routines  │  │ Secrets & │  │ Activity  │  │  Company  │  │
│  │& Schedules│  │  Storage  │  │ & Events  │  │Portability│  │
│  └───────────┘  └───────────┘  └───────────┘  └───────────┘  │
└──────────────────────────────────────────────────────────────┘
         ▲              ▲              ▲              ▲
   ┌─────┴─────┐  ┌─────┴─────┐  ┌─────┴─────┐  ┌─────┴─────┐
   │  Claude   │  │   Codex   │  │   CLI     │  │ HTTP/web  │
   │   Code    │  │           │  │  agents   │  │   bots    │
   └───────────┘  └───────────┘  └───────────┘  └───────────┘
```

> ### The Systems
>
> **Identity & Access** — Two deployment modes (trusted local or authenticated), human roles and permissions, agent API keys, short-lived run JWTs, company memberships, and invite flows. Responsible-user attribution follows work through delegation and supported managed connections.
>
> **Org Chart & Agents** — Agents have roles, titles, reporting lines, permissions, and budgets. Adapter examples match the diagram: Claude Code, Codex, CLI agents such as Cursor/Gemini/bash, HTTP/webhook bots such as OpenClaw, and external adapter plugins. If it can receive a heartbeat, it's hired.
>
> **Work & Task System** — Issues carry company/project/goal/parent links, atomic checkout with execution locks, first-class blocker dependencies, comments, documents, attachments, work products, labels, and inbox state. Search across work, review document revisions, and leave anchored feedback.
>
> **Heartbeat Execution** — DB-backed wakeup queue with coalescing, budget checks, workspace resolution, secret injection, skill loading, and adapter invocation. Runs produce logs, usage records, and adapter-specific session state. Bounded recovery handles supported failures and surfaces cases that need human action.
>
> **Workspaces & Runtime** — Project repositories and workspaces, optional isolated execution workspaces (git worktrees, operator branches), and runtime services (dev servers, preview URLs). Sandbox providers extend execution beyond the local host; availability depends on the configured environment and adapter.
>
> **Governance & Approvals** — Board approval workflows, execution policies with review/approval stages, decision tracking, budget hard-stops, and agent pause/resume/terminate. Configured task reviews govern completion; connection action approvals govern calls through the tool gateway.
>
> **Budget & Cost Control** — Token and cost tracking by company, agent, project, goal, issue, provider, and model. Scoped budget policies with warning thresholds and hard stops. Enforcement uses recorded spend; usage reporting and in-flight work can delay a stop.
>
> **Routines & Schedules** — Recurring tasks with cron, webhook, and API triggers. Concurrency and catch-up policies. Each routine execution creates a tracked issue and wakes the assigned agent — no manual kick-offs needed.
>
> **Plugins** — Instance-wide plugin system with out-of-process workers, capability-gated host services, job scheduling, tool exposure, and UI contributions. Extend Paperclip without forking it.
>
> **Secrets & Storage** — Company secrets and per-person secret values, encrypted credential storage, local or S3-compatible file storage, attachments, and work products. Secret references supply credentials to authorized runs without copying values into ordinary agent configuration.
>
> **Activity & Events** — Mutating actions, heartbeat state changes, cost events, approvals, comments, and work products are recorded as durable activity so operators can audit what happened and why.
>
> **Company Portability** — Preview, export, and import organization packages with agents, skills, and optional projects, routines, tasks, and attachments. Referenced secret values are omitted; review packages before sharing because plain environment values and local paths can remain. Packages share an operating setup; full-instance recovery uses backups.

> ## What Paperclip is not
> **Not just a chatbot.** Conversations stay attached to tasks, plans, decisions, and outputs. Experimental Agent Chat can hand work off to assigned tasks. **Not an agent framework.** We don't tell you how to build agents. We tell you how to run a company made of them. **Not just a workflow builder.** Routines operate within an organization, with roles, goals, budgets, and governance. **Not a prompt manager.** Agents bring their own prompts, models, and runtimes. Paperclip manages the organization they work in. **Not limited to one agent.** Start with one agent and grow into a team with shared skills, delegation, and review. **Not only for code review.** Coding and PR review fit alongside research, operations, content, and other work.

> ## Quickstart
>
> Open source. Self-hosted. No Paperclip account required. Follow the guided quickstart to set up your first agent.
>
> ### Just ask your agent to install Paperclip
> Share the installation guide with your agent.
>
> ### Or install it yourself
> With **Node.js 24.11 or newer** installed:
>
> `npx paperclipai@latest onboard --yes`
>
> The CLI runs from npm's cache; your instance configuration and data persist locally.
>
> See the installation guide for managed installs, pinned versions, canary and git-ref installs, updates, rollback, service management, and uninstalling.
>
> For an isolated manual test instance that is already initialized with a CEO agent, use `test-drive`. It stays in the foreground, never installs a service or creates a first task, and opens the browser only after setup succeeds: [commands under Evidence]
>
> Each run without `--data-dir` gets a unique, retained temporary directory; its absolute path is printed at startup. Pass `--data-dir` to reuse one, or `--no-browser` to leave the initialized instance unopened. When invoked from a linked Git worktree, `test-drive` also enables task execution in that worktree.
>
> **Troubleshooting: private npm registry `.npmrc`** — If this fails with an `E404` for `paperclipai` … and you use a private npm registry … via a global `~/.npmrc`, `npx` may be resolving `paperclipai` against that private registry instead of the public npm registry. Diagnostic: `npm config get registry`. Workaround: `npx --registry https://registry.npmjs.org paperclipai@latest onboard --yes`
>
> That quickstart path now defaults to trusted local loopback mode for the fastest first run. To start in authenticated/private mode instead, choose a bind preset explicitly: [`--bind lan` / `--bind tailnet`]
>
> If you already have Paperclip configured, rerunning `onboard` keeps the existing config in place. Use `npx paperclipai configure` to edit settings.
>
> Or manually: [`git clone` … `pnpm install` … `pnpm dev`]
>
> This starts the UI and API at `http://localhost:3100`. An embedded PostgreSQL database is created automatically — no setup required.
>
> **Requirements:** Node.js 24.11+, pnpm 9.15+
>
> Local Claude and Codex subscription sign-in also needs Python 3 and the corresponding provider CLI on the Paperclip host. The Docker image includes them.
>
> Source development also builds the native Paperclip Runner when enabled (the self-hosted default). Install a Rust toolchain, or set `PAPERCLIP_RUNNER_BINARY` to a compatible prebuilt runner.

> ## FAQ
>
> **Q: Is this project maintained or just slop?**
> **A:** Paperclip is maintained by the Paperclip team. We've merged over 2,700 pull requests.
>
> **Q: What does a typical setup look like?**
> **A:** Locally, a single Node.js process manages an embedded Postgres and local file storage. For production, point it at your own Postgres and deploy however you like. Configure projects, agents, and goals — the agents take care of the rest.
>
> For remote access, use authenticated mode with a private-network bind such as Tailscale, or deploy the persistent server with Docker. See deployment modes and the Docker guide.
>
> **Q: Can I run multiple companies?**
> **A:** Yes. A single deployment can host multiple organizations with company-scoped data and access checks.
>
> **Q: How is Paperclip different from agents like OpenClaw or Claude Code?**
> **A:** Paperclip *uses* those agents. It orchestrates them into a company — with org charts, budgets, goals, governance, and accountability.
>
> **Q: Why should I use Paperclip instead of just pointing my OpenClaw to Asana or Trello?**
> **A:** Agent orchestration has subtleties in how you coordinate who has work checked out, how to maintain sessions, monitoring costs, establishing governance - Paperclip does this for you.
>
> (Bring-your-own-ticket-system is on the Roadmap)
>
> **Q: Do agents run continuously?**
> **A:** Agents wake for assigned work and follow-up messages. Optional timer heartbeats let them check for work periodically; routines create recurring tasks on their own schedules. You can also connect externally running agents such as OpenClaw. A mention alone does not assign work or wake another agent.

> ## Development
> ```
> pnpm dev              # Full dev (API + UI, watch mode)
> pnpm dev:once         # Full dev without file watching
> pnpm dev:server       # Server only
> pnpm dev:mobile       # Serve prebuilt UI on :3101 for phones/tablets (proxies /api → :3100)
> pnpm dev:both         # Run `pnpm dev` and `pnpm dev:mobile` together
> pnpm build            # Build all
> pnpm typecheck        # Type checking
> pnpm test             # Cheap default test run (Vitest only)
> pnpm test:watch       # Vitest watch mode
> pnpm test:e2e         # Playwright browser suite
> pnpm db:generate      # Generate DB migration
> pnpm db:migrate       # Apply migrations
> ```

> ## Roadmap
> - ✅ Plugin system (e.g. add a knowledge base, custom tracing, queues, etc)
> - ✅ Get OpenClaw / claw-style agent employees
> - ✅ companies.sh - import and export entire organizations
> - ✅ Easy AGENTS.md configurations
> - ✅ Skills Manager, Skill Studio & Skills Store
> - ✅ Scheduled Routines
> - ✅ Better Budgeting
> - ✅ Agent Reviews and Approvals
> - ✅ Multiple Human Users
> - ✅ Cloud / Sandbox agents (e2b, Cloudflare, Daytona, Modal, Novita, boxd, self-hosted Kubernetes)
> - ✅ Artifacts & Work Products
> - ✅ Deep Planning (planning mode, revisioned plans, plan approvals)
> - ✅ Enforced Outcomes (watchdogs, recovery actions, review gates)
> - ✅ MCP Tool Gateway & Apps (governed tool access)
> - ✅ Secrets Manager with per-agent access
> - ✅ Activity log & action attribution
> - ✅ Self-healing runs & automatic recovery
> - ✅ Agent evals & feedback
> - ✅ Connected Apps
> - ✅ Personal & Shared AI Accounts
> - ✅ Shared Agents Use Personal GitHub Identities
> - ✅ Skill Version History & Restore
> - ✅ Document Comments & Revision History
> - ✅ Company-Wide Search
> - ✅ Multi-Model & Multi-Harness Teams
> - 🟡 Memory / Knowledge
> - ⚪ MAXIMIZER MODE
> - ⚪ Work Queues
> - ⚪ Self-Organization
> - ⚪ Automatic Organizational Learning
> - 🟡 Agent Chat
> - 🟡 Cloud deployments
> - ⚪ Desktop App
> - ⚪ Bring-your-own-ticket-system (Asana / Linear / Jira as on-ramps)
>
> This is the short roadmap preview. See the full roadmap in ROADMAP.md.

> ## Telemetry
>
> Paperclip collects anonymous usage telemetry to help us understand how the product is used and improve it. No personal information, issue content, prompts, file paths, or secrets are ever collected. Private repository references are hashed with a per-install salt before being sent.
>
> Telemetry is **enabled by default** and can be disabled with any of the following: Environment variable `PAPERCLIP_TELEMETRY_DISABLED=1` · Standard convention `DO_NOT_TRACK=1` · CI environments: automatically disabled when `CI=true` · Config file: set `telemetry.enabled: false` in your Paperclip config.

> ## License
> MIT © 2026 Paperclip Labs, Inc
>
> Open source under MIT. Built for people who want to get work done, not babysit agents.
