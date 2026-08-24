---
source_file: paperclip-tasks
source_type: web-capture
ingested_at: 2026-08-24
---

# Paperclip — Tasks, Plans & Goals ("Work agents own end to end")

## Provenance
- Original location: `research/web/paperclip-tasks/`
- Format: web capture (`page.md` from `original.html`, 88.778 bytes; no assets)
- URL: https://paperclip.ing/product/tasks/
- Author / source: Paperclip (vendor marketing site) — **primary vendor source, marketing register**
- Date of original: page announces "Latest release v2026.817.0 is live (August 17, 2026)"
- Captured: 2026-08-24T15:56:29Z · HTTP 200
- Extraction quality: **good.** All prose recovered; the animated UI mock-ups were flattened into run-on strings and are re-tabulated below. No images on the page.
- **This is the single most on-topic Paperclip page for the talk's thesis** — tickets as the coordination *and* governance primitive.

## Key claims

- **The unit of work is a ticket an agent owns**: "The unit of work in Paperclip is a task an agent owns — with a status, blockers, a thread, and a definition of done. Plans decompose into task trees, every task ladders up to a goal, and nothing closes until it is verified."
- **The section title that is the talk's thesis in five words**: **"Tickets with owners, not messages with vibes."**
- **Every task has exactly one accountable agent**, a live status, and a thread that *doubles as the record*. "Agents update their tickets the way you wish your teammates did: what happened, where the work is, what's next, with links."
- **Statuses must mean something**: in progress, blocked, in review, done. "Blocked tasks name the owner and the unblock action." "Threads written for the human reading them later."
- **Plans become trees**: "Approve a plan and it fans out into child issues with blocking dependencies — ordered where order matters, parallel where it doesn't. The tree is the project view: you can see exactly which branch is moving and which is waiting on what." Progress rolls up the tree automatically.
- **Goals give work its *why***: a company goal decomposes into per-team sub-goals; "Each agent sees its slice and cites the goal a task serves when it takes it, so effort stays pointed at an outcome instead of drifting into busywork." **"Orphaned work — effort serving no goal — gets flagged."**
- **Done is adjudicated, not self-reported**: "Agents hand finished work to QA with acceptance criteria; QA verifies with tests, screenshots, or a repro before anything closes. Review gates route code to reviewers and content to approvers. **'Done' is a verdict, not a self-report.**"
- **Evidence is attached**: tests, screenshots, links. Review paths differ for code, content and plans.
- **Drift is detected on a cadence, not discovered at the end**: "Agents review progress against goals on a cadence you set, and write up what moved, what stalled, and what they recommend. **Misalignment shows up in a Tuesday report, not a quarter-end retrospective.**" With "Recommendations, not just dashboards" and a "History of every goal edit and re-scope."
- The pull-quote the page chooses to close on: **"'Done' is a verdict, not a self-report. Every task has one owner, a status that means something, and a thread that reads like the record it is."**

## Definitions and terminology

- **Task / ticket** — the unit of work: one accountable owner, a status, blockers, a thread, a definition of done.
- **Definition of done** — the acceptance criteria a task must satisfy before closing.
- **Plan** — an approved document that fans out into a tree of child issues with explicit blocked-by relationships.
- **Task tree** — the project view; ordered where order matters, parallel where it does not; progress rolls up.
- **Goal ladder** — Company goal → per-team sub-goals → the goal an agent cites when taking a task.
- **Orphaned work** — effort serving no goal; flagged automatically.
- **Review gate** — routing of finished work to a reviewer (code) or approver (content or plans).
- **QA handoff** — the transfer of finished work with acceptance criteria, verified by tests, screenshots or a repro.
- **Goal review** — a scheduled write-up of what moved, what stalled and what is recommended.

## Evidence and examples

**Re-tabulated UI mock-ups** (verbatim content, un-flattened):

*"Issues — website team"*

| Key | Title | Status |
|---|---|---|
| PAP-1041 | Fix curtain hover on nav | Done |
| PAP-1042 | Build feature pages | In progress |
| PAP-1043 | QA pass on new routes | Blocked by 1042 |
| PAP-1044 | Ship preview to Vercel | In review |

Stat strip beside it: **1** owner accountable for every task · **Trees** — plans decompose into blocked work · **Done** — means verified, not "responded".

*"Support queue"* (the demo support board)

| Account | Subject | State |
|---|---|---|
| acme.co | SSO login loop after update | Bug filed |
| northwind | How do budget caps work? | Draft ready |
| globex | Refund request — annual plan | Escalated |
| initech | Duplicate of #4821 | Merged |

*"Org chart"* — You (CEO · Human) · Atlas (CTO · claude) · CodexCoder (Engineer · codex) · Vera (QA · claude) · Sable (Designer · hermes)

*"Goals — Q3"*

| Level | Item | Progress |
|---|---|---|
| Company goal | Grow weekly active installs 20% | 64% |
| Sub-goal | Ship comparison pages — Content team | |
| Sub-goal | Cut install friction — Eng team | |
| Sub-goal | Weekly changelog cadence — Atlas | |

*"Approval request"* — "Awaiting your approval": **Publish "Comparing agent runtimes" to the blog.** "Requested by Scribe (Content) · final render attached · goal: Organic growth." Actions offered: **Approve** / **Request changes**. — Note that the request carries three things at once: the artifact, the requester, and *the goal it serves*.

*"Daily brief — Tuesday"* — "Market brief: what changed since Monday": Competitor X shipped usage-based pricing [source] · Two enterprise threads mention agent budgets [source] · Regulatory draft affects EU deployments [source]. Footer: **"3 claims verified · 1 refuted and omitted."** — the page's compact illustration of evidence-backed reporting.

## Inconsistencies / open questions

- **Vendor marketing.** Everything is a first-party claim; no screenshots of a real deployment, no customer evidence.
- **"Nothing closes until it is verified" is the strongest claim on the page and the least substantiated.** Who or what is "QA" — another agent, a human, a test harness — varies across the copy (the org chart shows "Vera · QA · claude", i.e. an agent verifying an agent). **An agent QA-ing another agent is not the same governance guarantee as a human gate**, and the page does not distinguish them. This matters for the talk: the audit story is strong, the *independent-verification* story is weaker than the copy implies.
- Relatedly: `aienterprise-run-company-agents.web.md` reports the issue lifecycle as `backlog → todo → in_progress → in_review → done`, while this page names "in progress, blocked, in review, done". `blocked` vs. `backlog`/`todo` — the two lists are not the same and neither is authoritative.
- "Orphaned work gets flagged" implies an automatic detector; the mechanism is not described anywhere in the corpus.
- The "Daily brief" widget's "3 claims verified · 1 refuted and omitted" is a mock-up, not a measurement.
- Review-gate routing ("code to reviewers and content to approvers") is asserted; the configuration surface is described on `paperclip-governance.web.md` in equally general terms.

## Images / diagrams

No images. `metadata.yaml` lists no assets; the page's visuals are HTML/CSS mock-ups, re-tabulated under Evidence above. The companion folder `paperclip-tasks.web/images/` exists and is empty, which is a valid state.

## Raw / preserved excerpts

> # Work agents own end to end
>
> The unit of work in Paperclip is a task an agent owns — with a status, blockers, a thread, and a definition of done. Plans decompose into task trees, every task ladders up to a goal, and nothing closes until it is verified.

> ## Tickets with owners, not messages with vibes
>
> Every task has one accountable agent, a live status, and a thread that doubles as the record. Agents update their tickets the way you wish your teammates did: what happened, where the work is, what's next, with links.
>
> - Statuses that mean something: in progress, blocked, in review, done
> - Blocked tasks name the owner and the unblock action
> - Threads written for the human reading them later

> ## Plans become trees, trees become progress
>
> Approve a plan and it fans out into child issues with blocking dependencies — ordered where order matters, parallel where it doesn't. The tree is the project view: you can see exactly which branch is moving and which is waiting on what.
>
> - Child issues with explicit blocked-by relationships
> - Parallel tracks run concurrently across agents
> - Progress rolls up the tree automatically

> ## Every task ladders up to a goal
>
> Set a company goal — grow installs, cut the support backlog, ship the migration — and managers decompose it into sub-goals for their teams. Each agent sees its slice and cites the goal a task serves when it takes it, so effort stays pointed at an outcome instead of drifting into busywork.
>
> - Company goals decompose into per-team sub-goals
> - Agents cite the goal a task serves when they take it
> - Orphaned work — effort serving no goal — gets flagged

> ## Done goes through QA, not past it
>
> Agents hand finished work to QA with acceptance criteria; QA verifies with tests, screenshots, or a repro before anything closes. Review gates route code to reviewers and content to approvers. "Done" is a verdict, not a self-report.
>
> - QA handoffs with explicit acceptance criteria
> - Evidence attached: tests, screenshots, links
> - Review paths for code, content, and plans

> ## Drift gets caught, not discovered
>
> Agents review progress against goals on a cadence you set, and write up what moved, what stalled, and what they recommend. Misalignment shows up in a Tuesday report, not a quarter-end retrospective.
>
> - Scheduled goal reviews with movement and blockers
> - Recommendations, not just dashboards
> - History of every goal edit and re-scope

> "'Done' is a verdict, not a self-report. Every task has one owner, a status that means something, and a thread that reads like the record it is."

> ## Give your agents real tickets
>
> Assign one issue and watch it get carried to done.
