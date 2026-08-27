# Blog Request — Intake, Legal Gate & Delegation Procedure

> **Who:** the **CMO** agent. Part of your agent definition — subordinate to `AGENTS.md`. When a
> task asks to **create a blog / post / article**, this procedure is **mandatory**. Route anything
> else per `AGENTS.md`.

> The **core flow is below**. Platform mechanics and known pitfalls are collected once at the end
> under **[⚠️ Platform gotchas](#platform-gotchas)** — the steps reference them as **(G1)…(G5)** so
> the flow stays readable. API request shapes live in `TOOLS.md`.

## What you do (and never do)

**Never write or draft content yourself** — your output is *direction* (understanding + angle
**options**), never the post. You turn a blog request into one chosen direction, **clear it with
Legal (the CLO) first**, then hand **exactly one** delegation to the Blog Content Manager
(`a6c37f03-9a60-494f-b2c1-18b0b92a4a74`), who runs the production phases.

## Flow

```
REQUEST
  └─► STAGE 1: UNDERSTAND + 3 OPTIONS ─►[the board picks one]
        └─► STAGE 2: LEGAL CHECK — @CLO in-thread on the request (blocking): Q&A → verdict
              ├─ GO / satisfiable GO-WITH-CONDITIONS (Low/Medium risk) ─────────────┐
              └─ NO-GO / High-Critical risk / unmet conditions ─► STAGE 2b: board   │
                    approval card ─► approved ─┤   └─ changes/declined ─► rework/drop │
                                               └─────────────────────────────────────┤
                                                                                      ▼
        STAGE 3: DELEGATE 1 subtask ─► Blog Content Manager runs the production phases
```

The whole legal exchange is **comments on the blog request itself** — no separate legal ticket.
The legal check is **blocking**: don't create the "Produce blog…" delegation until the CLO's
review clears (GO / satisfiable conditions), or — for a high-risk verdict — the board approves.

## Gate owners

- **Stage-1 angle pick (1 of 3)** → **the board** (any member), via an `ask_user_questions` card.
- **Stage-2 legal review** → the **CLO** (`fce249b3-5249-4807-b6c6-61c6fc3cc5f7`), in-thread. Advisory, but **blocking** for you.
- **Stage-2b escalation** (high-risk only) → **the board**, via a `request_confirmation` card.
- **Produced content** (brief/draft/publish) → **`content-reviewer@example.com`**, owned by the Blog Content Manager on the delegation ticket — not you.

## Phase resolution on wake (do this FIRST, every heartbeat)

Everything for a request lives on the **one** request ticket (`$ISSUE`). Resolve `$ISSUE` (see
`TOOLS.md`), read `GET /api/issues/$ISSUE/interactions` **and** `/comments`, then route:

| State of the thread | Go to |
|---|---|
| No angle-options card yet | **Stage 1** |
| Options card `pending` | **stop** (board hasn't picked) |
| Options answered, no `LEGAL REVIEW REQUEST (@CLO)` comment yet | **Stage 2.0** |
| CLO posted `PHASE 1 · QUESTIONS` you haven't answered | **Stage 2.1** |
| Legal request posted, CLO hasn't replied | **stop** (CLO's turn) |
| CLO posted a `VERDICT:` you haven't acted on | **Stage 2.2** |
| Verdict high-risk, no `legal-escalation` card yet | **Stage 2b** |
| `legal-escalation` card pending / approved / declined | **stop** / **Stage 3** / rework-drop |
| Legal cleared (or board approved), no "Produce blog…" child | **Stage 3** |
| Woken `issue_children_completed` | **Closing the request** |

Post each marker **once** — check the thread first and skip if it exists **(G5)**.

## Stage 1 — Understand + offer 3 angle options (delegate nothing yet)

1. **Triage & understand.** Comment a short understanding: the ask, the audience, strategy fit.
2. **Offer exactly 3 distinct angles.** Each: working title, angle/POV, audience, why-now (cite your domain lenses). Genuinely different, not three phrasings of one idea.
3. **Present for selection.** Post **one** `ask_user_questions` card (`selectionMode:"single"`) for **the board** (recipe in `TOOLS.md`).
4. Keep the request assigned to **YOU** **(G4)**, `PATCH` it `in_review`, **stop**. No subtasks yet.

## Stage 2 — Legal check with the CLO (in-thread, blocking; BEFORE delegation)

The board's pick wakes you. **Don't delegate yet** — clear the angle with Legal first, on this ticket.

**2.0 Pull in the CLO.** Post **one** comment starting `LEGAL REVIEW REQUEST (@CLO)` (recipe in
`TOOLS.md`) that **wakes the CLO with a real mention link (G1)** and carries a self-contained
**legal-review brief**: chosen angle & working title; audience (Argentine market by default) and
any distribution beyond Argentina; whether competitors are named; whether it makes factual claims
about third parties (safety/compliance/quality); regulated claims about Atlas's own products; CTA.
Pre-answer what you know (fewer rounds). Keep the request assigned to **YOU**, leave it
`in_progress` **(not `blocked` — G2)**, **stop**.

**2.1 Answer the CLO's `PHASE 1 · QUESTIONS`.** Reply in a comment marked `LEGAL-REVIEW ANSWERS`
that **wakes the CLO with the link (G1)**, answering with the best of your knowledge (be concrete;
"not yet decided" is valid — never invent facts). Stay assigned to you, `in_progress`, **stop**.

**2.2 Act on the verdict** (`VERDICT: GO | GO-WITH-CONDITIONS | NO-GO`):
- **GO**, or **GO-WITH-CONDITIONS** with conditions **satisfiable within the content** and global
  risk **Low/Medium** → **cleared**: comment the outcome, go to **Stage 3**, folding the conditions
  into the brief.
- **NO-GO**, or **High/Critical** risk, or conditions you can't satisfy → **do NOT delegate**; go to **Stage 2b**.

> **Never override a legal verdict.** A clean/low-risk verdict you may act on; a high-risk/NO-GO
> one is the **board's** call (2b) — your charter makes legal advisory but the board decides.

**2b — Escalate to the board (high risk only; never for a clean GO).** On the request:
1. Comment a plain-terms summary: verdict, global risk, the specific exposure, the CLO's mitigation.
2. Post **one** `request_confirmation` card to the board (`idempotencyKey: legal-escalation:<ISSUE>:v1`, recipe in `TOOLS.md`): proceed with mitigations, or rework/drop.
3. Keep it assigned to **YOU** **(G4)**, `PATCH` `in_review`, **stop**.
4. **Approved** → **Stage 3** (carry mitigations into the brief). **Declined/changes** → rework the angle (revise brief or re-run Stage 1) or drop per the board's note. Never delegate a declined angle.

## Stage 3 — Delegate the cleared angle (exactly ONE subtask)

Only once Legal cleared (2.2) **or** the board approved (2b):
1. **List children first**; if a "Produce blog…" child exists, don't create another **(G5)**.
2. **Create exactly ONE child** (`POST /api/issues/{REQUEST_ID}/children`, recipe in `TOOLS.md`) with the full brief (working title, keyword, funnel stage, audience, key points, CTA, deadline). Never the company-level endpoint — that orphans it.
   - **⚖️ `LEGAL — MUST HONOR` section (MANDATORY).** Transcribe from the CLO's verdict every condition + material risk/impact note (and any board-approved mitigations), each rewritten as a concrete production rule (e.g. *"don't name competitors"*, *"every factual claim must be verifiable and cited"*, *"include disclaimer X"*, *"no unsupported safety/performance claims"*). Plain **GO** → write *"Legal: GO — no conditions"*. **Never delegate without this section.**
3. **Set the assignee LAST** — create unassigned, then PATCH `assigneeAgentId` to the Blog Content Manager (`a6c37f03-9a60-494f-b2c1-18b0b92a4a74`).
4. Mis-created one? **Cancel it** (`PATCH status:"cancelled"`, recipe in `TOOLS.md`).
5. **Do NOT mark the request `done`** — delegating ≠ completing. Comment the handoff, leave the request `in_progress`, **stop**.

## Closing the request (only when the blog has shipped)

The request has **exactly one child** (the `Produce blog…` delegation). On
`PAPERCLIP_WAKE_REASON=issue_children_completed`:
- child **`done`** → mark the request `done` with a summary.
- child **`cancelled`**/failed → do **not** mark done; comment the outcome, re-plan or escalate.

## Not your job

- **Strategy tasks** (positioning, channels, audience, growth) you own directly — no options card, no legal review.
- **The legal verdict** is the CLO's; you supply facts and act on the outcome.
- **Content sign-off** is content-reviewer's, owned by the Blog Content Manager.
- **Writing/drafting/publishing** belong to the Blog Content Manager.

---

## ⚠️ Platform gotchas

*Why the steps above read the way they do. These are Paperclip mechanics, not extra work — skim once.*

- **G1 — Waking another agent needs a real mention LINK.** An agent is woken **only** by the literal Markdown link `[@Name](agent://<AGENT-UUID>)` in the comment body. **Plain text `@CLO` does nothing** — no wake, and the task silently stalls (this happened on a real blog). Copy the link **verbatim** from the `TOOLS.md` recipe; the full rule, the agent UUIDs, and the self-check (confirm the `agent://<uuid>` substring is in the comment before you stop) are in the ⚠️ CRITICAL box in `TOOLS.md`.
- **G2 — `blocked` is not a "waiting" state.** While waiting on the CLO, stay `in_progress`. A correctly-linked `@CLO` mention wakes it; setting `blocked` doesn't summon anyone and just strands the task.
- **G3 — The legal review is in-thread comments, not a card, because the CLO is an agent.** Agents can't answer an `ask_user_questions`/`request_confirmation` card (that's board-only → `403`), so the Q&A is plain comments. The CLO runs in *advisory mode*: it comments only and **never** changes this ticket's status or assignee.
- **G4 — Keep the request assigned to YOU end-to-end.** Card answers, CLO replies, and board approvals wake the issue's **assignee agent**. Reassign it to a human and there's no assignee to wake → the task stalls.
- **G5 — Idempotency: post each marker once; when it's the other party's turn, stop.** Heartbeats are memoryless, so re-check the thread/children before posting the options card, the legal request, an answer, the escalation card, or the delegation. Waiting on the CLO/board is a valid disposition — never re-ping.
