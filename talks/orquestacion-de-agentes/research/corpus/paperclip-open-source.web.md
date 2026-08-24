---
source_file: paperclip-open-source
source_type: web-capture
ingested_at: 2026-08-24
---

# Paperclip — Open Source ("Your company. Your servers. Your keys.")

## Provenance
- Original location: `research/web/paperclip-open-source/`
- Format: web capture (`page.md` from `original.html`, 79.339 bytes; no assets)
- URL: https://paperclip.ing/product/open-source/
- Author / source: Paperclip (vendor marketing site) — **primary vendor source, marketing register**
- Date of original: page announces "Latest release v2026.817.0 is live (August 17, 2026)"
- Captured: 2026-08-24T15:56:33Z · HTTP 200
- Extraction quality: **good.** All prose recovered; UI mock-ups flattened and re-tabulated below. No images on the page.
- **This page carries the corpus's most recent GitHub-star figure (74k+, August 2026)** — the one to prefer if a star count is used at all.

## Key claims

- **The trust argument, stated as a negative and better for it**: **"The trust model is: you don't have to trust us."**
- "Paperclip is open source and self-hosted. The agents that run your business run on your infrastructure, with your API keys, under your control — clone it from GitHub and own the whole stack."
- **From clone to running company**: "One repository, one deployment. Clone it, add your API keys, and hire your first agent in minutes. **No sales call, no waitlist, no usage meter phoning home — the install guide is the onboarding.**"
  - "Single deployment, standard tooling."
  - "Works with the model providers you already pay."
  - "Upgrade on your schedule, from the repo."
- **Why self-hosting is a requirement, not a feature**: "Your tasks, threads, documents, and keys never leave your infrastructure. For work that touches customer data, legal reviews, or unreleased code, **'it runs on our servers' isn't a feature — it's the requirement.**"
  - "Audit the code that runs your company — it's right there."
- **Community and scale figures**: "The project is MIT-licensed and has crossed **74k+ stars** on GitHub — adapters, skills, and plugins come from the community as well as the core team. File issues, read the source when the docs fall short, and ship the integration you need instead of waiting for a roadmap."
  - "74k+ stars and a public roadmap on GitHub."
  - "Community adapters and skills."
  - "Contributions welcome — the CONTRIBUTING.md is real."
- **Stat strip**: "**74k+** GitHub stars and counting" · "**MIT** licensed — fork it, ship it" · "**100%** of your data stays on your infra."
- The page's chosen pull-quote: **"The honest answer to 'where does our data go' should be: nowhere it wasn't already. Open source and self-hosted is how we make that answer true."**

## Definitions and terminology

- **Self-hosted** — you run the instance on your own machines or cloud, with your own provider keys.
- **MIT licence** — permissive: fork it, ship it, audit it.
- **"The install guide is the onboarding"** — no sales motion; the documentation is the funnel.
- **Public roadmap** — issues and direction visible on GitHub.

## Evidence and examples

**Re-tabulated UI mock-ups:**

*"terminal"* — the install transcript, shared with `paperclip-security.web.md` and `paperclip-extensions.web.md`:
```
$ git clone github.com/paperclipai/paperclip
$ cd paperclip && docker compose up
✓ Paperclip running at http://localhost:3000
→ Hire your first agent to get started
```

*"Org chart"* — You (CEO · Human) · Atlas (CTO · claude) · CodexCoder (Engineer · codex) · Vera (QA · claude) · Sable (Designer · hermes)

*"Approval request"* — Awaiting your approval: Publish "Comparing agent runtimes" to the blog. Requested by Scribe (Content) · final render attached · goal: Organic growth. **Approve** / **Request changes**.

*"Extensions"* — codex_local (Adapter, Installed) · claude_local (Adapter, Installed) · hermes_gateway (Adapter, Installed) · prepare-pr (Skill, Company-wide) · crm-tools (MCP, Connected)

**Repository**: https://github.com/paperclipai/paperclip · **Install guide**: `docs.paperclip.ing/guides/getting-started/installation/`

**Star-count timeline across the corpus** (each figure from a different source and date — assembled here because this page is where the question lands):

| Date | Figure | Source | Status |
|---|---|---|---|
| ~April 2026 ("under three weeks" from a March launch) | 44.000 | `aienterprise-run-company-agents.web.md` | third-party, dated |
| April 2026 | 53.487 | `rywalker-paperclip-research.web.md` | **non-verbatim reconstruction, unverified** |
| June 2026 | 69.955 | `rywalker-paperclip-research.web.md` | **non-verbatim reconstruction, unverified** |
| August 2026 | 74k+ | **this page** | vendor's own, most recent |

## Inconsistencies / open questions

- **Vendor marketing**, and the star count is a vanity metric. GitHub stars measure attention, not adoption, production use, or fitness. A business audience will hear it as adoption; it is not.
- **The April figures conflict**: 44.000 (a newsletter, "under three weeks" after a March launch) vs. 53.487 (an analyst page, April) — nine thousand apart in the same month, and neither is verifiable here. If a number is used at all, use **74k+ (paperclip.ing, August 2026)** and say where it came from.
- **"100% of your data stays on your infra" is not literally true and the site knows it.** `paperclip-security.web.md`'s own sandbox allow-list shows `api.anthropic.com · model provider · allow`. Prompts, code and task content go to whichever model provider you configured. The accurate claim is that *Paperclip* does not receive your data — the model provider still does. **This is the correction to make out loud if the talk uses the self-hosting argument with a compliance-minded audience.**
- **"No waitlist"** contradicts `paperclip-home.web.md`, whose hero button is "Join the waitlist" (with "or install the local version" beside it). A hosted offering appears to be coming; nothing in the corpus describes it.
- **The community-health picture is one-sided.** This page says 74k+ stars, community adapters, a real CONTRIBUTING.md. `rywalker-paperclip-research.web.md` reports 4.953 open issues against 105 historical contributors and pseudonymous, unfunded leadership — a very different reading of the same project, and unverified. Neither view should be presented alone.
- "Audit the code that runs your company — it's right there" is a real property of MIT-licensed software and a rhetorical one in practice: nobody audits a large TypeScript codebase before installing it. Worth saying plainly rather than repeating.
- No support model, no SLA, no commercial entity — stated as a strength here, named as the disqualifying weakness for enterprises in `rywalker-paperclip-research.web.md` ("**No apto** para empresas que necesitan responsabilidad de proveedor o SLAs").

## Images / diagrams

No images. `metadata.yaml` lists no assets; the page's visuals are HTML/CSS mock-ups, re-tabulated under Evidence above. The companion folder `paperclip-open-source.web/images/` exists and is empty, which is a valid state.

## Raw / preserved excerpts

> # Your company. Your servers. Your keys.
>
> Paperclip is open source and self-hosted. The agents that run your business run on your infrastructure, with your API keys, under your control — clone it from GitHub and own the whole stack.

> ## From git clone to a running company
>
> One repository, one deployment. Clone it, add your API keys, and hire your first agent in minutes. No sales call, no waitlist, no usage meter phoning home — the install guide is the onboarding.
>
> - Single deployment, standard tooling
> - Works with the model providers you already pay
> - Upgrade on your schedule, from the repo

> ## The trust model is: you don't have to trust us
>
> Your tasks, threads, documents, and keys never leave your infrastructure. For work that touches customer data, legal reviews, or unreleased code, "it runs on our servers" isn't a feature — it's the requirement.
>
> - Data, prompts, and artifacts stay on your servers
> - Bring your own keys; rotate them your way
> - Audit the code that runs your company — it's right there

> ## Built in the open, extended by everyone
>
> The project is MIT-licensed and has crossed 74k+ stars on GitHub — adapters, skills, and plugins come from the community as well as the core team. File issues, read the source when the docs fall short, and ship the integration you need instead of waiting for a roadmap.
>
> - 74k+ stars and a public roadmap on GitHub
> - Community adapters and skills
> - Contributions welcome — the CONTRIBUTING.md is real

> "The honest answer to 'where does our data go' should be: nowhere it wasn't already. Open source and self-hosted is how we make that answer true."

> ## Clone it and own it
>
> The whole platform is a git clone away.
