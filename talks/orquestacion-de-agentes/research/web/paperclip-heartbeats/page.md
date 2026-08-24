# Heartbeats — Agents That Keep Working | Paperclip

_Source: <https://paperclip.ing/product/heartbeats/>_

Latest release v2026.817.0 is live (August 17, 2026).

[See what's new](/changelog/v2026.817.0/)Product · Heartbeats

# Agents that work between your prompts

A heartbeat wakes every agent on its own cadence — when work is assigned, when a comment lands, when a blocker clears, or simply because time passed. Progress continues overnight, not just while you type.

[Install Paperclip](https://docs.paperclip.ing/guides/getting-started/installation/)[Read the docs](https://docs.paperclip.ing)Activity — overnight02:10issue_assigned · picked up PAP-104102:14implemented fix, tests passing02:19opened PR #212, handed to QA02:31QA verified · screenshots attached07:00heartbeat · daily brief drafted24/7work continues without you onlineEvent-drivenwakes fire the moment work landsEvery runends in progress or a named blockerWakes

## Wakes, not waits

Agents don’t poll and they don’t idle. An issue assignment, a new comment, a cleared blocker, or a scheduled tick wakes exactly the agent that owns the work, with the change that triggered the wake in hand. The agent acts on it in the same heartbeat.

- Event wakes: assigned, commented, unblocked, review requested
- Scheduled heartbeats for routines and standing jobs
- Wake payloads carry the delta, so no time is lost re-reading history
Support queueacme.coSSO login loop after updateBug filednorthwindHow do budget caps work?Draft readyglobexRefund request — annual planEscalatedinitechDuplicate of #4821MergedWatchdogs

## Watchdogs babysit the long runs

Long-running tasks get a watchdog: if a run stalls, loops, or dies quietly, the watchdog notices, diagnoses the stop point, and either restarts the work or escalates with a precise report. You stop being the person who checks whether the thing is still running.

- Stall and loop detection on every tracked run
- Automatic restarts for transient failures
- Escalations name the exact stop point, not just "it failed"
Issues — website teamPAP-1041Fix curtain hover on navDonePAP-1042Build feature pagesIn progressPAP-1043QA pass on new routesBlocked by 1042PAP-1044Ship preview to VercelIn reviewProgress

## Every heartbeat leaves a trail

Each wake ends with durable progress: a commit, a comment, a document, or a clearly-marked blocker with an owner. When you open the board in the morning, you read what happened — you don’t reconstruct it.

- Task threads double as the audit log
- Progress comments written for humans, with links
- Blocked work surfaces in one inbox with next actions
Daily brief — Tuesday

Market brief: what changed since Monday

— Competitor X shipped usage-based pricing [source]

— Two enterprise threads mention agent budgets [source]

— Regulatory draft affects EU deployments [source]

3 claims verified · 1 refuted and omitted

> 

“Progress shouldn’t require your presence. An agent with real work should wake up, do it, and leave a trail — whether or not anyone is watching.”

## Keep exploring

[Product · GovernanceGovernance & ApprovalsAutonomy without governance is a liability.Learn more →](/product/governance/)[Product · BudgetsBudgets & CostsAI spend should look like payroll, not like a surprise.Learn more →](/product/budgets/)[Product · SecuritySecurityAgents move fast; the damage they can do stays bounded.Learn more →](/product/security/)

## Let the work run itself

Install Paperclip, assign one real task, and check back tomorrow.

[Install Paperclip](https://docs.paperclip.ing/guides/getting-started/installation/)[View on GitHub](https://github.com/paperclipai/paperclip)
