---
source_file: paperclip-governance
source_type: web-capture
ingested_at: 2026-08-24
---

# Paperclip — Governance & Approvals ("Human control at agent speed")

## Provenance
- Original location: `research/web/paperclip-governance/`
- Format: web capture (`page.md` from `original.html`, 79.766 bytes; no assets)
- URL: https://paperclip.ing/product/governance/
- Author / source: Paperclip (vendor marketing site) — **primary vendor source, marketing register**
- Date of original: page announces "Latest release v2026.817.0 is live (August 17, 2026)"
- Captured: 2026-08-24T15:56:30Z · HTTP 200
- Extraction quality: **good.** All prose recovered; UI mock-ups flattened by the extractor and re-tabulated below. No images on the page.
- **Together with `paperclip-tasks.web.md`, this is the core Paperclip source for the talk's governance-and-audit thread.**

## Key claims

- **The framing sentence for the whole governance half of the talk**: **"Autonomy without governance is a liability."**
- The mechanism list: "Paperclip puts approval gates, plan reviews, budget caps, and a complete audit trail around every agent — so the work moves fast and the decisions stay yours."
- **Approval gates**: "Publishing a post, sending an email, touching shared infrastructure, spending over a threshold — you decide which actions are gated. The agent packages the decision with full context and waits. Approve from the board; the work resumes in the next heartbeat."
  - "Requests arrive with context, diffs, and a recommendation."
  - **"Deny with a note and the agent adjusts course."** — denial is a steering input, not just a block.
  - Gates apply to "external posts, spend, deploys, and anything you define."
- **Plan review, with versioned approvals**: "For bigger efforts, agents write the plan first: scope, phases, task tree, who does what. Nothing is staffed until you approve a specific revision. **Change the plan and the approval resets — no silent scope drift.**"
  - "Plans are versioned documents, approvals bind to a revision."
  - "Approved plans become issue trees automatically."
  - "Superseding comments invalidate stale approvals."
- **Audit**: "Each run records what the agent read, decided, and did — commands, commits, comments, costs. Pause or cancel anything mid-flight. When the auditors (or just your own curiosity) come asking, **the answer is a link, not an archaeology project**."
  - Per-run logs with commands and artifacts · company-wide activity feed · **"Pause, cancel, and rewind controls at every level."**
- **Stat strip claims**: "**100%** of external actions can require sign-off" · "**1 click** to pause any agent or the whole company" · "**Full** audit trail on every run, by default."
- The page's chosen pull-quote: **"Autonomy is only useful if you can sign off on it. Every sensitive action can stop at a human gate, and every run leaves a trail you can audit after the fact."**

## Definitions and terminology

- **Approval gate** — a configurable checkpoint where a sensitive action stops and waits for a human decision; the agent packages context, diffs and a recommendation with the request.
- **Gated action** — the class of actions you designate: external posts, spend above a threshold, deploys, shared-infrastructure changes, "anything you define."
- **Plan review** — pre-execution approval of a written plan (scope, phases, task tree, assignment) bound to a specific revision.
- **Approval reset** — the invalidation of an approval when the plan it bound to changes; the anti-scope-drift mechanism.
- **Superseding comment** — a comment that invalidates a stale approval.
- **Per-run log** — the record of what an agent read, decided and did: commands, commits, comments, costs.
- **Activity feed** — the company-wide stream of agent actions.
- **Pause / cancel / rewind** — mid-flight controls available at every level.
- **"Deny with a note"** — rejecting a gated request with a steering instruction attached.

## Evidence and examples

**Re-tabulated UI mock-ups:**

*"Approval request"* — the page's hero widget, and the corpus's canonical illustration of a governance gate:

| Field | Value |
|---|---|
| State | Awaiting your approval |
| Action | Publish "Comparing agent runtimes" to the blog |
| Requested by | Scribe (Content) |
| Attached | final render |
| Goal served | Organic growth |
| Controls | **Approve** · **Request changes** |

Note the shape: the request carries *what*, *who*, *the artifact*, and *the goal it serves* — four fields, enough for a human to decide without reconstructing context.

*"Budgets — July"*

| Agent | Function | Used / Cap |
|---|---|---|
| Atlas | CTO | $186 / $300 |
| CodexCoder | Eng | $184 / $250 |
| Vera | QA | $57 / $150 |
| Scribe | Content | $91 / $100 |

*"Issues — website team"* — PAP-1041 Fix curtain hover on nav (Done) · PAP-1042 Build feature pages (In progress) · PAP-1043 QA pass on new routes (Blocked by 1042) · PAP-1044 Ship preview to Vercel (In review)

*"Daily brief — Tuesday"* — Market brief: Competitor X shipped usage-based pricing [source] · Two enterprise threads mention agent budgets [source] · Regulatory draft affects EU deployments [source]. "3 claims verified · 1 refuted and omitted."

**The four named gate categories**: external posts · spend · deploys · anything you define.

**The recorded fields per run**: what the agent read · what it decided · what it did · commands · commits · comments · costs.

## Inconsistencies / open questions

- **Vendor marketing.** No evidence, no third-party audit, no compliance certification mentioned anywhere.
- **The scope conflict, again and most sharply here.** This page says "Every sensitive action can stop at a human gate", but Paperclip's own FAQ (`paperclip-home.web.md`) says governance covers "what your agents can do to **modify Paperclip** … However, your agents are your own and you secure them however you want to", and `aienterprise-run-company-agents.web.md` states flatly that "governance controls hiring, not behavior." **The reconciling reading: Paperclip can gate the actions that flow through Paperclip (publishing via a Paperclip-mediated action, spend it meters, deploys it triggers). It cannot gate what an agent does inside its own runtime during a heartbeat.** A slide must not claim the broader thing.
- **"100% of external actions can require sign-off"** is a capability claim dressed as a statistic. It means "you may gate any of them", not "they are gated". Do not present it as a measurement.
- **"Pause, cancel, and rewind controls at every level"** — *rewind* implies undo of already-executed side effects, which is not credible for external actions (a published post, a sent email). The word appears once, is never defined, and no other record mentions it. Treat as marketing.
- **"1 click to pause any agent or the whole company"** — the company-wide kill switch is a genuinely strong governance property if real; it is asserted only here and in the README reconstruction ("pausa o termina agentes", `github-paperclip-repo.web.md`, unverified).
- The audit trail is called "complete" and "immutable" (the latter on `paperclip-home.web.md`); immutability guarantees for a self-hosted Postgres deployment are a policy, not a cryptographic property. Nothing in the corpus describes tamper-evidence.
- The plan-approval-resets-on-change mechanism is the most operationally interesting claim on the page and appears nowhere else in the corpus.

## Images / diagrams

No images. `metadata.yaml` lists no assets; the page's visuals are HTML/CSS mock-ups, re-tabulated under Evidence above. The companion folder `paperclip-governance.web/images/` exists and is empty, which is a valid state.

## Raw / preserved excerpts

> # Human control at agent speed
>
> Autonomy without governance is a liability. Paperclip puts approval gates, plan reviews, budget caps, and a complete audit trail around every agent — so the work moves fast and the decisions stay yours.

> ## Sensitive actions wait for a human yes
>
> Publishing a post, sending an email, touching shared infrastructure, spending over a threshold — you decide which actions are gated. The agent packages the decision with full context and waits. Approve from the board; the work resumes in the next heartbeat.
>
> - Gates on external posts, spend, deploys, and anything you define
> - Requests arrive with context, diffs, and a recommendation
> - Deny with a note and the agent adjusts course

> ## Approve the plan before the work fans out
>
> For bigger efforts, agents write the plan first: scope, phases, task tree, who does what. Nothing is staffed until you approve a specific revision. Change the plan and the approval resets — no silent scope drift.
>
> - Plans are versioned documents, approvals bind to a revision
> - Approved plans become issue trees automatically
> - Superseding comments invalidate stale approvals

> ## Every action, attributable and replayable
>
> Each run records what the agent read, decided, and did — commands, commits, comments, costs. Pause or cancel anything mid-flight. When the auditors (or just your own curiosity) come asking, the answer is a link, not an archaeology project.
>
> - Per-run logs with commands and artifacts
> - Company-wide activity feed
> - Pause, cancel, and rewind controls at every level

> "Autonomy is only useful if you can sign off on it. Every sensitive action can stop at a human gate, and every run leaves a trail you can audit after the fact."

> ## Autonomy you can sign off on
>
> Set the gates once. Let the team run inside them.
