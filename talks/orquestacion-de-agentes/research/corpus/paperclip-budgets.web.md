---
source_file: paperclip-budgets
source_type: web-capture
ingested_at: 2026-08-24
---

# Paperclip — Budgets & Costs ("Every agent has a budget. Every task has a receipt.")

## Provenance
- Original location: `research/web/paperclip-budgets/`
- Format: web capture (`page.md` from `original.html`, 79.572 bytes; no assets)
- URL: https://paperclip.ing/product/budgets/
- Author / source: Paperclip (vendor marketing site) — **primary vendor source, marketing register**
- Date of original: page announces "Latest release v2026.817.0 is live (August 17, 2026)"
- Captured: 2026-08-24T15:56:31Z · HTTP 200
- Extraction quality: **good.** All prose recovered; UI mock-ups flattened and re-tabulated below. No images on the page.

## Key claims

- **The headline analogy, and the best cost line in the corpus**: **"AI spend should look like payroll, not like a surprise."**
- Every agent has a budget with a hard cap; every task is metered; costs roll up in real time. **"Overruns are impossible, not just unlikely."**
- **A budget is enforcement, not a dashboard**: "When an agent reaches its cap it stops, marks its work with a clear state, and asks for more — **it cannot quietly keep spending**. Set caps per agent, per team, or per project."
  - "Hard stops at the cap, with graceful hand-off"
  - **"Top-ups are an approval, not a config edit"** — raising a cap is itself a governed decision.
  - "Burn-rate alerts before the stop, not after"
- **Cost attribution follows the work**: "Costs attach to tasks, tasks attach to goals — so you can answer 'what did the migration cost us in AI spend?' the same way you'd answer it for cloud spend. By agent, by model, by week, by outcome." Model-level breakdown; export-friendly for finance close.
- **Cheap work goes to cheap models**: "Because roles and adapters are separate, you can staff mechanical work on inexpensive models and reserve frontier models for judgment. The budget page tells you when a role is over- or under-provisioned for what it actually does." Per-role model assignment with cost history; **"Spend follows value, not habit."**
- **Stat strip**: "**Hard** caps — agents stop at the limit" · "**Live** roll-ups by agent, team, and goal" · "**Per-task** receipts attached to the work."
- The page's chosen pull-quote: **"AI spend should look like payroll: a number you set, a cap that actually holds, and a receipt attached to every piece of work."**

## Definitions and terminology

- **Budget** — an enforced spending cap, set per agent, per team or per project.
- **Hard cap** — the limit at which the agent stops, marks its work with a clear state, and asks for more.
- **Graceful hand-off** — the state transition at the cap, so the work is parked rather than abandoned.
- **Top-up** — raising a cap; framed as an approval, not a configuration change.
- **Burn-rate alert** — a warning issued before the stop.
- **Receipt** — the per-task cost record attached to the work.
- **Roll-up** — cost aggregation by agent, goal, model, week or outcome.
- **Over-/under-provisioned role** — a role whose assigned model is more or less capable than the work requires.

## Evidence and examples

**Re-tabulated UI mock-ups:**

*"Budgets — July"* — the page's hero widget:

| Agent | Function | Used / Cap | Utilization |
|---|---|---|---|
| Atlas | CTO | $186 / $300 | 62% |
| CodexCoder | Eng | $184 / $250 | 74% |
| Vera | QA | $57 / $150 | 38% |
| Scribe | Content | $91 / $100 | **91%** |

(Utilization column computed from the figures, not present in the source. Scribe is shown past the 80% soft-warning threshold documented on `paperclip-home.web.md`.)

*"Approval request"* — Awaiting your approval: Publish "Comparing agent runtimes" to the blog. Requested by Scribe (Content) · final render attached · goal: Organic growth. **Approve** / **Request changes**.

*"Daily brief — Tuesday"* — Competitor X shipped usage-based pricing [source] · Two enterprise threads mention agent budgets [source] · Regulatory draft affects EU deployments [source]. "3 claims verified · 1 refuted and omitted."

*"Extensions"* — codex_local (Adapter, Installed) · claude_local (Adapter, Installed) · hermes_gateway (Adapter, Installed) · prepare-pr (Skill, Company-wide) · crm-tools (MCP, Connected)

**The worked question the page poses** — "what did the migration cost us in AI spend?" — is the most business-audience-ready cost framing available: it maps AI spend onto a question finance already knows how to ask about cloud.

## Inconsistencies / open questions

- **"Overruns are impossible, not just unlikely" is the single most falsifiable claim on the Paperclip site, and the corpus contains a direct contradiction.** `aienterprise-run-company-agents.web.md` (April 2026): "Budget enforcement is monthly, not real-time… within a single heartbeat, an agent can still make expensive calls before the cap applies. Set conservative budgets while you're learning your agents' token patterns." Paperclip's own FAQ is also softer than this page: "At 100% budget utilization the agent auto-pauses and **new tasks are blocked**" — pausing between units of work, not mid-call.
  **The honest formulation for a slide: the cap holds at the task boundary, not inside a running call.** Four months separate the two sources, so the gap may have narrowed; nothing in the corpus verifies either way.
- **Vendor marketing.** No pricing, no benchmark, no customer cost data. The dollar figures in the widget are illustrative.
- "Live roll-ups" and "real time" sit awkwardly beside the monthly-granularity report; whether *metering* is live while *enforcement* is periodic is not stated.
- "Top-ups are an approval, not a config edit" is a genuinely interesting governance property — the budget increase is itself gated — but appears only here.
- The cheap-model/frontier-model split is presented as a cost tactic; `paperclip-bring-your-own-agent.web.md` attributes the same advice to the docs ("a capable model for the CEO, cheaper models for workers"). No data supports the savings.
- Nothing addresses spend by *humans* approving expensive work, or the cost of the orchestration layer itself — which `anthropic-multi-agent-research.web.md` quantifies at ~15× chat token usage for multi-agent systems. **That 15× figure is the number a cost-conscious audience will actually want, and it comes from the Anthropic record, not from Paperclip.**

## Images / diagrams

No images. `metadata.yaml` lists no assets; the page's visuals are HTML/CSS mock-ups, re-tabulated under Evidence above. The companion folder `paperclip-budgets.web/images/` exists and is empty, which is a valid state.

## Raw / preserved excerpts

> # Every agent has a budget. Every task has a receipt.
>
> AI spend should look like payroll, not like a surprise. Paperclip gives each agent a budget with a hard cap, meters every task, and rolls costs up in real time — overruns are impossible, not just unlikely.

> ## Caps that actually cap
>
> A budget in Paperclip is enforcement, not a dashboard. When an agent reaches its cap it stops, marks its work with a clear state, and asks for more — it cannot quietly keep spending. Set caps per agent, per team, or per project.
>
> - Hard stops at the cap, with graceful hand-off
> - Top-ups are an approval, not a config edit
> - Burn-rate alerts before the stop, not after

> ## Know what every outcome cost
>
> Costs attach to tasks, tasks attach to goals — so you can answer "what did the migration cost us in AI spend?" the same way you'd answer it for cloud spend. By agent, by model, by week, by outcome.
>
> - Cost roll-ups by agent, goal, and time window
> - Model-level breakdown for adapter tuning
> - Export-friendly for finance close

> ## Cheap work goes to cheap models
>
> Because roles and adapters are separate, you can staff mechanical work on inexpensive models and reserve frontier models for judgment. The budget page tells you when a role is over- or under-provisioned for what it actually does.
>
> - Per-role model assignment with cost history
> - Spot roles where a cheaper model would do
> - Spend follows value, not habit

> "AI spend should look like payroll: a number you set, a cap that actually holds, and a receipt attached to every piece of work."

> ## Put AI spend on payroll
>
> Budgets, caps, and receipts from the first agent you hire.
