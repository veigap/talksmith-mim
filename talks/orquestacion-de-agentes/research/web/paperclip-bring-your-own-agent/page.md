# Bring Your Own Agent — Adapters for Claude, Codex & Hermes | Paperclip

_Source: <https://paperclip.ing/product/bring-your-own-agent/>_

Latest release v2026.817.0 is live (August 17, 2026).

[See what's new](/changelog/v2026.817.0/)Product · Bring Your Own Agent

# Bring the agents and models you already trust

Paperclip is a workforce layer, not a model. Adapters wire real coding agents — Claude, Codex, Hermes, and more — into your org chart, running on your own API keys. Swap the model behind a role without rewriting the job.

[Install Paperclip](https://docs.paperclip.ing/guides/getting-started/installation/)[Read the docs](https://docs.paperclip.ing)Works with any agentClaude![OpenAI](/OpenAI-white-monoblossom.svg)Codex![Gemini](/google-gemini.svg)GeminiCursorHermesOpenClawPi![OpenCode](/opencode-logo-dark.svg)OpenCodeExtensionscodex_localAdapterInstalledclaude_localAdapterInstalledhermes_gatewayAdapterInstalledprepare-prSkillCompany-widecrm-toolsMCPConnected7agent adapters ship in the boxYoursAPI keys, models, and infrastructureAny roleswap its model without a rewriteAdapters

## Claude, Codex, Hermes — wired into the org chart

An adapter is the bridge between Paperclip and the AI system that actually runs an agent. Without one an agent is just a record in a database; with one it is a working member of your team. claude_local, codex_local, gemini_local, hermes_local and more connect the coding agents you already use — local on your machine, or gateway variants for hosted runs.

- claude_local, codex_local, gemini_local, hermes_local, and more built in
- Local runtimes on your machine, or gateway variants for hosted runs
- Pick the adapter per agent and change it any time
[Read the adapter guide→](https://docs.paperclip.ing/guides/org/agent-adapters/)Org chartYouCEO · HumanAtlasCTO · claudeCodexCoderEngineer · codexVeraQA · claudeSableDesigner · hermesYour keys

## Your API keys, your infrastructure

Adapters run on the keys you already pay for — ANTHROPIC_API_KEY for Claude, OPENAI_API_KEY for Codex — set as environment variables you control. Nothing routes through a Paperclip meter: the provider bill is yours, and so is the data path.

- Bring your own provider keys; rotate them your way
- No usage meter phoning home — you pay the provider directly
- Runs on your infrastructure, local or gateway
terminal

$ git clone github.com/paperclipai/paperclip

$ cd paperclip && docker compose up

✓ Paperclip running at http://localhost:3000

→ Hire your first agent to get started

Model fit

## Swap the model behind a role without rewriting the job

Roles and runtimes are separate, so the same job description can run on one model today and another tomorrow. The docs’ own advice — a capable model for the CEO, cheaper models for workers — becomes a per-role dial you tune as you learn what each job actually needs.

- Choose the model per agent — reasoning-heavy for judgment, cheaper for volume
- Change the model behind a role without touching its instructions
- Match cost to the work: frontier models for judgment, cheap models for the rest
Budgets — JulyAtlas · CTO$186 / $300CodexCoder · Eng$184 / $250Vera · QA$57 / $150Scribe · Content$91 / $100

> 

“The workforce layer shouldn’t pick your models for you. Bring the agents you already trust, on your own keys — and swap the runtime behind a role whenever a better one ships.”

## Keep exploring

[Product · Skills & ExtensionsSkills & ExtensionsEncode your procedures as skills, extend the platform with plugins, and give agents live tools over MCP.Learn more →](/product/extensions/)[Product · Open SourceOpen SourcePaperclip is open source and self-hosted.Learn more →](/product/open-source/)[Product · Org ChartOrg ChartStructure your AI workforce the way you would structure a company: roles, reporting lines, and real delegation.Learn more →](/product/org-chart/)

## Bring your own agents

Connect the agents and models you already trust — on your keys, in minutes.

[Install Paperclip](https://docs.paperclip.ing/guides/getting-started/installation/)[View on GitHub](https://github.com/paperclipai/paperclip)
