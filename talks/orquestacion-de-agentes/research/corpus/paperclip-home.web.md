---
source_file: paperclip-home
source_type: web-capture
ingested_at: 2026-08-24
---

# Paperclip — home page ("The app people use to manage AI agents for work")

## Provenance
- Original location: `research/web/paperclip-home/`
- Format: web capture (`page.md` from `original.html`, 487.666 bytes; 16 assets)
- URL: https://paperclip.ing/
- Author / source: Paperclip (vendor's own marketing site) — **primary vendor source, marketing register**
- Date of original: page announces "Latest release v2026.817.0 is live (August 17, 2026)"
- Captured: 2026-08-24T15:56:38Z · HTTP 200
- Extraction quality: **good with two known artifacts.** (1) The testimonial wall is an infinite-scroll marquee: the same eleven testimonials appear **five times** in `page.md`. Deduplicated below — each quote is recorded once. (2) Interactive UI mock-ups (org chart, heartbeat timeline, budget table, ticket thread) were flattened into run-on strings; they have been re-tabulated below without adding or dropping any token. No fallback to `original.html` was needed for the body — but a targeted hand-pass over `original.html` did recover two items `page.md` dropped (the corporate footer and a commented-out extension grid); both are recorded under Evidence.

## Key claims

- **The positioning line**: "A team of agents for every person. Paperclip is the app people use to manage AI agents for work."
- **The three-step operating model**: 01 Define the goal → 02 Hire the team → 03 Approve and run. ("Review the CEO's strategy. Set budgets. Hit go. Monitor from the dashboard.")
- **The tagline that reframes the job**: "Manage business goals, not pull requests."
- **Six named features**: Bring Your Own Agent, Org Chart, Goal Alignment, Cost Control, Ticket System, Governance.
- **The integration criterion**, twice stated: **"If it can receive a heartbeat, it's hired."**
- **Goal alignment is a four-level chain**: Mission → Project Goal → Agent Goal → Task. "Every piece of work is given context that traces back to the company mission. Your agents will know *what* to do and *why*."
- **Cost control is enforcement, not reporting**: "Every agent gets a monthly budget. When they hit it, they stop. Automatically. No runaway costs. No surprise bills. Hard limits, enforced by the system." Tracked per agent, per task, per project, per goal.
- **The ticket system is the audit substrate**: "You communicate with agents through tickets. Every instruction, every response, every tool call and decision is recorded with full tracing. Nothing happens in the dark." Three properties: structured tickets (owner, status, thread), full trace (every tool call, API request and decision point logged and visible), **immutable audit log** ("Append-only history. No edits, no deletions. Full accountability.").
- **Governance is framed as board authority**: "You operate as the board of directors. Agents can't hire new agents without your approval. The CEO can't execute a strategy you haven't reviewed. You can pause any agent, reassign any task, adjust any budget — at any time."
- **The line worth the whole governance section**: **"Autonomy is a privilege you grant, not a default."**
- **Heartbeats**: agents wake on a schedule, check their work and act; delegation flows up and down the org chart automatically; ticket assignments wake agents; cross-team requests delegate to the best agent for the job.
- **Open source**: MIT-licensed, self-hosted, no Paperclip account required. "Fork it, audit it, contribute back."
- **Multi-company**: "A single Paperclip deployment can run dozens of companies with complete data isolation between them. Useful for running separate ventures, testing strategies in parallel, or templating org configs for reuse."
- **The FAQ's own answer to "why not just point OpenClaw at Asana?"** names the real problem: "Agent orchestration has subtleties in how you coordinate who has work checked out, how to maintain sessions, monitoring costs, establishing governance — Paperclip does this for you."
- **A stated boundary on governance scope** (FAQ, and the honest one): "Paperclip has governance and control modules for what your agents can do to **modify Paperclip** — for example, hiring new agents is gated by Board approval by default. However, your agents are your own and you secure them however you want to."
- **`SKILL.md`** is named as the mechanism by which agents discover the context they need, and as self-service help for deploying to the cloud.

## Definitions and terminology

- **Heartbeat** — the wake signal; also the integration contract ("if it can receive a heartbeat, it's hired").
- **Board of directors** — the human's role: approves hires and strategy, overrides anything, pauses/resumes/reassigns/terminates.
- **Ticket** — the communication channel between human and agent, and simultaneously the audit record.
- **Immutable audit log** — append-only history; no edits, no deletions.
- **Adapter** — the connector between Paperclip and an agent runtime.
- **Goal chain** — Mission (◎) → Project Goal (◉) → Agent Goal (○) → Task (•).
- **Company / Project / Agent** — companies group work; Projects are groups of work; Agents "define what platform does the work and how".
- **Named runtimes shown as supported**: Claude, Codex, Gemini, Cursor, Hermes, OpenClaw, Pi, OpenCode. (Also Python scripts, shell commands, HTTP webhooks — "anything that can receive a heartbeat signal.")

## Evidence and examples

**The demo org chart** (re-tabulated from the flattened capture string "CEO Hermes CMO OpenClaw CTO Codex COO Claude Frontend Eng Cursor Backend Eng Claude"):

| Role | Runtime |
|---|---|
| CEO | Hermes |
| CMO | OpenClaw |
| CTO | Codex |
| COO | Claude |
| Frontend Eng | Cursor |
| Backend Eng | Claude |

**The demo budget table** (re-tabulated from "CEO Hermes $0 / $60 CMO OpenClaw $0 / $40 …"):

| Agent | Runtime | Used / Budget |
|---|---|---|
| CEO | Hermes | $0 / $60 |
| CMO | OpenClaw | $0 / $40 |
| CTO | Codex | $0 / $50 |
| COO | Claude | $0 / $30 |
| Frontend Eng | Cursor | $0 / $30 |
| Backend Eng | Claude | $0 / $30 |
| **Total** | | **$0 / $240** |

**The demo goal chain**, verbatim:
- ◎ **Mission** — Make $1mm ARR with the #1 AI note-taking app
- ◉ **Project Goal** — Ship collaboration features
- ○ **Agent Goal** — Implement real-time sync
- • **Task** — Write WebSocket handler for document updates

**The demo heartbeat timeline** (re-tabulated from the flattened "0h 4h 8h 12h 16h 20h 24h Copywriter every 4h …" string):

| Agent | Cadence | Work shown across the 24h band |
|---|---|---|
| Copywriter | every 4h | Draft blog post · Edit copy · Write newsletter · Social captions · Review drafts · Publish batch · Daily report |
| SEO Analyst | every 8h | Crawl audit · Keyword research · Rank tracking · Link report |
| Social Manager | every 12h | Schedule posts · Engage replies · Analytics review · **Urgent: Brand mention spike** |

**The demo ticket thread**, ticket **#1042 "Deploy updated pricing page" — In Progress**, participants CTO and You:

| When | Who | Message |
|---|---|---|
| 2 min ago | You | "Deploy the updated pricing page to production. Run tests first." |
| 1 min ago | CTO Agent | "Running test suite and staging deployment now. I'll promote to production once smoke tests pass." |
| just now | You | "Approved. Go ahead." |

Attached trace: `run_tests()` passed → `deploy_to_staging()` done → `smoke_test()` passed → `deploy_to_production()` running.

**Install command shown**: `npx paperclipai onboard --yes` (with an alternate "claude" tab whose content is `Please install paperclip https://paperclip.ing/llms.txt`).

**The eleven testimonials** (deduplicated; the marquee repeats them five times). These are the community-voice material — useful for a talk beat on how practitioners describe the shift, and the source of the quote the README also uses:

| Handle | Quote |
|---|---|
| Numman Ali (@nummanali) | "I've never seen an agent orchestration system that operates across all business functions And, neither have I seen one that has been built with great taste i.e. design and UX quality like Linear etc Paperclip seems to be special - no agent tie in either" |
| John Holloway (@JohnHolloway) | "Great for orchestrating a bunch of agents to do dev, content, social, marketing, qa, research, outreach, and anything else for an autonomous biz." |
| Diogo D (@DiogoTheReal) | "Been using it and works great!" |
| Logan (@logansaether) | "When I first started playing with openclaw this was the vision I had for where you could take Agents. Started to build my own, but it's nowhere near as polished as this. Everyone should go try Paperclip right now." |
| neo (@dnalor_x) | "Ok this blows everything out of the water! This is gonna be the interface of the future!" |
| **Resolver Vicky (@resolvervicky)** | **"OpenClaw is an employee, Paperclip is the company."** |
| JoelGG (@JoelGG) | "This is awesome! This replaces my mission control" |
| Wi_F_I (@Wi_F_I) | "been checking out Paperclip and it's pretty simple: it's a tool to organize and run work with AI agents instead of a bunch of separate automations it gives you org chart, goals, tasks, budgets and agent templates all in one place so you're not wiring everything from scratch" |
| alexander (@4tt4r) | "Just what I was looking for" |
| **yash (@yashns1)** | **"The framing here is what makes this interesting. Not 'here is an AI tool.' CEO hires a Coder. You approve it. The mental model is a company you are running, not a tool you are using. The shift from 'I am prompting an AI' to 'I am managing a team' changes how you think about what"** (truncated in source) |
| Evan Drake (@iamevandrake) | "The rise of autonomous companies is inevitable. I tested Paperclip today and it blew my mind. I suggest giving it a spin." |

**The FAQ in full** — nine questions, preserved verbatim in `Raw / preserved excerpts` below.

### Recovered by hand-pass on `original.html` (not present in `page.md`)

Two items the Markdown extractor dropped. Both were read directly out of `research/web/paperclip-home/original.html`.

**(a) The corporate entity.** The page footer carries **"© 2026 Paperclip Labs, Inc."** alongside "Open source. MIT License." The footer also links Blog, Changelog, Brand assets, Discord community, X / Twitter, About us, Careers, Newsroom, Contact, Terms of Service, Privacy, and a `CONTRIBUTING.md` on GitHub.

This matters well beyond bookkeeping: **`rywalker-paperclip-research.web.md` lists as a headline weakness that there is "no hay entidad comercial que dé soporte" and that leadership is "seudónimo y sin financiamiento."** An incorporated entity ("Paperclip Labs, Inc."), a careers page and a newsroom are evidence against at least the strongest form of that criticism. The analyst note is itself a non-verbatim reconstruction and may also predate incorporation. **Neither claim should go on a slide without a check of the live site — but the "no company behind it" line is now actively contested by primary evidence.**

**(b) An unreleased extension grid, disabled in the source.** The HTML contains a block commented out with the developer note **"Extension grid — commented out until we have real extensions"**, listing six planned extensions:

| Extension | Description |
|---|---|
| Slack Alerts | Get notified when agents need approval |
| **Cost Guardrails** | **Auto-pause agents exceeding budget** |
| GitHub Sync | Agents open PRs, you review |
| Custom Heartbeats | Define your own wake-up schedules |
| Webhook Bridge | Connect Paperclip to anything |
| Build Your Own | Write an extension in any language |

**This is unrendered, unshipped, self-described as not real yet.** It is recorded because of what it implies rather than what it promises: "Cost Guardrails — auto-pause agents exceeding budget" is listed here as a *future extension*, while `paperclip-budgets.web.md` sells auto-pause-at-cap as a shipped, core guarantee ("overruns are impossible, not just unlikely"). Read together with the April 2026 report that budget enforcement is monthly rather than real-time (`aienterprise-run-company-agents.web.md`), the commented block is a third, independent signal that **cost enforcement is less complete than the marketing claims**. It is also the reason the "Extensible, adaptable, open source" section of the live page shows no actual extensions.

**Do not cite either item as a public product claim** — (a) is a copyright line, (b) is disabled source code. Both are leads for verification, and (b) is a caution against over-claiming the budget guarantee.


## Inconsistencies / open questions

- **This is marketing copy from the vendor.** Everything is an unverified first-party claim. Where a claim matters to the talk's argument, prefer a corroborating record — and note that the only third-party corroboration in the corpus (`aienterprise-run-company-agents.web.md`, `rywalker-paperclip-research.web.md`) is itself either enthusiast commentary or a non-verbatim reconstruction.
- **Budget enforcement, restated**: the home page says "Hard limits, enforced by the system", the FAQ says "At 100% budget utilization the agent auto-pauses and new tasks are blocked. You get a soft warning at 80%." The FAQ's phrasing (pause + block new tasks) is compatible with the April 2026 observation in `aienterprise-run-company-agents.web.md` that an agent can still spend inside a heartbeat before the cap applies. The marketing headline overstates what the FAQ describes.
- **The governance scope is narrower than the headline.** "You're in charge. Approve hires. Approve strategy. Override anything." vs. the FAQ's "governance and control modules for what your agents can do to **modify Paperclip** … However, your agents are your own and you secure them however you want to." The second is the accurate one and matches the caveat in `aienterprise-run-company-agents.web.md`: governance gates hiring, not per-heartbeat behavior. **Any slide claiming Paperclip governs agent behavior would be an overreach.**
- **Waitlist vs. open source.** The hero offers "Join the waitlist" *or* "install the local version", while the rest of the page and every other Paperclip record insist it is MIT, self-hosted, "no Paperclip account required". A hosted offering appears to be forthcoming and is not described anywhere in the corpus.
- The testimonial wall is not evidence — self-selected, undated, unlinked, and repeated five times by the marquee.
- No pricing, no adoption numbers, no star count on this page (the "74k+" figure lives on `paperclip-open-source.web.md`).
- "Bring-your-own-ticket-system is on the roadmap" — so today the ticket system is Paperclip's own, and the governance/audit story is coupled to it. Relevant if the talk argues that tickets-as-governance is a portable idea rather than a product feature.

## Images / diagrams

Bytes are on disk in the companion folder. All 16 are avatars or runtime logos — no explanatory diagrams. The visual system that carries this page (org chart, heartbeat timeline, budget table, ticket thread) is rendered in HTML/CSS, not images, and has been re-tabulated above rather than captured as pixels.

**Testimonial avatars** — each is the `/testimonials/` portrait shown beside that handle's quote in the marquee (quotes tabulated under Evidence above).

- `paperclip-home.web/images/nummanali.jpg`
  - Provenance: testimonial avatar for Numman Ali (@nummanali).
  - <!-- pending: process_images -->
- `paperclip-home.web/images/JohnHolloway.jpg`
  - Provenance: testimonial avatar for John Holloway (@JohnHolloway).
  - <!-- pending: process_images -->
- `paperclip-home.web/images/DiogoTheReal.jpg`
  - Provenance: testimonial avatar for Diogo D (@DiogoTheReal).
  - <!-- pending: process_images -->
- `paperclip-home.web/images/logansaether.jpg`
  - Provenance: testimonial avatar for Logan (@logansaether).
  - <!-- pending: process_images -->
- `paperclip-home.web/images/dnalor_x.jpg`
  - Provenance: testimonial avatar for neo (@dnalor_x).
  - <!-- pending: process_images -->
- `paperclip-home.web/images/resolvervicky.jpg`
  - Provenance: testimonial avatar for Resolver Vicky (@resolvervicky).
  - <!-- pending: process_images -->
- `paperclip-home.web/images/JoelGG.jpg`
  - Provenance: testimonial avatar for JoelGG (@JoelGG).
  - <!-- pending: process_images -->
- `paperclip-home.web/images/Wi_F_I.jpg`
  - Provenance: testimonial avatar for Wi_F_I (@Wi_F_I).
  - <!-- pending: process_images -->
- `paperclip-home.web/images/4tt4r.jpg`
  - Provenance: testimonial avatar for alexander (@4tt4r).
  - <!-- pending: process_images -->
- `paperclip-home.web/images/yashns1.jpg`
  - Provenance: testimonial avatar for yash (@yashns1).
  - <!-- pending: process_images -->
- `paperclip-home.web/images/iamevandrake.jpg`
  - Provenance: testimonial avatar for Evan Drake (@iamevandrake).
  - <!-- pending: process_images -->

**Runtime / provider logos** — from the "Works with any agent" strip, where Claude, Cursor, Hermes, OpenClaw and Pi appear as text and these five as images.

- `paperclip-home.web/images/OpenAI-black-monoblossom.svg`
  - Provenance: OpenAI mark, light-theme variant, labelling the "Codex" entry in the "Works with any agent" strip. Alt: "OpenAI".
  - <!-- pending: process_images -->
- `paperclip-home.web/images/OpenAI-white-monoblossom.svg`
  - Provenance: OpenAI mark, dark-theme variant, labelling the "Codex" entry in the "Works with any agent" strip. Alt: "OpenAI".
  - <!-- pending: process_images -->
- `paperclip-home.web/images/google-gemini.svg`
  - Provenance: Gemini mark in the "Works with any agent" strip. Alt: "Gemini".
  - <!-- pending: process_images -->
- `paperclip-home.web/images/opencode-logo-light.svg`
  - Provenance: OpenCode mark, light-theme variant, in the "Works with any agent" strip. Alt: "OpenCode".
  - <!-- pending: process_images -->
- `paperclip-home.web/images/opencode-logo-dark.svg`
  - Provenance: OpenCode mark, dark-theme variant, in the "Works with any agent" strip. Alt: "OpenCode".
  - <!-- pending: process_images -->

## Raw / preserved excerpts

> # A team of agents for every person.
>
> Paperclip is the app people use to manage AI agents for work.
>
> [Join the waitlist] [or install the local version]

> ## Manage business goals, not pull requests.
>
> **01 Define the goal.** "Build the #1 AI note-taking app to $1mm ARR."
>
> **02 Hire the team.** CEO, CTO, engineers, designers, marketers — any agent, any provider.
>
> **03 Approve and run.** Review the CEO's strategy. Set budgets. Hit go. Monitor from the dashboard.

**The six features, verbatim:**

> **Bring Your Own Agent** — Any agent, any runtime, one org chart. If it can receive a heartbeat, it's hired.
>
> **Org Chart** — Hierarchies, roles, reporting lines. Your agents have a boss, a title, and a job description.
>
> **Goal Alignment** — Every task traces back to the mission. Agents know what to do and why.
>
> **Cost Control** — Monthly budgets per agent. When they hit the limit, they stop. No runaway costs.
>
> **Ticket System** — Every conversation traced. Every decision explained. Full tool-call tracing and audit log.
>
> **Governance** — You're in charge. Approve hires, override strategy, pause or terminate any agent at any time.

> ## Bring your own agent.
>
> Your Claude, Cursor, and Codex, organized under one org structure, pointed at one goal. If it can receive a heartbeat, it's hired.
>
> Works with any agent: Claude · Codex · Gemini · Cursor · Hermes · OpenClaw · Pi · OpenCode

> ## Keep your agents aligned on the goal.
>
> Every piece of work is given context that traces back to the company mission. Your agents will know *what* to do and *why*.
>
> Paperclip's `SKILL.md` means your agents know how to discover the context they need.

> ## Heartbeats keep the lights on.
>
> - Agents wake up on a schedule, check their work, and act.
> - Delegation flows up and down the org chart automatically.
> - Ticket assignments wake agents to work.
> - Cross-team requests delegate to the best agent for the job.

> ## Know what every agent costs. Control what every agent spends.
>
> Every agent gets a monthly budget. When they hit it, they stop. Automatically. No runaway costs. No surprise bills. Hard limits, enforced by the system.
>
> Track costs per agent, per task, per project, per goal. See which agents are expensive, which tasks burn tokens, which projects are over budget.

> ## Every conversation traced. Every decision explained.
>
> You communicate with agents through tickets. Every instruction, every response, every tool call and decision is recorded with full tracing. Nothing happens in the dark.
>
> - **Structured tickets** Every task is a ticket with a clear owner, status, and thread.
> - **Full trace** Every tool call, API request, and decision point is logged and visible.
> - **Immutable audit log** Append-only history. No edits, no deletions. Full accountability.

> ## Extensible, adaptable, open source.
>
> Paperclip is built to be extended. Add capabilities through extensions, adapt it to your stack, and own every line of the code that runs your AI workforce.
>
> **Extensible** — Drop-in extensions add new capabilities without touching core code.
> **Adaptable** — Works with any LLM provider, any tool stack, any deployment target.
> **Open Source** — MIT-licensed. Fork it, audit it, contribute back.

> ## You're in charge.
>
> Approve hires. Approve strategy. Override anything.
>
> You operate as the board of directors. Agents can't hire new agents without your approval. The CEO can't execute a strategy you haven't reviewed. You can pause any agent, reassign any task, adjust any budget — at any time.
>
> You have full control over every agent in the org. Autonomy is a privilege you grant, not a default.
>
> Pause. Resume. Override. Reassign. Terminate.

**The full FAQ, verbatim:**

> **How is Paperclip different from agents like OpenClaw or Claude Code?**
> Paperclip uses those agents. It orchestrates them into a team — with org charts, budgets, goals, governance, and accountability.
>
> **Can I use my existing agents?**
> Yes. Paperclip is unopinionated about agent runtimes. Your agents can be Claude Code sessions, OpenClaw bots, Python scripts, shell commands, HTTP webhooks — anything that can receive a heartbeat signal. Adapters connect Paperclip to whatever execution environment you use.
>
> **What happens when an agent hits its budget limit?**
> At 100% budget utilization the agent auto-pauses and new tasks are blocked. You get a soft warning at 80%. As the board, you can override the limit at any time and resume the agent.
>
> **How do I keep agents from doing things I don't want?**
> Paperclip has governance and control modules for what your agents can do to modify Paperclip — for example, hiring new agents is gated by Board approval by default. However, your agents are your own and you secure them however you want to.
>
> **Do agents run continuously?**
> By default, Paperclip runs your agents on scheduled heartbeats and/or notifications like being assigned a task or @-mentioned. But your agent is your own — you're free to hook a continuous agent like OpenClaw into Paperclip.
>
> **Why should I use Paperclip instead of just pointing my OpenClaw to Asana or Trello?**
> Agent orchestration has subtleties in how you coordinate who has work checked out, how to maintain sessions, monitoring costs, establishing governance — Paperclip does this for you. Bring-your-own-ticket-system is on the roadmap.
>
> **What does a typical setup look like?**
> You can run Paperclip as a local instance or a remote deploy. Locally, a single Node.js process automatically sets up and maintains an embedded Postgres and data in local files. When you're ready for the cloud, Paperclip makes that easy too — your agents can help using Paperclip's provided SKILL.md. Then you configure Projects (groups of work) and Agents (which define what platform does the work and how). You set up tasks and the agents take care of the rest.
>
> **Can I run multiple companies?**
> Yes. A single Paperclip deployment can run dozens of companies with complete data isolation between them. Useful for running separate ventures, testing strategies in parallel, or templating org configs for reuse.
>
> **Is Paperclip open source?**
> Yes. MIT licensed, self-hosted, no Paperclip account required. Interactive setup walks you through database configuration and creating your first agent team. Run it locally with the embedded database or point it at your own Postgres.

> ## Hire a team of agents in one command.
>
> `$ npx paperclipai onboard --yes`
>
> Open source. Self-hosted. Interactive setup walks you through installation and first agent team. No Paperclip account required. No agents installed automatically.
