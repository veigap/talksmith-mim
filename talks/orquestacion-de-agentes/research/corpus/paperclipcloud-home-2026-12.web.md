---
source_file: paperclipcloud-home-2026-12
source_type: web-capture
ingested_at: 2026-12-10
---

# PaperclipCloud (paperclipcloud.com) — third-party managed Paperclip hosting, home page, December 2026

## Provenance
- Original location: `research/web/paperclipcloud-home-2026-12/`
- Format: web capture (`page.md` from `original.html`, 58.432 bytes; 17 unique assets). `page.md` is 6.309 characters with headings, so it is the primary text. `original.html` was also read for the footer, `<meta>` description and JSON-LD, which `page.md` does not include. The pricing comes from those.
- URL: https://paperclipcloud.com/
- Page title: "PaperclipCloud — Managed Paperclip Hosting | Deploy in 60 Seconds"
- Author / source: **PaperclipCloud**. Footer: "© 2026 PaperclipCloud. All rights reserved. Built by @muhajirdev" (links to `github.com/muhajirdev`). JSON-LD `provider`: Organization "PaperclipCloud".
- Date of original: fetched 2026-12-10T13:22:23Z (HTTP 200).
- **Not a Paperclip (paperclip.ing / Paperclip Labs, Inc) source.** This is a separate commercial host selling managed Paperclip. Treat its claims about Paperclip as a reseller's marketing. Its claims about its own service (price, setup time, guarantee) are its own and were not checked.

## Key claims

- **What it sells**: managed hosting of Paperclip. JSON-LD: "Managed cloud hosting for Paperclip — the open-source AI agent orchestration platform." Hero: "We deploy Paperclip in **60 seconds**. Fully managed."
- **Pitch against self-hosting**: "You've seen what Paperclip AI can do. But getting it running yourself? Cryptic errors. 2 AM debugging. Praying it doesn't break. You didn't start a business to become a DevOps engineer."
- **Guarantee**: "Still fighting errors after 24 hours? Full refund. No questions."
- **Pricing (stated in page metadata and structured data only; the visible text shows plan tiers but no prices)**:
  - `<meta name="description">`: "… Plans from **$21/mo**."
  - JSON-LD `offers` (USD, `priceValidUntil` 2027-12-31):
    - **Hobby — $21** — "Stop configuring. Start building. — 1 company • Standard server" — availability **OutOfStock**
    - **Entrepreneur — $69** — "Replace your first hire — Up to 5 companies • Faster server" — InStock
    - **Scale — $149** — "Build a 10-person team — Unlimited companies • Fastest server" — InStock
  - The visible plan selector matches the tiers: "1 company · 5 companies · Unlimited". The JSON-LD gives no billing period; the meta description's "/mo" implies monthly.
- **Affiliation with the Paperclip project — none stated either way.** The page has no "official", "partner", "affiliated", "unofficial", "independent", "not endorsed" or trademark statement, and does not mention Paperclip Labs or the `paperclipai` GitHub org (grep of `original.html` for each term: zero hits). What the page does show:
  - It calls the product "Paperclip AI" / "Paperclip" throughout and copies Paperclip's own lines ("If OpenClaw is an employee, Paperclip is the entire company"; "any agent that can receive a heartbeat").
  - The footer heading **"Zero Human Ecosystem"** lists PaperclipCloud, ZeroHuman — Service (thezerohuman.company), Academy — Education (zerohuman.academy) and **Paperclip.ing**, so it links the official site under its own "ecosystem" heading.
  - A top banner advertises a **competitor of Paperclip**: "Don't like Paperclip? Whip Computer is simpler, multiplayer, and actually powerful" (links `whip.computer/vs/paperclip`). The support chat widget is also served from `whip.computer` (`data-whip="paperclipcloud-support-chat-…"`).
- **Agents offered at sign-up**: Claude Code, Codex, OpenCode, PI Agent, Hermes, OpenClaw. FAQ: "Use Claude, GPT, Gemini, OpenClaw, Codex … Bring your own API keys." "Your existing Claude Code subscription works with PaperclipCloud." "Free models are supported."
- **Service claims**: servers, database and Paperclip pre-installed; SSL and domain auto-configured; backups, monitoring and auto-updates; "Agents run 24/7"; "Enterprise security — encrypted, firewalled, isolated"; "Each deployment runs in an isolated environment with encrypted data at rest and in transit."
- **Upsell**: "We'll build your entire AI workforce for you … Book a free strategy call" (`/zerohuman`).
- **Social proof**: "Trusted by founders, executives, and engineers at" LaundryGO, Mucuans, NetronEats, NewYou, Darisini, Quran.com, POSI, mimpi.mu, ITB, Lumina Technologies, Anvil Robotics (logo strip).

## Definitions and terminology

- **PaperclipCloud** (one word, paperclipcloud.com) — this third-party managed host. **Not the same thing as "Paperclip Cloud"** (two words), the vendor's own invite-only hosted beta reached through paperclip.ing/waitlist (`paperclip-cloud-waitlist-2026-12.web.md`). The near-identical names are the main risk for the deck.
- **Managed Paperclip hosting** — someone else runs the Paperclip server, database, SSL and backups. The customer still brings model-provider keys or subscriptions.
- **Zero Human** — the operator's wider brand (service, academy, "AI company" templates).

## Evidence and examples

**"Traditional vs PaperclipCloud" comparison (the page's framing of self-hosting):**

| Self-hosting (per PaperclipCloud) | PaperclipCloud |
|---|---|
| Purchase a VPS or Mac mini ($799) · Install Node.js 20+ and pnpm · Set up PostgreSQL database · Clone and configure Paperclip · Configure AI providers & API keys · Set up governance & org chart · Configure SSL & domain · Set up monitoring & backups · Debug cryptic error messages · Google every error message you get · Start over when something breaks — **Total time 8+ hours** | "Recommended — <1 min. Sign up, connect your AI, deploy — done." |
| ⚠️ Only accessible from that one machine · Cannot manage from phone or other devices · No security — exposed keys, no SSL · Agents stop when your laptop sleeps · Data loss risk — no automatic backups · Can't share with co-founders or team · Hours debugging cryptic error messages | Servers, database and Paperclip already set up · SSL & domain auto-configured · Backups, monitoring and auto-updates included · Access from any device · Agents run 24/7 · Enterprise security |

**Footer navigation**: Product (VPS Alternative, Company Templates, API Documentation, Claude Integration) · Learn (Tutorial, FAQ, Common Errors, vs OpenClaw, SaaS Example, Content Example) · Zero Human Ecosystem (PaperclipCloud, ZeroHuman — Service, Academy — Education, Paperclip.ing).

## Inconsistencies / open questions

**Against the official December captures and older corpus records:**

- [verified] **Its self-hosting checklist uses outdated requirements.** "Install Node.js 20+ and pnpm … Set up PostgreSQL database … Clone and configure Paperclip" matches the older records (`aienterprise-run-company-agents.web.md`, `github-paperclip-repo.web.md`). The official December sources say Node.js **24.11+**, a one-command `npx paperclipai@latest onboard --yes`, and an **embedded** PostgreSQL that needs no setup (`github-paperclip-readme-2026-12.web.md`, `paperclip-open-source-2026-12.web.md`). Checked by comparing the checklist with both December records. The "8+ hours" estimate is the seller's and rests on an install path the vendor has since simplified.
- [verified] **Several of its "self-hosting" drawbacks are contradicted by official docs.** "Only accessible from that one machine", "Cannot manage from phone", "Can't share with co-founders or team" describe only the default `local_trusted` mode. The official README and product page document `authenticated` mode with `--bind lan` / `--bind tailnet`, multiple human users with four roles, and a responsive installable web UI for phones. Checked against `paperclip-open-source-2026-12.web.md` and `github-paperclip-readme-2026-12.web.md`.
- [verified] **"Self-hosted only, no managed cloud" (`aienterprise-run-company-agents.web.md`) is outdated in a second way.** Besides the vendor's invite-only beta, a third party sells paid, immediately available managed Paperclip hosting (this page, plans from $21/mo). This shows the offering exists; whether it works as advertised was not checked.
- [verified] **The official December captures never mention paperclipcloud.com.** A case-insensitive grep for "paperclipcloud" across the product-page, README and waitlist captures returned no hits. The official pages name only "Paperclip Cloud" via paperclip.ing/waitlist, described as invite-only and free during the beta. Paid, self-serve and live (this site) vs. free, invite-only and beta (the vendor's) suggests these are different offerings.
- [open question] **Is PaperclipCloud affiliated with or endorsed by Paperclip Labs?** The page states nothing either way. Evidence against official status: a separate copyright holder, "Built by @muhajirdev", no mention on official pages, and a banner promoting a competitor of Paperclip. Evidence that could be read as association: the "Zero Human Ecosystem" footer links Paperclip.ing, and the brand name is nearly identical. A statement from paperclip.ing or a terms/about page on paperclipcloud.com (not captured) would settle it. **Until then, call it "a third-party host" and never "Paperclip's cloud".**
- [open question] **Pricing is not in the visible text.** $21/$69/$149 come from the meta description and JSON-LD. The Hobby tier is marked `OutOfStock`. Billing period is implied monthly ("/mo") only by the meta description. A pricing or checkout page would confirm.
- [open question] "60 seconds", "<1 min", "24h guarantee / full refund", "Enterprise security", and the customer-logo strip are unverified marketing. Whether the listed companies actually use the service was not checked.
- [open question] Its FAQ says one deployment runs "multiple companies with complete data isolation", which is consistent with the official README ("company-scoped data and access checks"). "Complete" is the reseller's word.

## Images / diagrams

Bytes are on disk in the companion folder. No diagrams: the images are agent-picker icons and the customer-logo strip.

**Agent picker ("Which agent do you want to use?")**

- `paperclipcloud-home-2026-12.web/images/claude.png`
  - Provenance: `/agents/claude.png`; alt "Claude Code".
  - <!-- pending: process_images -->
- `paperclipcloud-home-2026-12.web/images/codex.png`
  - Provenance: `/agents/codex.png`; alt "Codex".
  - <!-- pending: process_images -->
- `paperclipcloud-home-2026-12.web/images/opencode.png`
  - Provenance: `/agents/opencode.png`; alt "OpenCode".
  - <!-- pending: process_images -->
- `paperclipcloud-home-2026-12.web/images/pi.svg`
  - Provenance: `/agents/pi.svg`; alt "PI Agent".
  - <!-- pending: process_images -->
- `paperclipcloud-home-2026-12.web/images/hermes.ico`
  - Provenance: `/agents/hermes.ico`; alt "Hermes".
  - <!-- pending: process_images -->
- `paperclipcloud-home-2026-12.web/images/openclaw.png`
  - Provenance: `/agents/openclaw.png`; alt "OpenClaw".
  - <!-- pending: process_images -->

**Customer-logo strip ("Trusted by founders, executives, and engineers at")**

- `paperclipcloud-home-2026-12.web/images/laundrygo-go-gray.svg`
  - Provenance: hot-linked from `laundrygo.id`; alt "LaundryGO".
  - <!-- pending: process_images -->
- `paperclipcloud-home-2026-12.web/images/mucuans.png`
  - Provenance: `/logos/mucuans.png`; alt "Mucuans".
  - <!-- pending: process_images -->
- `paperclipcloud-home-2026-12.web/images/netroneats.png`
  - Provenance: `/logos/netroneats.png`; alt "NetronEats".
  - <!-- pending: process_images -->
- `paperclipcloud-home-2026-12.web/images/newyou-play.png`
  - Provenance: `/logos/newyou-play.png`; alt "NewYou".
  - <!-- pending: process_images -->
- `paperclipcloud-home-2026-12.web/images/darisini.svg`
  - Provenance: `/logos/darisini.svg`; alt "Darisini".
  - <!-- pending: process_images -->
- `paperclipcloud-home-2026-12.web/images/quran.png`
  - Provenance: `/logos/quran.png`; alt "Quran.com".
  - <!-- pending: process_images -->
- `paperclipcloud-home-2026-12.web/images/posi.png`
  - Provenance: `/logos/posi.png`; alt "POSI".
  - <!-- pending: process_images -->
- `paperclipcloud-home-2026-12.web/images/mimpi.svg`
  - Provenance: `/logos/mimpi.svg`; alt "mimpi.mu".
  - <!-- pending: process_images -->
- `paperclipcloud-home-2026-12.web/images/itb.png`
  - Provenance: `/logos/itb.png`; alt "ITB".
  - <!-- pending: process_images -->
- `paperclipcloud-home-2026-12.web/images/lumina.svg`
  - Provenance: `/logos/lumina.svg`; alt "Lumina Technologies".
  - <!-- pending: process_images -->
- `paperclipcloud-home-2026-12.web/images/anvil.png`
  - Provenance: `/logos/anvil.png`; alt "Anvil Robotics".
  - <!-- pending: process_images -->

## Raw / preserved excerpts

> [Don't like Paperclip? Whip Computer is simpler, multiplayer, and actually powerful] (https://whip.computer/vs/paperclip)
>
> Managed Paperclip AI
>
> # You've seen what Paperclip AI can do.
>
> But getting it running yourself? Cryptic errors. 2 AM debugging. Praying it doesn't break.
>
> You didn't start a business to become a DevOps engineer.
>
> (If you enjoy debugging SSL certificates at 2 AM, this isn't for you.)
>
> We deploy Paperclip in **60 seconds**. Fully managed.
>
> Still fighting errors after 24 hours? Full refund. No questions.
>
> Which agent do you want to use? — Claude Code · Codex · OpenCode · PI Agent · Hermes · OpenClaw
>
> How many companies do you want to automate? — 1 company · 5 companies · Unlimited — Sign in with Google — Watch it in action — Zero server setup · Running in 60s · 24h guarantee
>
> P.S. — That "permission requested" error? We see it every day. It's exactly why we built this.

> `<meta name="description" content="Deploy Paperclip in 60 seconds on managed cloud hosting. No VPS, no Mac mini, no DevOps. Org charts, governance, SSL, backups, and 24/7 uptime included. Plans from $21/mo."/>`

JSON-LD `SoftwareApplication` block, verbatim:

```json
{"@context":"https://schema.org","@type":"SoftwareApplication","name":"PaperclipCloud","url":"https://paperclipcloud.com","applicationCategory":"BusinessApplication","operatingSystem":"Web","description":"One-click deploy your autonomous AI company with Paperclip. Managed cloud hosting with org charts, governance, budgets, and 24/7 uptime.","offers":[{"@type":"Offer","name":"Hobby","price":"21","priceCurrency":"USD","priceValidUntil":"2027-12-31","availability":"https://schema.org/OutOfStock","description":"Stop configuring. Start building. — 1 company • Standard server"},{"@type":"Offer","name":"Entrepreneur","price":"69","priceCurrency":"USD","priceValidUntil":"2027-12-31","availability":"https://schema.org/InStock","description":"Replace your first hire — Up to 5 companies • Faster server"},{"@type":"Offer","name":"Scale","price":"149","priceCurrency":"USD","priceValidUntil":"2027-12-31","availability":"https://schema.org/InStock","description":"Build a 10-person team — Unlimited companies • Fastest server"}],"provider":{"@type":"Organization","name":"PaperclipCloud","url":"https://paperclipcloud.com"}}
```

JSON-LD `Organization`: `"description":"Managed cloud hosting for Paperclip — the open-source AI agent orchestration platform."`

> ## Traditional vs PaperclipCloud
>
> ### Self-hosting
>
> Purchase a VPS or Mac mini ($799) · Install Node.js 20+ and pnpm · Set up PostgreSQL database · Clone and configure Paperclip · Configure AI providers & API keys · Set up governance & org chart · Configure SSL & domain · Set up monitoring & backups · Debug cryptic error messages · Google every error message you get · Start over when something breaks · Total time 8+ hours
>
> That's the best case. Realistically you'll spend **a full day** fighting errors, reading docs, and debugging.

> ## Frequently asked questions
>
> **What is Paperclip?** If OpenClaw is an employee, Paperclip is the entire company. It manages org charts, budgets, goals, governance, and coordinates multiple AI agents working together.
>
> **Do I need a Mac mini or VPS?** Not with PaperclipCloud. We handle servers, database, SSL, backups, and monitoring — just sign in and deploy.
>
> **Can I bring my own AI models?** Absolutely. Use Claude, GPT, Gemini, OpenClaw, Codex — any agent that can receive a heartbeat. Bring your own API keys.
>
> **Can I use my existing Claude Code subscription?** Your existing Claude Code subscription works with PaperclipCloud.
>
> **Can I use free models?** Free models are supported. We'll let you know the technique. We're creating content about it, but if you're curious hit that chat button.
>
> **How is Paperclip different from OpenClaw?** If OpenClaw is an employee, Paperclip is the entire company. OpenClaw is one AI agent. Paperclip orchestrates many agents into a company with org charts, budgets, governance, and goal alignment.
>
> **Can I run multiple companies?** One deployment can run multiple companies with complete data isolation between them.
>
> **Is my data secure?** Each deployment runs in an isolated environment with encrypted data at rest and in transit. We never share your data.
>
> **Can you set this up in my company for me?** We'll build your entire AI workforce for you — agents, automations, workflows, integrations, everything. Book a free strategy call and we'll show you exactly how much you can save.

> PaperclipCloud — Managed hosting for Paperclip AI
>
> Zero Human Ecosystem: PaperclipCloud · ZeroHuman — Service (https://thezerohuman.company) · Academy — Education (https://zerohuman.academy) · Paperclip.ing (https://paperclip.ing)
>
> © 2026 PaperclipCloud. All rights reserved. Built by @muhajirdev (https://github.com/muhajirdev)
