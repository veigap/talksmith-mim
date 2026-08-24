---
source_file: aienterprise-run-company-agents
source_type: web-capture
ingested_at: 2026-08-24
---

# Run a Company of AI Agents with Paperclip — The AI Enterprise (Mark R. Hinkle)

## Provenance
- Original location: `research/web/aienterprise-run-company-agents/`
- Format: web capture (`page.md` from `original.html`, 918.251 bytes; 4 assets)
- URL: https://www.theaienterprise.io/p/run-company-ai-agents-paperclip
- Author / source: Mark R. Hinkle, Publisher, The AIE Network — newsletter issue in the "AI LESSON" format (beehiiv)
- Date of original: not stamped in the page; internal markers place it around **April 2026** ("*(Verified: April 2026)*", "As of April 2026…", events listed for April 22 and May 6)
- Captured: 2026-08-24T15:57:12Z · HTTP 200
- Extraction quality: **excellent** — full newsletter body recovered including the ASCII org-chart block, the security callout and the CrewAI comparison. Cookie banner, podcast promo and the closing events section are newsletter furniture, preserved below the fold.
- **Third-party commentary about Paperclip, not a Paperclip source.** Its figures (44.000 stars, March 2026 launch) are the author's, dated April 2026, and conflict with later numbers elsewhere in the corpus — see Inconsistencies.

## Key claims

- **The framing this talk can borrow directly**: "What I needed wasn't better agents. I already had those. What I needed was a management layer — something that gave my agents an org chart, a shared goal, a budget, and a reporting structure."
- The opening confession is the whole problem statement in one line: "Capable agents. Zero coordination. No shared mission. No way to see what anything was costing me at a glance."
- **Running one agent is easy; running ten is chaos "unless you have a control plane."**
- **Three Levels of Agent Management** — the source's central didactic device, and the most audience-ready ladder in the corpus:
  - **Level 1 — Single-task agents.** One agent, one job, prompt-review-move on. "The agent has no memory of your business, no connection to your goals, and no accountability. Every session starts from zero." (Where most business professionals are.)
  - **Level 2 — Parallel specialized agents.** Multiple agents each owning a function on a schedule; a shared goal hierarchy but no direct collaboration. "Coordination is still mostly manual without the right infrastructure."
  - **Level 3 — Hierarchical orchestration (the full company model).** A CEO agent interprets a company mission, decomposes it into projects, assigns down an org chart, escalates blockers up to the human board. "Every task at every level traces back to the mission. Agents know not just *what* to do, but *why* they're doing it."
- **The mental-model shift**: "You stop thinking 'I'm prompting an AI' and start thinking 'I'm managing a team.' That reframe changes how you design workflows, assign responsibilities, and evaluate output."
- **Paperclip's five building blocks**, as this author describes them: Company, Agents (Employees), Issues (Tasks), Heartbeats, Governance.
- **Issue lifecycle is explicit**: `backlog → todo → in_progress → in_review → done`. "Only one agent can own a task at a time — enforced automatically to prevent duplicate work."
- **Agent status enum**: active, idle, running, error, paused, terminated. Strict tree hierarchy — "every agent reports to exactly one manager, except the CEO."
- **Heartbeats are the cost-control mechanism, not just a scheduler**: "This is what keeps costs predictable and prevents runaway loops."
- **Governance = board of directors.** Approval required for hiring new agents, the CEO's initial strategic plan, and major overrides. Pause/resume/reassign/terminate any agent at any time. "Every action is logged in an immutable audit trail."
- **Adapters** are the bridge to real runtimes: claude_local, codex_local, gemini_local, cursor, process (arbitrary shell), http (webhook), openclaw_gateway.
- **The HTTP adapter is the universal escape hatch**: "Anything that can receive an HTTP request can become an employee in your Paperclip org."
- **Paperclip wraps rather than replaces**: "If you're already running OpenClaw, Paperclip doesn't replace it — it wraps it in governance, giving your existing agent a boss, a budget, and a place in an org chart."
- **Control plane vs. framework** — the cleanest distinction in the corpus: "Where Paperclip is a **control plane** (it manages agents regardless of how they were built), CrewAI is a **framework** (it defines how agents are constructed, what roles they play, and how they hand off work). The two are complementary: a CrewAI-built agent can connect into Paperclip via the HTTP adapter."
- **Five candid limitations** (see Evidence) — including the two that matter most for a governance talk: budget enforcement is monthly and not real-time, and **governance controls hiring, not behavior**.

## Definitions and terminology

- **Control plane** — a layer that manages agents regardless of how they were built. (Contrast: framework.)
- **Framework** — defines how agents are constructed, what roles they play, how they hand off work (CrewAI).
- **Company** — the top-level Paperclip unit: mission, monthly budget, org chart below it. One instance can run multiple companies with complete data isolation.
- **Agent / Employee** — AI agent with title, reporting line, capability description, monthly spend budget, status.
- **Issue / Task** — the unit of work: title, description, status, priority, one assignee; nests under parent issues, creating a traceable chain to the company goal.
- **Heartbeat** — a wake trigger: scheduled timer, new task assignment, @-mention in a ticket, or manual invoke from the dashboard.
- **Adapter** — "plug-in connectors that bridge the orchestration layer to the actual AI doing the work."
- **Cliphub** — the (not-yet-live) marketplace for importing pre-built orgs.
- **Board of directors** — the human role in the governance model.

## Evidence and examples

**A worked content-marketing org chart** (verbatim from the source; the single most reusable slide asset here):

```
CEO (claude_local) — Mission: Grow newsletter to 50K subscribers
├── CMO (claude_local) — Strategy and campaign planning
│   ├── Content Writer (claude_local) — Drafts articles, heartbeat every 4h
│   ├── SEO Analyst (claude_local) — Keyword research, heartbeat every 8h
│   └── Social Manager (process) — Schedules posts via script, heartbeat every 12h
└── CTO (openclaw_gateway) — Site performance and tooling
    └── Dev Agent (codex_local) — Bug fixes and feature work
```
"Each agent knows its role, its manager, and the company mission it's working toward."

**Adoption figures as reported here (April 2026):** launched March 2026, "crossed 44,000 GitHub stars in under three weeks — one of the fastest-rising open-source AI repositories of the year."

**Access facts:** Free, MIT-licensed, open source; you pay only for provider tokens. Requires Node.js 20+ and pnpm 9.15+. Self-hosted, no Paperclip account. Quickstart claims "under fifteen minutes." "No coding required. If you're comfortable opening a terminal, you can follow this."

**CrewAI comparison data (attributed to Insight Partners):** CrewAI "currently powers 1.4 billion agentic automations at organizations including PwC, IBM, Capgemini, and NVIDIA." Three deployment paths — open-source framework, AMP Cloud (managed SaaS), AMP Factory (self-hosted on AWS/Azure/GCP). Studio offers drag-and-drop, no-code workflow building. Native integrations: Gmail, Microsoft Teams, Notion, HubSpot, Salesforce, Slack, Zendesk. Best for teams needing role delegation at scale, Python-comfortable developers, or SOC 2-class compliance.

**The practical verdict:** "Paperclip gets you running in under fifteen minutes with no coding. CrewAI offers deeper programmatic control and a mature enterprise track record. Start with Paperclip if you're a solo operator or small team. Evaluate CrewAI AMP if your IT or engineering team is building production multi-agent systems with compliance requirements."

**Security callout, verbatim and load-bearing:**
> **Security note:** As of April 2026, security researchers have disclosed a high-severity vulnerability in OpenClaw (CVE-2026-33579) that allowed privilege escalation via the pairing mechanism. Patches have been released. Before connecting any OpenClaw instance to Paperclip, ensure you are running the latest patched version and that authentication is properly configured.

**What Paperclip can't do (yet) — five stated limits:**
1. **It's brand new.** Launched March 2026 → limited independent validation, evolving feature set, docs behind the code. "It's worth running in a test environment before connecting it to production agents."
2. **The Cliphub marketplace isn't live.** Pre-built org import is "coming soon"; org structures are built manually.
3. **It's self-hosted only.** No managed cloud. "The embedded database works well locally; scaling to dozens of agents across multiple companies may require more infrastructure planning."
4. **Budget enforcement is monthly, not real-time.** Auto-pause at 100% of monthly cap, soft warning at 80% — "But within a single heartbeat, an agent can still make expensive calls before the cap applies. Set conservative budgets while you're learning your agents' token patterns."
5. **Governance controls hiring, not behavior.** "Board approval is required to add agents to the org chart. What an individual agent does during a heartbeat is determined by its own system prompt and adapter runtime — you still need to design responsible agent instructions separately."

**A four-step onboarding ramp** (right now / today / this week / next week) — quickstart locally, connect one agent, watch one task flow end to end, add a second agent in a different function and observe goal alignment flowing down the hierarchy.

## Inconsistencies / open questions

- **The GitHub-star figures across the corpus do not agree, and each is a different date.** This source: 44.000 in under three weeks (April 2026). `rywalker-paperclip-research.web.md`: 53.487 → 69.955 between April and June 2026. `paperclip-open-source.web.md` (Paperclip's own site, August 2026): "74k+". Growth over time explains the spread, but any slide with a star count must carry its date and source. Prefer the vendor's own August figure or drop the number entirely.
- **Budget enforcement is described as a hard stop by Paperclip's own marketing** ("overruns are impossible, not just unlikely", `paperclip-budgets.web.md`) **and as monthly-granularity with intra-heartbeat leakage by this source.** This is the sharpest factual conflict in the corpus and a genuinely useful honesty beat for the talk: the cap holds at the month boundary, not inside a run. Both are dated — this observation is April 2026, the marketing page is August 2026 — so the gap may have closed. Unverified either way.
- **"Governance controls hiring, not behavior"** is the most important caveat in the entire Paperclip material and appears nowhere in Paperclip's own pages. It bounds what the governance story can honestly claim.
- The author is a newsletter publisher writing an "AI LESSON" with affiliate-adjacent framing, and openly says he is mid-build: "I'm building this same setup myself." Enthusiastic secondary source, not an evaluation.
- The source itself warns against relying on it: "Configuration details may evolve quickly — always verify steps against the official docs before following any third-party guide, including this one."
- Launch date "March 2026" here vs. `rywalker-paperclip-research.web.md` describing the project as "tres meses de vida" at analysis time — consistent, but neither is a primary record.
- The five-block model (Company / Agents / Issues / Heartbeats / Governance) is this author's synthesis, not necessarily Paperclip's own vocabulary; Paperclip's site organizes around four areas (task manager, org chart, training, agentic OS).

## Images / diagrams

Bytes are on disk in the companion folder. All four are newsletter furniture rather than explanatory diagrams; none is expected to carry a slide.

- `aienterprise-run-company-agents.web/images/run-company-ai-agents-paperclip.png`
  - Provenance: the issue's hero image, directly under the headline "Run a Company of AI Agents". Source: `media.beehiiv.com/…/run-company-ai-agents-paperclip.png`. Empty alt attribute.
  - <!-- pending: process_images -->
- `aienterprise-run-company-agents.web/images/rogue_agents_podcast.webp`
  - Provenance: promo image for the "Rogue Agents" podcast section (hosts Vera and Neuro, weekly enterprise-AI recap). Unrelated to Paperclip.
  - <!-- pending: process_images -->
- `aienterprise-run-company-agents.web/images/red_network_headshot_200x200.png`
  - Provenance: author sign-off headshot — "Your AI Sherpa, Mark R. Hinkle".
  - <!-- pending: process_images -->
- `aienterprise-run-company-agents.web/images/the_aie_network_nl_ww.png`
  - Provenance: The AIE Network footer logo.
  - <!-- pending: process_images -->

## Raw / preserved excerpts

> There's an old saying about the cobbler whose children have no shoes. I'm that cobbler.
>
> I publish a newsletter about AI tools. I write tutorials on agent automation. And until recently, I was managing my own AI agents the way most people manage their inbox — reactively, inconsistently, and with no real system behind it. I had an OpenClaw instance running here, a Claude Code session open there, a couple of scripts firing on cron jobs I'd half-forgotten about. Capable agents. Zero coordination. No shared mission. No way to see what anything was costing me at a glance.
>
> The irony wasn't lost on me.
>
> What I needed wasn't better agents. I already had those. What I needed was a management layer — something that gave my agents an org chart, a shared goal, a budget, and a reporting structure. Something that let me go from managing agents willy-nilly to actually running them like a company.

> That's exactly what Paperclip does. It launched in March 2026 and crossed 44,000 GitHub stars in under three weeks — one of the fastest-rising open-source AI repositories of the year — because it solved a problem many people had but couldn't name. It's an open source orchestration platform that sits above your existing agents — OpenClaw, Claude Code, Codex, Gemini, Cursor, whatever you're already running — and turns them into an organized workforce.

> Running one AI agent is easy. Running ten is chaos — unless you have a control plane. Paperclip is that control plane: open source, self-hosted, and built around the mental model of a company rather than a pile of scripts. This lesson walks through the design patterns for scaling from a single agent to a fully orchestrated AI workforce, introduces Paperclip's core mechanics, and shows you exactly which agents you can plug in and how.

**The Three Levels of Agent Management, verbatim:**

> Before touching Paperclip, it helps to understand where you are and where you're going. Agent management follows a natural progression — and most business professionals are stuck at Level 1.
>
> **Level 1 — Single-task agents (where most people are now)**
>
> One agent. One job. You prompt it, review the output, and move on. This works fine for isolated tasks: summarizing a report, drafting an email, generating code. The problem is that the agent has no memory of your business, no connection to your goals, and no accountability. Every session starts from zero.
>
> **Level 2 — Parallel specialized agents**
>
> Multiple agents, each owning a discrete function, running on a schedule. A Content Writer fires every four hours. An SEO Analyst runs every eight. A Social Manager every twelve. They don't directly collaborate, but they share a common goal hierarchy. This is where the value of specialization shows up — but coordination is still mostly manual without the right infrastructure.
>
> **Level 3 — Hierarchical orchestration (the full company model)**
>
> This is Paperclip's design target. A CEO agent interprets a company mission ("Build the #1 AI note-taking app to $1M MRR"), decomposes it into projects, assigns work down an org chart, and escalates blockers up to you — the human board. Every task at every level traces back to the mission. Agents know not just *what* to do, but *why* they're doing it.
>
> The mental model shift here is significant. You stop thinking "I'm prompting an AI" and start thinking "I'm managing a team." That reframe changes how you design workflows, assign responsibilities, and evaluate output.

**The five building blocks, verbatim:**

> **Company** — The top-level unit. You define a mission, set a monthly budget, and build an org below it. One Paperclip instance can run multiple companies with complete data isolation between them.
>
> **Agents (Employees)** — Every employee is an AI agent with a title, a reporting line, a description of its capabilities, a monthly spend budget, and a status (active, idle, running, error, paused, or terminated). Agents sit in a strict tree hierarchy — every agent reports to exactly one manager, except the CEO.
>
> **Issues (Tasks)** — The unit of work. Each issue has a title, description, status, priority, and one assignee. Issues nest under parent issues, creating a traceable chain back to the company goal. The status lifecycle runs: backlog → todo → in_progress → in_review → done. Only one agent can own a task at a time — enforced automatically to prevent duplicate work.
>
> **Heartbeats** — Agents don't run continuously. They wake on a trigger: a scheduled timer, a new task assignment, an @-mention in a ticket, or a manual invoke from the dashboard UI. Each heartbeat, the agent checks its assignments, picks up work, executes, and updates status. This is what keeps costs predictable and prevents runaway loops.
>
> **Governance** — You're the board. Certain actions require your approval before they execute: hiring new agents, the CEO's initial strategic plan, and major overrides. You can pause, resume, reassign, or terminate any agent at any time. Every action is logged in an immutable audit trail.

**The adapters, verbatim:**

> **Claude Local** (claude_local) — Runs Claude Code locally. Best for agents handling writing, research, code generation, or multi-step reasoning. A natural starting point if you're already in the Anthropic ecosystem.
>
> **Codex Local** (codex_local) — Runs OpenAI Codex CLI locally. The parallel option for engineering agents on OpenAI models.
>
> **Gemini Local** (gemini_local) — Runs Gemini CLI locally. Relevant for teams embedded in the Google Workspace ecosystem.
>
> **Cursor** (cursor) — Connects the Cursor IDE as an agent runtime. Good for development agents that need active file access during execution.
>
> **Process Adapter** (process) — Executes arbitrary shell commands. Use this for scripts, scheduled jobs, data pipelines, or any automation that doesn't require an LLM. This is your bridge from AI agents to traditional workflow tools.
>
> **HTTP Adapter** (http) — Sends webhook payloads to any external service or custom agent. Anything that can receive an HTTP request can become an employee in your Paperclip org. If you've built your own agent or need to connect a third-party service, this is your bridge.
>
> **OpenClaw Gateway** (openclaw_gateway) — Sends wake payloads to an OpenClaw instance via its gateway URL (the public or local address where your OpenClaw instance accepts incoming requests). This is the adapter I'm using as my foundation. If you're already running OpenClaw, Paperclip doesn't replace it — it wraps it in governance, giving your existing agent a boss, a budget, and a place in an org chart.

> Where Paperclip is a **control plane** (it manages agents regardless of how they were built), CrewAI is a **framework** (it defines how agents are constructed, what roles they play, and how they hand off work). The two are complementary: a CrewAI-built agent can connect into Paperclip via the HTTP adapter.

> **Budget enforcement is monthly, not real-time.** Paperclip auto-pauses agents at 100% of their monthly spend cap, with a soft warning at 80%. But within a single heartbeat, an agent can still make expensive calls before the cap applies. Set conservative budgets while you're learning your agents' token patterns.
>
> **Governance controls hiring, not behavior.** Board approval is required to add agents to the org chart. What an individual agent does during a heartbeat is determined by its own system prompt and adapter runtime — you still need to design responsible agent instructions separately.

> I'm building this same setup myself, moving from a collection of disconnected agents to a single coordinated dashboard. The infrastructure is free. The agents are ones you're probably already running. The missing piece — until now — was the management layer.
