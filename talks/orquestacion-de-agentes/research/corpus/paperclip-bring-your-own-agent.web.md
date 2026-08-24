---
source_file: paperclip-bring-your-own-agent
source_type: web-capture
ingested_at: 2026-08-24
---

# Paperclip — Bring Your Own Agent ("Bring the agents and models you already trust")

## Provenance
- Original location: `research/web/paperclip-bring-your-own-agent/`
- Format: web capture (`page.md` from `original.html`, 115.805 bytes; 3 assets)
- URL: https://paperclip.ing/product/bring-your-own-agent/
- Author / source: Paperclip (vendor marketing site) — **primary vendor source, marketing register**
- Date of original: page announces "Latest release v2026.817.0 is live (August 17, 2026)"
- Captured: 2026-08-24T15:56:32Z · HTTP 200
- Extraction quality: **good.** All prose recovered; UI mock-ups flattened and re-tabulated below. Three SVG logos captured.

## Key claims

- **The positioning sentence**: **"Paperclip is a workforce layer, not a model."** "Adapters wire real coding agents — Claude, Codex, Hermes, and more — into your org chart, running on your own API keys. Swap the model behind a role without rewriting the job."
- **What an adapter is, and why it matters** — the sharpest definition on the site: "An adapter is the bridge between Paperclip and the AI system that actually runs an agent. **Without one an agent is just a record in a database; with one it is a working member of your team.**"
- **Named adapters**: `claude_local`, `codex_local`, `gemini_local`, `hermes_local` "and more" — local runtimes on your machine, or gateway variants for hosted runs. "Pick the adapter per agent and change it any time."
- **Stat strip**: "**7** agent adapters ship in the box" · "**Yours** — API keys, models, and infrastructure" · "**Any role** — swap its model without a rewrite."
- **Your keys, your bill**: "Adapters run on the keys you already pay for — ANTHROPIC_API_KEY for Claude, OPENAI_API_KEY for Codex — set as environment variables you control. **Nothing routes through a Paperclip meter: the provider bill is yours, and so is the data path.**"
- **Roles and runtimes are separate, so model choice becomes a dial**: "the same job description can run on one model today and another tomorrow. **The docs' own advice — a capable model for the CEO, cheaper models for workers — becomes a per-role dial you tune as you learn what each job actually needs.**"
  - "Choose the model per agent — reasoning-heavy for judgment, cheaper for volume."
  - "Change the model behind a role without touching its instructions."
  - "Match cost to the work: frontier models for judgment, cheap models for the rest."
- The page's chosen pull-quote: **"The workforce layer shouldn't pick your models for you. Bring the agents you already trust, on your own keys — and swap the runtime behind a role whenever a better one ships."**

## Definitions and terminology

- **Workforce layer** — Paperclip's own term for what it is: the management tier above the runtimes, not a model or an agent itself.
- **Adapter** — "the bridge between Paperclip and the AI system that actually runs an agent."
- **Local adapter** — runs the agent runtime on your machine (`claude_local`, `codex_local`, `gemini_local`, `hermes_local`).
- **Gateway adapter** — the variant for hosted runs (`hermes_gateway` appears in the demo extension list; `openclaw_gateway` is named in `aienterprise-run-company-agents.web.md`).
- **Role/runtime separation** — the job description is independent of the model executing it.
- **Per-role model assignment** — the cost-to-capability dial.

## Evidence and examples

**The "Works with any agent" strip** — eight runtimes named: **Claude · Codex · Gemini · Cursor · Hermes · OpenClaw · Pi · OpenCode.** (Same list as `paperclip-home.web.md`.)

**Re-tabulated UI mock-ups:**

*"Extensions"* — codex_local (Adapter, Installed) · claude_local (Adapter, Installed) · hermes_gateway (Adapter, Installed) · prepare-pr (Skill, Company-wide) · crm-tools (MCP, Connected)

*"Org chart"* — the demo company, showing three different runtimes staffing five roles:

| Member | Title | Runtime |
|---|---|---|
| You | CEO | Human |
| Atlas | CTO | claude |
| CodexCoder | Engineer | codex |
| Vera | QA | claude |
| Sable | Designer | hermes |

*"Budgets — July"* — Atlas · CTO $186 / $300 · CodexCoder · Eng $184 / $250 · Vera · QA $57 / $150 · Scribe · Content $91 / $100

*"terminal"* —
```
$ git clone github.com/paperclipai/paperclip
$ cd paperclip && docker compose up
✓ Paperclip running at http://localhost:3000
→ Hire your first agent to get started
```

**Named environment variables**: `ANTHROPIC_API_KEY` (Claude), `OPENAI_API_KEY` (Codex).

**Documentation link exposed** (not captured): the adapter guide at `docs.paperclip.ing/guides/org/agent-adapters/`.

## Inconsistencies / open questions

- **The adapter count does not reconcile.** This page claims "**7** agent adapters ship in the box" and names four (`claude_local`, `codex_local`, `gemini_local`, `hermes_local`) "and more". `aienterprise-run-company-agents.web.md` (April 2026) enumerates exactly seven, but a *different* seven: claude_local, codex_local, gemini_local, cursor, process, http, openclaw_gateway — note that list has no Hermes and includes two non-LLM adapters. The eight-name logo strip is a third list. **No slide should enumerate adapters without picking one dated source and saying so.**
- **Vendor marketing.** No adapter is demonstrated; the mechanics of a local adapter (does it drive a CLI? a session? a container?) are never described.
- **"Nothing routes through a Paperclip meter"** is a claim about a self-hosted product metering nothing — trivially true today, and it sits oddly beside the home page's waitlist for something evidently hosted.
- The cost advice ("a capable model for the CEO, cheaper models for workers") is attributed to "the docs' own advice" — a source outside the corpus. It is also unexamined: a manager agent that plans badly is the most expensive failure in the system, but so is a cheap worker that produces work a human must redo. `anthropic-multi-agent-research.web.md` supplies the measured version of the same trade (Opus lead + Sonnet subagents, and "upgrading to Claude Sonnet 4 is a larger performance gain than doubling the token budget on Claude Sonnet 3.7").
- **The composition risk is unaddressed**, as on `paperclip-security.web.md`: bringing your own agent means inheriting your own agent's security posture. The only CVE in the corpus (CVE-2026-33579, OpenClaw privilege escalation, `aienterprise-run-company-agents.web.md`) is precisely a vulnerability in a runtime this page invites you to hire.
- "Hermes", "Pi" and "OpenClaw" are named as supported runtimes with no further description anywhere in the corpus.

## Images / diagrams

Bytes are on disk in the companion folder. All three are third-party provider logos from the "Works with any agent" strip, where the remaining five runtimes (Claude, Codex-as-text, Cursor, Hermes, OpenClaw, Pi) appear as plain text.

- `paperclip-bring-your-own-agent.web/images/OpenAI-white-monoblossom.svg`
  - Provenance: the OpenAI mark in the runtime strip, alt text "OpenAI", labelling the entry "Codex". White/dark-theme variant.
  - <!-- pending: process_images -->
- `paperclip-bring-your-own-agent.web/images/google-gemini.svg`
  - Provenance: the Gemini mark in the runtime strip, alt text "Gemini".
  - <!-- pending: process_images -->
- `paperclip-bring-your-own-agent.web/images/opencode-logo-dark.svg`
  - Provenance: the OpenCode mark in the runtime strip, alt text "OpenCode". Dark-theme variant.
  - <!-- pending: process_images -->

## Raw / preserved excerpts

> # Bring the agents and models you already trust
>
> Paperclip is a workforce layer, not a model. Adapters wire real coding agents — Claude, Codex, Hermes, and more — into your org chart, running on your own API keys. Swap the model behind a role without rewriting the job.

> ## Claude, Codex, Hermes — wired into the org chart
>
> An adapter is the bridge between Paperclip and the AI system that actually runs an agent. Without one an agent is just a record in a database; with one it is a working member of your team. claude_local, codex_local, gemini_local, hermes_local and more connect the coding agents you already use — local on your machine, or gateway variants for hosted runs.
>
> - claude_local, codex_local, gemini_local, hermes_local, and more built in
> - Local runtimes on your machine, or gateway variants for hosted runs
> - Pick the adapter per agent and change it any time

> ## Your API keys, your infrastructure
>
> Adapters run on the keys you already pay for — ANTHROPIC_API_KEY for Claude, OPENAI_API_KEY for Codex — set as environment variables you control. Nothing routes through a Paperclip meter: the provider bill is yours, and so is the data path.
>
> - Bring your own provider keys; rotate them your way
> - No usage meter phoning home — you pay the provider directly
> - Runs on your infrastructure, local or gateway

> ## Swap the model behind a role without rewriting the job
>
> Roles and runtimes are separate, so the same job description can run on one model today and another tomorrow. The docs' own advice — a capable model for the CEO, cheaper models for workers — becomes a per-role dial you tune as you learn what each job actually needs.
>
> - Choose the model per agent — reasoning-heavy for judgment, cheaper for volume
> - Change the model behind a role without touching its instructions
> - Match cost to the work: frontier models for judgment, cheap models for the rest

> "The workforce layer shouldn't pick your models for you. Bring the agents you already trust, on your own keys — and swap the runtime behind a role whenever a better one ships."

> ## Bring your own agents
>
> Connect the agents and models you already trust — on your keys, in minutes.
