---
source_file: paperclip-extensions
source_type: web-capture
ingested_at: 2026-08-24
---

# Paperclip — Skills & Extensions ("Skills, plugins, and MCP")

## Provenance
- Original location: `research/web/paperclip-extensions/`
- Format: web capture (`page.md` from `original.html`, 79.757 bytes; no assets)
- URL: https://paperclip.ing/product/extensions/
- Author / source: Paperclip (vendor marketing site) — **primary vendor source, marketing register**
- Date of original: page announces "Latest release v2026.817.0 is live (August 17, 2026)"
- Captured: 2026-08-24T15:56:30Z · HTTP 200
- Extraction quality: **good.** All prose recovered; UI mock-ups flattened and re-tabulated below. No images on the page.

## Key claims

- **The three layers**: "Encode your procedures as skills, extend the platform with plugins, and give agents live tools over MCP. The runtimes behind your agents live on their own page — this is everything you layer on top."
- **A skill is codified institutional procedure**: "A skill is a procedure an agent can be trusted with: how you prepare a PR, run a release, write a customer email. Write it once and every agent with the skill follows it — **your institutional knowledge stops living in one person's head**."
  - "Skills version like code and ship like packages."
  - "Company-wide or per-role skill assignment."
  - **"Agents cite the skill they followed in the run log."** — the audit hook: procedure compliance is recorded, not assumed.
- **Plugins extend the platform, not the prompt**: "Plugins add new capabilities to Paperclip itself — integrations, custom workflows, UI panels." Plugin SDK with a local development loop.
- **MCP gives agents live tools**: "MCP servers give agents live tools: your database, your CRM, your observability stack. Agents discover and use them like any other tool." MCP tool discovery per agent, with permissions.
- **Governance extends to tools**: **"Integrations inherit governance: gates apply to tools too."**
- **Adapters are deliberately elsewhere**: "The runtimes that power your agents — Claude, Codex, Hermes and more, on your own keys — get their own home so this page can stay about what you build on top."
- **Stat strip**: "**Skills** — your procedures, versioned like code" · "**Plugins** — extend the platform itself" · "**MCP** — tools plug straight into agents."
- The page's chosen pull-quote: **"Institutional knowledge shouldn't live in one person's head. Write the procedure down once as a skill, and every agent in the company ships it your way."**

## Definitions and terminology

- **Skill** — a written procedure an agent follows: how you prepare a PR, run a release, write a customer email. Versioned like code, shipped like a package, assigned company-wide or per role, cited in the run log.
- **Plugin** — a capability added to Paperclip itself: integrations, custom workflows, UI panels. Built against a Plugin SDK with a local development loop.
- **MCP server** — a live tool endpoint (database, CRM, observability stack) that agents discover and use like any other tool, subject to per-agent permissions.
- **Skill Studio** — named on `paperclip-product.web.md` as the authoring surface; not described on this page.
- **"Gates apply to tools too"** — approval gates from `paperclip-governance.web.md` extend to integration and MCP actions.

## Evidence and examples

**Named example skills**: how you prepare a PR · run a release · write a customer email. The demo extension list shows `prepare-pr` as a company-wide skill.

**Re-tabulated UI mock-ups:**

*"Extensions"* — the page's hero widget, and the clearest single picture of the three layers coexisting:

| Item | Kind | State |
|---|---|---|
| codex_local | Adapter | Installed |
| claude_local | Adapter | Installed |
| hermes_gateway | Adapter | Installed |
| prepare-pr | Skill | Company-wide |
| crm-tools | MCP | Connected |

*"Org chart"* — You (CEO · Human) · Atlas (CTO · claude) · CodexCoder (Engineer · codex) · Vera (QA · claude) · Sable (Designer · hermes)

*"Daily brief — Tuesday"* — Competitor X shipped usage-based pricing [source] · Two enterprise threads mention agent budgets [source] · Regulatory draft affects EU deployments [source]. "3 claims verified · 1 refuted and omitted."

*"terminal"* —
```
$ git clone github.com/paperclipai/paperclip
$ cd paperclip && docker compose up
✓ Paperclip running at http://localhost:3000
→ Hire your first agent to get started
```

**Adapter mention**: "Claude, Codex, and Hermes via local or gateway adapters. Your keys, your infrastructure, swappable per role."

## Inconsistencies / open questions

- **Vendor marketing.** No skill format, no example skill file, no SDK detail, no MCP configuration example.
- **"Agents cite the skill they followed in the run log" is the most useful claim here for a governance talk** — it makes procedure adherence auditable rather than aspirational — and it is asserted once, with no mechanism. Whether the citation is enforced or self-reported is exactly the distinction that matters, and the page does not say.
- **Skills vs. evals.** `paperclip-product.web.md` groups skills with evals, saved test runs, active learning loops and "performance reviews for agents" under Agent Employee Training. **This page covers only skills**; the measurement half of that area has no page in the corpus at all. If the talk wants to say anything about evaluating agents, `anthropic-multi-agent-research.web.md` is the source with substance (LLM-as-judge rubrics, small-sample evals, human evaluation catching what automation misses).
- **"Gates apply to tools too"** is a significant governance claim — that an MCP tool call can be stopped at a human gate — but `paperclip-governance.web.md` never mentions tool-level gating, listing only external posts, spend, deploys and "anything you define". Whether tool calls are individually gateable is unresolved.
- MCP permissions are "per agent, with permissions"; the permission model is not described, and does not obviously map to the roles-and-grants model on `paperclip-security.web.md`.
- The page draws a clean line between skills (procedure) and plugins (platform), but `SKILL.md` on `paperclip-home.web.md` is described as how agents "discover the context they need" — a third meaning of *skill*, closer to a bootstrap file than to a codified procedure. The vocabulary is not consistent across the site.

## Images / diagrams

No images. `metadata.yaml` lists no assets; the page's visuals are HTML/CSS mock-ups, re-tabulated under Evidence above. The companion folder `paperclip-extensions.web/images/` exists and is empty, which is a valid state.

## Raw / preserved excerpts

> # Skills, plugins, and MCP
>
> Encode your procedures as skills, extend the platform with plugins, and give agents live tools over MCP. The runtimes behind your agents live on their own page — this is everything you layer on top.

> ## Your procedures, packaged and reusable
>
> A skill is a procedure an agent can be trusted with: how you prepare a PR, run a release, write a customer email. Write it once and every agent with the skill follows it — your institutional knowledge stops living in one person's head.
>
> - Skills version like code and ship like packages
> - Company-wide or per-role skill assignment
> - Agents cite the skill they followed in the run log

> ## Extend the platform, not just the prompt
>
> Plugins add new capabilities to Paperclip itself — integrations, custom workflows, UI panels. MCP servers give agents live tools: your database, your CRM, your observability stack. Agents discover and use them like any other tool.
>
> - Plugin SDK with a local development loop
> - MCP tool discovery per agent, with permissions
> - Integrations inherit governance: gates apply to tools too

> ## Bringing your own agent? That's its own page
>
> The runtimes that power your agents — Claude, Codex, Hermes and more, on your own keys — get their own home so this page can stay about what you build on top. Head there to wire up an adapter and pick the model behind each role.
>
> - Claude, Codex, and Hermes via local or gateway adapters
> - Your keys, your infrastructure, swappable per role

> "Institutional knowledge shouldn't live in one person's head. Write the procedure down once as a skill, and every agent in the company ships it your way."

> ## Extend Paperclip your way
>
> Skills for your process, plugins for the platform, MCP for your tools.
