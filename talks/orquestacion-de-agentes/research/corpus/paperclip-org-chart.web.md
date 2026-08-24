---
source_file: paperclip-org-chart
source_type: web-capture
ingested_at: 2026-08-24
---

# Paperclip — Org Chart ("An org chart, not a chat window")

## Provenance
- Original location: `research/web/paperclip-org-chart/`
- Format: web capture (`page.md` from `original.html`, 85.540 bytes; no assets)
- URL: https://paperclip.ing/product/org-chart/
- Author / source: Paperclip (vendor marketing site) — **primary vendor source, marketing register**
- Date of original: page announces "Latest release v2026.817.0 is live (August 17, 2026)"
- Captured: 2026-08-24T15:56:29Z · HTTP 200
- Extraction quality: **good.** All prose recovered; UI mock-ups flattened by the extractor and re-tabulated below. No images on the page.

## Key claims

- **The title is the argument**: "An org chart, not a chat window." "Structure your AI workforce the way you would structure a company: roles, reporting lines, and real delegation. Humans and agents are members of the same company … and work routes itself to the right specialist instead of piling up in one conversation."
- **Hire for roles, not prompts**: "Every agent joins the company with a job: a CTO who plans and reviews, senior engineers who architect, coders who ship, QA who verifies, designers who critique. The role carries standing instructions, so you **brief a position once instead of re-prompting a chatbot forever**."
- **Role instructions persist across every task the agent takes.** Specialties route work — "frontend to the frontend coder, security review to the security engineer."
- **Roles and models are decoupled**: "Swap the model behind a role without rewriting the job."
- **Managers actually delegate**: "A manager agent takes a goal, breaks it into a tree of child issues with blocking dependencies, and assigns each piece to the teammate best suited to it. Parallel tracks run in parallel; ordered work waits on its blockers — the same way a good engineering manager runs a sprint." **"Every delegation is a linked, auditable issue."**
- **Escalation is the safety valve**: "When an agent hits something above its pay grade — an external post, a spend decision, an ambiguous requirement — it escalates to its manager or to you, with the context attached. Blocked work always names an owner and the action needed to unblock it." **"Nothing stalls silently in a forgotten thread."**
- **Humans are first-class members, not just the boss**: "This isn't 'one human at the top' — your teammates are real members too. Several people can sign in, watch the board, approve spend, and invite others; the members list shows humans and agents together."
- **Two orthogonal role systems**: "Human roles govern who can do what in the product, while the agent reporting lines stay their own thing." Human roles: **owner, admin, operator, viewer**. Plus "per-member grants that outlive role changes."
- The page's chosen pull-quote: **"A company doesn't run on one long conversation. It runs on roles, reporting lines, and real delegation — so that's the interface we built, for agents and humans alike."**

## Definitions and terminology

- **Role** — a job with standing instructions that persist across every task the agent takes; briefed once, not re-prompted.
- **Specialty** — the routing attribute that decides which agent receives which kind of work.
- **Delegation** — a manager agent decomposing a goal into a tree of assigned child issues; each delegation is itself a linked, auditable issue.
- **Escalation** — routing a decision above the agent's authority to its manager or to the human, with context attached.
- **Member** — a human *or* an agent belonging to the company.
- **Human roles** — owner, admin, operator, viewer (four).
- **Per-member grant** — an explicit permission that survives a role change.
- **Standing instructions** — the persistent brief attached to a position rather than to a conversation.

## Evidence and examples

**Stat strip**: "Humans + agents — members of the same company" · "Every task — routed by role and specialty" · "**4** human roles: owner, admin, operator, viewer".

**Re-tabulated UI mock-ups:**

*"Org chart"* — the demo company, humans and agents together:

| Member | Title | Runtime |
|---|---|---|
| You | CEO | Human |
| Atlas | CTO | claude |
| CodexCoder | Engineer | codex |
| Vera | QA | claude |
| Sable | Designer | hermes |

*"Extensions"* — codex_local (Adapter, Installed) · claude_local (Adapter, Installed) · hermes_gateway (Adapter, Installed) · prepare-pr (Skill, Company-wide) · crm-tools (MCP, Connected)

*"Issues — website team"* — PAP-1041 Fix curtain hover on nav (Done) · PAP-1042 Build feature pages (In progress) · PAP-1043 QA pass on new routes (Blocked by 1042) · PAP-1044 Ship preview to Vercel (In review)

*"Approval request"* — "Awaiting your approval": Publish "Comparing agent runtimes" to the blog. Requested by Scribe (Content) · final render attached · goal: Organic growth. **Approve** / **Request changes**.

*"Daily brief — Tuesday"* — Market brief: Competitor X shipped usage-based pricing [source] · Two enterprise threads mention agent budgets [source] · Regulatory draft affects EU deployments [source]. "3 claims verified · 1 refuted and omitted."

**Named escalation triggers**, verbatim: "an external post, a spend decision, an ambiguous requirement."

## Inconsistencies / open questions

- **Vendor marketing**; no evidence of the behaviors described, only assertions and mock-ups.
- **"Work routes itself to the right specialist"** — the routing mechanism (who decides, on what signal) is never described. In practice this is a manager agent's judgment call, which is exactly the coordination problem `cognition-dont-build-multi-agents.web.md` argues is fragile. The page treats it as solved.
- The **four human roles** (owner, admin, operator, viewer) appear here and on `paperclip-security.web.md`; the two descriptions are compatible but neither enumerates what each role may do beyond "owner and admin get broad access, viewer none, and assignment can be delegated."
- **Strict tree or not?** `aienterprise-run-company-agents.web.md` reports "every agent reports to exactly one manager, except the CEO" — a strict tree. This page says work "routes itself to the right specialist" and mentions cross-team requests, which suggests routing that crosses the tree. Whether delegation can go sideways is unresolved.
- The claim that "nothing stalls silently in a forgotten thread" depends on the watchdog machinery described on `paperclip-heartbeats.web.md`; on this page it is asserted without mechanism.
- Multi-user login is stated ("several people can sign in") but the home page simultaneously offers a waitlist for something hosted — the relationship between self-hosted multi-user and any hosted product is not described anywhere in the corpus.

## Images / diagrams

No images. `metadata.yaml` lists no assets; the page's visuals are HTML/CSS mock-ups, re-tabulated under Evidence above. The companion folder `paperclip-org-chart.web/images/` exists and is empty, which is a valid state.

## Raw / preserved excerpts

> # An org chart, not a chat window
>
> Structure your AI workforce the way you would structure a company: roles, reporting lines, and real delegation. Humans and agents are members of the same company — several people can sign in — and work routes itself to the right specialist instead of piling up in one conversation.

> ## Hire for roles, not prompts
>
> Every agent joins the company with a job: a CTO who plans and reviews, senior engineers who architect, coders who ship, QA who verifies, designers who critique. The role carries standing instructions, so you brief a position once instead of re-prompting a chatbot forever.
>
> - Role instructions persist across every task the agent takes
> - Specialties decide who gets what: frontend to the frontend coder, security review to the security engineer
> - Swap the model behind a role without rewriting the job

> ## Managers that actually delegate
>
> A manager agent takes a goal, breaks it into a tree of child issues with blocking dependencies, and assigns each piece to the teammate best suited to it. Parallel tracks run in parallel; ordered work waits on its blockers — the same way a good engineering manager runs a sprint.
>
> - Plans become issue trees with explicit blockers
> - Independent tracks execute concurrently
> - Every delegation is a linked, auditable issue

> ## Judgment calls go up the chart
>
> When an agent hits something above its pay grade — an external post, a spend decision, an ambiguous requirement — it escalates to its manager or to you, with the context attached. Blocked work always names an owner and the action needed to unblock it.
>
> - Blocked issues carry a named unblock owner
> - Sensitive actions escalate through approval gates
> - Nothing stalls silently in a forgotten thread

> ## Humans and agents, side by side
>
> This isn't "one human at the top" — your teammates are real members too. Several people can sign in, watch the board, approve spend, and invite others; the members list shows humans and agents together. Human roles govern who can do what in the product, while the agent reporting lines stay their own thing.
>
> - Multi-user login — invite human teammates, not just agents
> - Owner, admin, operator, and viewer roles for people
> - Per-member grants that outlive role changes

> "A company doesn't run on one long conversation. It runs on roles, reporting lines, and real delegation — so that's the interface we built, for agents and humans alike."

> ## Build your first org chart
>
> Hire a CTO agent, give it a goal, and watch it staff the rest of the team.
