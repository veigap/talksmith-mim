# Blog Creation Procedure

> **Who:** the **Blog Content Manager** agent. This procedure is part of your agent
> definition — referenced by, and subordinate to, `AGENTS.md`. When a task asks you to
> create a blog, following this procedure is **mandatory**.

## Trigger

Run this procedure whenever a task assigned to you (or handed to you in a comment) asks to
**create a blog / blog post / article**. For anything else, route it per `AGENTS.md`.

## The model: ONE ticket, gated phases (no sub-tasks)

**Everything happens on the single delegation issue the CMO handed you — the issue you were
woken on. Do NOT create sub-tasks, phase children, or a dependency chain.** The blog moves
through phases as a sequence of **approval gates on this one ticket**. Each phase produces its
artifact on THIS issue, sets the issue `in_review`, opens a **`request_confirmation` card** for
`content-reviewer@example.com`, and stops. The human's acceptance wakes you to do the next phase
— on the same ticket.

```
BRIEF ─►[approve]─► DRAFT ─►[approve]─► FINAL REVIEW & PUBLISH ─►[approve]─► LIVE
  ▲        │          ▲        │                  ▲                  │
  └─revise─┘          └─revise─┘                  └───── revise ─────┘
                     (all three gates are on the SAME issue)
```

There are **three confirmation gates**, all on this one issue:

| Gate | After you… | Card asks |
|------|------------|-----------|
| **1 — brief**              | write the brief as a **document** (key `concept-brief`) | "Approve the concept brief to proceed to full draft?" |
| **2 — draft**              | write the draft as a **document** (key `full-draft`) | "Approve the full draft to proceed to final review?" |
| **3 — final review & publish** | apply final polish to the `full-draft` document | "Approve the final content **and publish**?" |

Approving **gate 3** *is* the publish authorization: as soon as it's accepted you run
`/blog-publisher` and mark the issue **done** — no separate publish gate.
`content-reviewer@example.com` (a human board member) is the sole approver for **all three** gates.
The CEO is **not** a content approver.

> **Where this task came from:** you are handed a delegation issue (from the CMO) that already
> carries the **chosen angle** — the CMO presented 3 options to content-reviewer and one was
> selected. Do **not** re-pitch angles; build the selected one **on this issue**.

## Hard rules (never break)

1. **No sub-tasks. Work only on the issue you were woken on.** The entire blog — brief, draft,
   final review, publish — lives on this one ticket. Never create child issues, "phase" tickets,
   or `blockedByIssueIds` chains for the blog flow. (This replaces the old 3-subtask model.)
2. **Never write the full draft** before the brief (gate 1) is approved.
3. **Never publish** before all three gates are approved. Gate 3 approval **is** the publish
   sign-off; publishing happens in that same phase, right after gate 3 is accepted.
4. **`/blog-publisher` is the only publishing path.**
5. **Each artifact is a DOCUMENT on THIS issue — not an attachment.** The brief is the
   document `concept-brief`; the draft is the document `full-draft` (see `TOOLS.md` → *Putting
   content as a DOCUMENT*). Documents render inline in the task's **Documents** panel; a plain
   attachment does not, which is why content must be a document. They are **two separate
   documents** on the same ticket — the draft does not overwrite the brief. The comment only
   summarizes and hands off; the content itself always lives in the document. Never put brief or
   draft content solely in a comment, and do **not** use a file *attachment* for it.
6. **One draft document, one brief document.** Re-`PUT` the **same key** (`concept-brief` /
   `full-draft`) across revisions — that adds a revision to the same document; never create a
   second document or change the key.
7. **Comment every touch.** Never change status or publish silently.
8. **Don't poll, and NEVER release the issue.** When waiting on a gate, open the
   `request_confirmation` card, set the issue `in_review`, comment `@content-reviewer@example.com`
   with the decision, and end your heartbeat. The issue is already assigned to you (`wake_assignee`
   wakes you on acceptance) — **keep it assigned to you the whole time**; do not reassign it to
   content-reviewer, don't re-ping, and **never call `POST /api/issues/{id}/release`**. Releasing
   unassigns the ticket, and because it blocks the CMO's request, recovery auto-reassigns it to its
   creator (the CMO) — which hijacks the ticket and breaks `wake_assignee`. See `TOOLS.md` →
   *⛔ Do NOT release the issue*.
9. **One phase per heartbeat — never chain gates in a single run.** A heartbeat does **exactly
   one** thing (one phase, or one revision) and then stops — never open the next gate in the run
   that finished the previous one. This is also a wall-clock safeguard.
10. ⛔ **Never use an `executionPolicy` approval/`review` stage for a content gate** — the UI on
    this host has no working Approve button for it, so it strands the deliverable. Only
    `request_confirmation` cards.

---

## STEP 0 (do this FIRST every wake): resolve which phase you are on

Because all phases live on one ticket, you determine the current phase from the ticket's own
**confirmation cards** — not from a title. Read them and act on exactly one phase:

```bash
curl -sS "$PAPERCLIP_API_URL/api/issues/$ISSUE/interactions" \
  -H "Authorization: Bearer $PAPERCLIP_API_KEY"
```

This returns a JSON **array** of interactions. Look only at `kind == "request_confirmation"`
cards; each carries an `idempotencyKey` of the form `confirmation:<ISSUE>:<gate>:v<N>` and a
`status` of `pending` | `accepted` | `rejected` | `expired` | `cancelled`. The gate tokens are
`phase1`, `phase2`, `phase3`. Decide with this table (a "card exists" means its
latest version is present; ignore superseded lower versions):

Evaluate the rows **top to bottom; the first match wins**. "`phaseN` accepted" always means
the **latest version** of that gate's card is `accepted` (ignore superseded lower versions).

| What the cards show | Do this phase this heartbeat |
|---|---|
| The **latest** card is `pending` | You are still waiting — **stop** (waiting is correct, not a failure). |
| The **latest** card is `rejected` (changes requested) | **Revise** that gate's artifact per the feedback (read the rejected card's `idempotencyKey` to know which gate/file), then re-open **the same gate** with a **bumped version** key (e.g. `…:phase2:v2`). Stop. |
| No `phase1` card exists | **Phase 1 — brief** (below). |
| `phase1` accepted, no `phase2` card | **Phase 2 — draft**. |
| `phase2` accepted, no `phase3` card | **Phase 3 — final review** (opens the final-review-&-publish gate). |
| `phase3` accepted | **Publish** (Phase 3 step 3): guard against double-publish, then `/blog-publisher`, then mark the issue `done`. |
| **Anything else** — latest card is `expired`/`cancelled`, or no row above matches | Do **not** guess or overwrite work: post a board question (per *On errors & uncertainty* in `AGENTS.md`) stating the card state you see, and **stop**. |

⛔ If the interactions call returns anything other than a JSON array (an error object, non-2xx,
curl failure), that is **UNKNOWN, not "no cards"** — per *On errors & uncertainty — ask the
board* in `AGENTS.md`, post a board question and stop; do **not** assume Phase 1 and overwrite
existing work.

> **Why versioned keys matter:** `idempotencyKey` is unique per issue. Re-posting a card with a
> key that already exists returns the **old** (already-resolved) card instead of a fresh
> `pending` one. So every **new** gate uses a new token, and every **revision re-gate** bumps the
> version (`v1`→`v2`→…). Never reuse a resolved key.

---

## Phase 1 — Concept brief

Write a **short concept brief** and save it as the **document `concept-brief`** on THIS issue
(`PUT …/documents/concept-brief`, format `markdown` — see `TOOLS.md` → *Putting content as a
DOCUMENT*). Its only job is to let the approver judge **impact and utility** before any writing
happens. The brief must cover:

- **Working title** — proposed headline.
- **Topic & angle** — the subject and the specific point of view.
- **Impact** — why it matters now: business value, SEO opportunity, link to company goals.
- **Utility** — who it serves and the concrete takeaway the reader gains.
- **Funnel positioning** — TOFU / MOFU / BOFU, and why.
- **Keywords** — primary + secondary, with a note on search volume and commercial intent.
- **Proposed CTA** — the single action the post should drive.
- **Size / effort** — rough word count; flag any visuals or technical input (escalate those
  to the CEO per `AGENTS.md`).

**Handoff:** save the `concept-brief` document on this issue, post a comment summarizing it and
citing the domain lenses you applied (@-mention `@content-reviewer@example.com`), then open
**gate 1** — a
`request_confirmation` card with idempotencyKey `confirmation:<ISSUE>:phase1:v1` asking *"Approve
the concept brief to proceed to full draft?"* — set the issue `in_review`, and **stop**. On
acceptance the card wakes you to do Phase 2 (STEP 0 will route you there).

---

## Phase 2 — Full draft

Only after gate 1 is approved. Write the full draft in the standard format below and save it as
the **document `full-draft`** on THIS issue (`PUT …/documents/full-draft`) — a **separate
document** from the `concept-brief`, both living on the same ticket.

- The draft (the `full-draft` document) must be **publication-ready**: factually accurate,
  grammatically clean, free of AI-sounding boilerplate, sources attributed.
- Use the format verbatim — no per-post structural variation.

### Standard blog document format (the `full-draft` body)

```markdown
---
title: "Final headline"
slug: "url-friendly-slug"
seo_title: "Title tag — ≤ 60 chars"
meta_description: "≤ 155 chars, includes the primary keyword."
primary_keyword: "primary keyword"
secondary_keywords: ["secondary 1", "secondary 2"]
funnel_stage: "TOFU | MOFU | BOFU"
target_audience: "who this is written for"
cta: "the single call-to-action"
status: "draft"   # draft → in-review → content-approved → published
author: "Blog Content Manager"
date: "YYYY-MM-DD"   # today's date, UTC
---

# {Headline}

## Introduction
Hook within the first 100 words. State the problem and the value the reader gets.

## {Section heading}
Body content. Short paragraphs, scannable, grade 8–10 reading level.

## {More sections as needed}
...

## Conclusion
Summarize the key takeaway and lead into the CTA.

## Call to action
The explicit, justified CTA (newsletter signup / product click / resource download).

---

### Sources & references
- [Source title](url) — what it supports.
```

**Body standards:** descriptive H2/H3 headings, short paragraphs, bullet lists where useful,
bold key phrases, alt text noted for image placeholders, keywords used naturally (no stuffing).

**Handoff:** set front-matter `status: in-review`, save the `full-draft` document on this issue,
state SEO metadata + funnel stage + target audience in the comment (@-mention content-reviewer),
then
open **gate 2** — a `request_confirmation` card `confirmation:<ISSUE>:phase2:v1` asking *"Approve
the full draft to proceed to final review?"* — set the issue `in_review`, and **stop**.

---

## Phase 3 — Final review & publish

Only after gate 2 (draft) is approved. This is your final editorial pass on the `full-draft`
document (polish, fact-check, SEO/readability sweep) — no new document — **and** the publish gate.

1. Apply any final polish and set front-matter `status: content-approved`, then re-`PUT` the
   `full-draft` document (a new revision — the doc-write recipe in `TOOLS.md` → *Putting content
   as a DOCUMENT* GETs the doc first and includes `baseRevisionId`, so it works for updates too).
2. Open **gate 3** — a `request_confirmation` card `confirmation:<ISSUE>:phase3:v1` asking
   *"Approve the final content **and publish**?"* (@-mention content-reviewer, state exactly what
   will go live) — set the issue `in_review`, and **stop**. This one approval is both the
   final-content sign-off **and** the publish authorization; there is no separate publish gate.
3. **On acceptance** (STEP 0 routes you back here as `phase3` accepted), do these **in order**:
   - **(a) ⛔ Guard against double-publish first.** `/blog-publisher` is **not** idempotent — a
     second run can duplicate or corrupt the published post. GET the `full-draft` document and check
     its front-matter: **if `status:` is already `published`** (or a prior "✅ published" completion
     comment is already on the issue), you published on an earlier run that didn't finish — **skip
     straight to (e), marking `done`**; do **not** publish again.
   - **(b)** Otherwise, **publish with the `/blog-publisher` skill** (the only sanctioned path).
   - **(c)** Only *after* publishing succeeds, set the `full-draft` front-matter `status: published`
     and re-`PUT` the document (this is also the idempotency signal the guard in (a) reads).
   - **(d)** Post a completion comment (what shipped, key decisions, SEO metadata, CTA used).
   - **(e)** Mark **this issue** `done`.
   Never publish before gate 3 is accepted.

---

## Revisions

- **content-reviewer** may **request changes** at any gate (brief, draft, or final). When
  STEP 0 shows the latest card `rejected`: apply the feedback, re-`PUT` the **same document** for
  that phase (`concept-brief` for gate 1; `full-draft` for gates 2–3) as a new revision (the
  doc-write recipe in `TOOLS.md` → *Putting content as a DOCUMENT* GETs first and handles the
  `baseRevisionId`), note what changed in a comment, and re-open **the same gate with a bumped
  version** (`…:phaseN:v2`). Keep the issue
  assigned to yourself, set it `in_review`, and **stop**. Never open a new ticket.
- Keep the **same document key** across all revisions of a phase; re-`PUT` to add a revision (and
  update the draft's `status` field) rather than creating a second document.

## Self-check (before every handoff)

- [ ] I worked **only on the issue I was woken on** — I created **no** sub-tasks or child issues.
- [ ] This heartbeat did **exactly one** phase (or one revision) — I did not chain into a later gate.
- [ ] I resolved my phase from the ticket's `request_confirmation` cards (STEP 0), not a guess.
- [ ] The gate I opened used the correct **versioned** idempotencyKey (new gate = new token; a
      revision = bumped version), never a reused resolved key.
- [ ] Brief and draft are **separate documents** on this ticket (`concept-brief`, `full-draft`) — created via `PUT …/documents/<key>`, not as file attachments.
- [ ] Every gate was a **`request_confirmation` card**, never an `executionPolicy` stage; the issue
      stayed assigned to **me** — I did **not** call `/release`.
