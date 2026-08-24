---
source_file: paperclip-heartbeats
source_type: web-capture
ingested_at: 2026-08-24
---

# Paperclip — Heartbeats ("Agents that work between your prompts")

## Provenance
- Original location: `research/web/paperclip-heartbeats/`
- Format: web capture (`page.md` from `original.html`, 80.543 bytes; no assets)
- URL: https://paperclip.ing/product/heartbeats/
- Author / source: Paperclip (vendor marketing site) — **primary vendor source, marketing register**
- Date of original: page announces "Latest release v2026.817.0 is live (August 17, 2026)"
- Captured: 2026-08-24T15:56:30Z · HTTP 200
- Extraction quality: **good.** All prose recovered; UI mock-ups flattened and re-tabulated below. No images on the page.

## Key claims

- **The heartbeat is what makes an agent a coworker rather than a chat session**: "A heartbeat wakes every agent on its own cadence — when work is assigned, when a comment lands, when a blocker clears, or simply because time passed. **Progress continues overnight, not just while you type.**"
- **Wakes, not waits**: "Agents don't poll and they don't idle. An issue assignment, a new comment, a cleared blocker, or a scheduled tick wakes exactly the agent that owns the work, **with the change that triggered the wake in hand**. The agent acts on it in the same heartbeat."
  - Event wakes: assigned, commented, unblocked, review requested.
  - Scheduled heartbeats for routines and standing jobs.
  - **"Wake payloads carry the delta, so no time is lost re-reading history."** — the mechanism that keeps a heartbeat cheap.
- **Watchdogs supervise long runs**: "Long-running tasks get a watchdog: if a run stalls, loops, or dies quietly, the watchdog notices, diagnoses the stop point, and either restarts the work or escalates with a precise report. **You stop being the person who checks whether the thing is still running.**"
  - Stall and loop detection on every tracked run.
  - Automatic restarts for transient failures.
  - **"Escalations name the exact stop point, not just 'it failed'."**
- **Every wake must leave durable progress**: "Each wake ends with durable progress: a commit, a comment, a document, or a clearly-marked blocker with an owner. When you open the board in the morning, **you read what happened — you don't reconstruct it**."
  - "Task threads double as the audit log."
  - "Progress comments written for humans, with links."
  - "Blocked work surfaces in one inbox with next actions."
- **Stat strip**: "**24/7** work continues without you online" · "**Event-driven** wakes fire the moment work lands" · "**Every run** ends in progress or a named blocker."
- The page's chosen pull-quote: **"Progress shouldn't require your presence. An agent with real work should wake up, do it, and leave a trail — whether or not anyone is watching."**

## Definitions and terminology

- **Heartbeat** — a wake on a cadence: event-driven or scheduled. The same word is the platform's integration criterion elsewhere ("if it can receive a heartbeat, it's hired").
- **Wake** — a single activation of an agent, carrying the triggering change.
- **Wake payload / delta** — the change that caused the wake, handed to the agent so it need not re-read history.
- **Event wake** — assigned · commented · unblocked · review requested.
- **Scheduled heartbeat** — a timed tick for routines and standing jobs.
- **Watchdog** — the supervisor of a long-running task: detects stalls and loops, diagnoses the stop point, restarts or escalates.
- **Durable progress** — the required outcome of a wake: a commit, a comment, a document, or a clearly-marked blocker with a named owner.
- **Named blocker** — a stopped state that carries an owner and a next action.

## Evidence and examples

**Re-tabulated UI mock-ups:**

*"Activity — overnight"* — the page's hero widget and the corpus's best single illustration of unattended coordinated work:

| Time | Event |
|---|---|
| 02:10 | `issue_assigned` · picked up PAP-1041 |
| 02:14 | implemented fix, tests passing |
| 02:19 | opened PR #212, handed to QA |
| 02:31 | QA verified · screenshots attached |
| 07:00 | heartbeat · daily brief drafted |

Note what this sequence encodes: an event wake starts the work (02:10), the agent completes and hands off (02:19), a *different* agent verifies with evidence (02:31), and a *scheduled* heartbeat produces the morning report (07:00). Assignment → work → verification → report, unattended, with a timestamped record.

*"Support queue"* — acme.co: SSO login loop after update (Bug filed) · northwind: How do budget caps work? (Draft ready) · globex: Refund request — annual plan (Escalated) · initech: Duplicate of #4821 (Merged)

*"Issues — website team"* — PAP-1041 Fix curtain hover on nav (Done) · PAP-1042 Build feature pages (In progress) · PAP-1043 QA pass on new routes (Blocked by 1042) · PAP-1044 Ship preview to Vercel (In review)

*"Daily brief — Tuesday"* — Competitor X shipped usage-based pricing [source] · Two enterprise threads mention agent budgets [source] · Regulatory draft affects EU deployments [source]. "3 claims verified · 1 refuted and omitted."

**The demo cadences** documented on `paperclip-home.web.md` pair with this page: Copywriter every 4h, SEO Analyst every 8h, Social Manager every 12h — plus an out-of-band "Urgent: Brand mention spike."

## Inconsistencies / open questions

- **Vendor marketing.** No evidence, no reliability figures, no description of what happens when a watchdog itself fails.
- **The heartbeat is simultaneously sold as a productivity feature (24/7 progress) and, elsewhere in the corpus, as the cost-control mechanism.** `aienterprise-run-company-agents.web.md`: "This is what keeps costs predictable and prevents runaway loops." This page never mentions cost. The two readings are compatible — bounded wake-ups bound spend — but the tension is real: **the same knob that buys you overnight progress is the one that bounds your bill**, and turning it up costs money. That trade is not acknowledged on any Paperclip page.
- **"Agents don't poll and they don't idle"** vs. "scheduled heartbeats … or simply because time passed" — a scheduled tick with nothing to do *is* a poll. The distinction being drawn is about the wake payload (delta in hand) rather than about scheduling.
- **Watchdog loop detection** is the most technically interesting claim and the least specified: how a stall or loop is distinguished from slow legitimate work is not described.
- "Every run ends in progress or a named blocker" is an invariant claim; nothing describes what enforces it, or what happens when an agent's runtime crashes without writing either.
- **The overnight-activity widget shows an agent QA-ing another agent's work** (02:31 "QA verified"), which is the same unexamined point flagged on `paperclip-tasks.web.md`: agent-verified is not human-verified, and the copy does not distinguish them.
- Relationship to `cognition-dont-build-multi-agents.web.md`: the heartbeat model is essentially *asynchronous handoff between agents with state persisted in the ticket*. Cognition's objection — that parallel agents act on conflicting implicit decisions — is partly answered by making the ticket thread the shared context, and partly not answered at all, since two agents woken on the same tree still cannot see each other's in-flight reasoning. Worth pressing on if the talk stages the two views against each other.

## Images / diagrams

No images. `metadata.yaml` lists no assets; the page's visuals are HTML/CSS mock-ups, re-tabulated under Evidence above. The companion folder `paperclip-heartbeats.web/images/` exists and is empty, which is a valid state.

## Raw / preserved excerpts

> # Agents that work between your prompts
>
> A heartbeat wakes every agent on its own cadence — when work is assigned, when a comment lands, when a blocker clears, or simply because time passed. Progress continues overnight, not just while you type.

> ## Wakes, not waits
>
> Agents don't poll and they don't idle. An issue assignment, a new comment, a cleared blocker, or a scheduled tick wakes exactly the agent that owns the work, with the change that triggered the wake in hand. The agent acts on it in the same heartbeat.
>
> - Event wakes: assigned, commented, unblocked, review requested
> - Scheduled heartbeats for routines and standing jobs
> - Wake payloads carry the delta, so no time is lost re-reading history

> ## Watchdogs babysit the long runs
>
> Long-running tasks get a watchdog: if a run stalls, loops, or dies quietly, the watchdog notices, diagnoses the stop point, and either restarts the work or escalates with a precise report. You stop being the person who checks whether the thing is still running.
>
> - Stall and loop detection on every tracked run
> - Automatic restarts for transient failures
> - Escalations name the exact stop point, not just "it failed"

> ## Every heartbeat leaves a trail
>
> Each wake ends with durable progress: a commit, a comment, a document, or a clearly-marked blocker with an owner. When you open the board in the morning, you read what happened — you don't reconstruct it.
>
> - Task threads double as the audit log
> - Progress comments written for humans, with links
> - Blocked work surfaces in one inbox with next actions

> "Progress shouldn't require your presence. An agent with real work should wake up, do it, and leave a trail — whether or not anyone is watching."

> ## Let the work run itself
>
> Install Paperclip, assign one real task, and check back tomorrow.
