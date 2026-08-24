---
source_file: paperclip-product
source_type: web-capture
ingested_at: 2026-08-24
---

# Paperclip — Product overview ("Everything you need for an agentic company")

## Provenance
- Original location: `research/web/paperclip-product/`
- Format: web capture (`page.md` from `original.html`, 93.013 bytes; no assets)
- URL: https://paperclip.ing/product/
- Author / source: Paperclip (vendor marketing site) — **primary vendor source, marketing register**
- Date of original: page announces "Latest release v2026.817.0 is live (August 17, 2026)"
- Captured: 2026-08-24T15:55:58Z · HTTP 200
- Extraction quality: **good.** All prose recovered. As on every Paperclip product page, the animated UI mock-ups were flattened into run-on strings by the extractor (e.g. `Issues — website teamPAP-1041Fix curtain hover on navDone…`); they are re-tabulated below verbatim. No images on this page — the visuals are HTML/CSS. No fallback to `original.html` needed.

## Key claims

- **The organizing idea of the whole product**: "Everything in Paperclip belongs to one of four areas, and each area serves someone specific: the people doing the work, the managers structuring it, the enablers raising its quality, and the platform team it all runs on."
- **Area 1 — Agentic Task Manager** (for everyone, every day). "Declare intent. Agents work. You verify the output." Tasks with owners and review gates; proactive agent coworkers that keep work moving *between your prompts*; auditable routines; **"verification from real evidence instead of rubber stamps."**
- **Area 2 — Org Chart for Agents** (for managers). "Roles, permissions & boundaries for humans and agents." One org chart holds humans and agents together. The split that matters: **"responsibilities, delegation, and specialization decide who does what, governance decides who may do what"**, and secrets stay scoped to exactly the agent that needs them.
- **Area 3 — Agent Employee Training** (for enablers). "Design, train & evaluate your AI employees." Agents improve the way employees do: skills encode procedures once for the whole org; evals and saved test runs measure quality; active learning loops with human-approved changes. Includes **"Performance reviews for agents."**
- **Area 4 — Agentic OS** (for IT & platform teams). Cross-provider runtime for any model and any agent; sandboxed execution with integrations and MCP servers; enterprise controls for SSO, GRC, RBAC and cost — **self-hosted, "so the data path is yours."**
- **Five team-level solution paths** are named: Engineering, Support, Sales & Marketing, Operations, Finance — each with a one-line description of what the agents do and where the human gate sits.
- **"Every role, one deployment"** — "Open source and self-hosted — install it once and every part of the company gets its piece."

## Definitions and terminology

- **The four areas** — Agentic Task Manager · Org Chart for Agents · Agent Employee Training · Agentic OS. This is Paperclip's own top-level taxonomy, and the map to which every other product page is a leaf.
- **"Who does what" vs. "who may do what"** — the cleanest one-line distinction in the corpus between *organization* (responsibilities, delegation, specialization) and *governance* (permission). Directly usable for the talk's governance half.
- **Review gate** — a checkpoint on a task where work must be verified before it closes.
- **Proactive agent coworker** — an agent that keeps work moving between the human's prompts.
- **Auditable routine** — a recurring workflow whose runs leave a record.
- **Skill** — a procedure encoded once and shared org-wide.
- **Eval / saved test run** — the quality measurement apparatus for agents.
- **Active learning loop** — improvement cycle where changes are human-approved.
- **Agentic OS** — the infrastructure layer: runtime, sandboxing, integrations, MCP, enterprise controls.

## Evidence and examples

**The four areas, with their stated audience and bullets** (verbatim bullets):

| Area | For | Bullets |
|---|---|---|
| Agentic Task Manager | "For everyone, every day" | Tasks, approvals & review gates · Proactive agent coworkers · Auditable routines & workflows · Verify from diffs, screenshots & tests |
| Org Chart for Agents | "For managers" | Mixed human + agent org chart · Responsibilities, delegation, specialization · Governance: who can do what · Scoped secrets & company boundaries |
| Agent Employee Training | "For enablers" | Skill Studio & shared org-wide skills · Evals & saved test runs · Active learning loops & quality metrics · Performance reviews for agents |
| Agentic OS | "For IT & platform teams" | Cross-provider runtime — any model, any agent · Sandboxing, integrations & MCP servers · SSO, GRC, RBAC & cost controls · Data privacy, internal traces & compounding data value |

**The five team solutions**, verbatim:

| Team | Description |
|---|---|
| Engineering | "Coder agents pick up issues, QA agents verify with tests and screenshots, and a CTO agent keeps the tree healthy." |
| Support | "Support agents watch the queue around the clock: they triage inbound requests, draft grounded replies from your docs, and escalate the judgment calls to a named human owner." |
| Sales & Marketing | "Research agents watch your market, content agents draft posts and comparison pages in your voice, and approval gates keep anything public behind a human yes." |
| Operations | "Turn recurring back-office work into routines: agents run the reports, reconciliations, and follow-ups on schedule, and surface only the exceptions that need a human." |
| Finance | "Reporting agents assemble the numbers on schedule, every agent operates under a hard budget cap, and every task carries a receipt." |

**Re-tabulated UI mock-ups.** These four widgets recur across every Paperclip product page; this record decodes them once in full.

*Widget: "Issues — website team"* (the demo issue board)

| Key | Title | Status |
|---|---|---|
| PAP-1041 | Fix curtain hover on nav | Done |
| PAP-1042 | Build feature pages | In progress |
| PAP-1043 | QA pass on new routes | Blocked by 1042 |
| PAP-1044 | Ship preview to Vercel | In review |

*Widget: "Org chart"* (the demo org)

| Member | Title · Runtime |
|---|---|
| You | CEO · Human |
| Atlas | CTO · claude |
| CodexCoder | Engineer · codex |
| Vera | QA · claude |
| Sable | Designer · hermes |

*Widget: "Extensions"* (the demo extension list)

| Item | Kind | State |
|---|---|---|
| codex_local | Adapter | Installed |
| claude_local | Adapter | Installed |
| hermes_gateway | Adapter | Installed |
| prepare-pr | Skill | Company-wide |
| crm-tools | MCP | Connected |

*Widget: "Sandbox — network policy"* — header "Deny by default", context "run PAP-1042 · isolated workspace"

| Rule | Destination | Verdict |
|---|---|---|
| egress | api.github.com · source + PRs | allow |
| egress | api.anthropic.com · model provider | allow |
| egress | registry.npmjs.org · package install | allow |
| egress | * everything else · no egress | **deny** |

## Inconsistencies / open questions

- **Vendor marketing.** Every claim is first-party and unverified. The page is a hub — each area's substance lives on the leaf pages captured separately (`paperclip-tasks`, `paperclip-org-chart`, `paperclip-governance`, `paperclip-heartbeats`, `paperclip-budgets`, `paperclip-security`, `paperclip-extensions`, `paperclip-bring-your-own-agent`, `paperclip-open-source`).
- **Area 3 (Agent Employee Training) is the only area with no corresponding leaf page in this corpus.** Skill Studio, evals, saved test runs, active learning loops and "performance reviews for agents" are named here and only partially covered by `paperclip-extensions.web.md` (which covers skills but not evals or reviews). **Anything the talk wants to say about evaluating or reviewing agents rests on this single marketing bullet list** — thin evidence. `anthropic-multi-agent-research.web.md` is the substantive source on agent evaluation and should carry that material instead.
- **"SSO, GRC, RBAC" appears here and nowhere else** in the captured Paperclip pages; `paperclip-security.web.md` describes company roles and permission grants but never SSO or GRC. Treat the enterprise-controls bullet as an aspiration until verified.
- The five team solutions link to `/solutions/*` pages that were not captured.
- "Verify from diffs, screenshots & tests" and "verification from real evidence instead of rubber stamps" is the strongest governance framing on the site and is elaborated on `paperclip-tasks.web.md`; it is asserted, never demonstrated.

## Images / diagrams

No images. `metadata.yaml` lists no assets and the page's visuals are HTML/CSS mock-ups, which have been re-tabulated under Evidence above. The companion folder `paperclip-product.web/images/` exists and is empty, which is a valid state.

## Raw / preserved excerpts

> # Everything you need for an agentic company
>
> Everything in Paperclip belongs to one of four areas, and each area serves someone specific: the people doing the work, the managers structuring it, the enablers raising its quality, and the platform team it all runs on. Find yours.

> ## Agentic Task Manager
>
> **Declare intent. Agents work. You verify the output.** The surface everyone touches every day: tasks with owners and review gates, proactive agent coworkers that keep work moving between your prompts, auditable routines, and verification from real evidence instead of rubber stamps.

> ## Org Chart for Agents
>
> **Roles, permissions & boundaries for humans and agents.** One org chart holds humans and agents together: responsibilities, delegation, and specialization decide who does what, governance decides who may do what, and secrets stay scoped to exactly the agent that needs them.

> ## Agent Employee Training
>
> **Design, train & evaluate your AI employees.** Agents improve the way employees do: skills encode your procedures once for the whole org, evals and saved test runs measure quality, and active learning loops with human-approved changes make every agent better this month than last.

> ## Agentic OS
>
> **The infrastructure that makes the work run.** The layer underneath it all: a cross-provider runtime for any model and any agent, sandboxed execution with integrations and MCP servers, enterprise controls for SSO, GRC, RBAC and cost — self-hosted, so the data path is yours.

> ## Every role, one deployment
>
> Open source and self-hosted — install it once and every part of the company gets its piece.
