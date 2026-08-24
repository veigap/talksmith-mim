---
source_file: paperclip-security
source_type: web-capture
ingested_at: 2026-08-24
---

# Paperclip — Security ("Autonomy with a blast radius you set")

## Provenance
- Original location: `research/web/paperclip-security/`
- Format: web capture (`page.md` from `original.html`, 85.475 bytes; no assets)
- URL: https://paperclip.ing/product/security/
- Author / source: Paperclip (vendor marketing site) — **primary vendor source**
- Date of original: page announces "Latest release v2026.817.0 is live (August 17, 2026)"
- Captured: 2026-08-24T15:56:33Z · HTTP 200
- Extraction quality: **good.** All prose recovered; UI mock-ups flattened and re-tabulated below. No images on the page.
- **Register note:** this page is noticeably more hedged than the rest of the Paperclip site — repeated "depends on the provider and image you configure", "on providers that support network policy". That carefulness is itself worth noting; it reads as engineering-written rather than marketing-written.

## Key claims

- **The framing**: "Agents move fast; the damage they can do stays bounded." Runs can execute in isolated sandbox providers you configure, secret references resolve at runtime for the run that needs them, and the control plane self-hosts on infrastructure you control.
- **Sandboxed execution, hedged**: "Agents don't have to run loose on your box. Paperclip supports isolated execution workspaces, and projects can choose new, reused, or default workspace behavior. **When you run through a sandbox provider that supports network policy**, you restrict egress to the destinations a run actually needs. **Sandbox isolation and privilege boundaries depend on the provider and image you configure**, and providers track leases so environments get torn down and cleaned up when a run releases them."
- **Secrets are scoped and resolved late**: "Secret references can be bound to agent, project, routine, and environment config; **the server resolves them at runtime for the run being dispatched**. User-scoped values stay private to their owner — **never shown back to anyone, including admins**."
- **Permissions are explicit**: "company roles plus explicit permission grants decide who can assign work, manage members, or just watch… owner and admin get broad access, viewer none, and **assignment can be delegated**."
- **Self-hosted, with three deployment modes**: "Paperclip is self-hosted software: you run the instance, on your own machines or cloud, with your own model-provider keys. Pick a deployment mode to match your exposure — **localhost-only for a personal install, private over Tailscale or a VPN for a team, or an authenticated public service.** Because you host it, the data path is yours to govern."
- **Stat strip**: "**Sandboxed** execution via providers you configure" · "**Scoped** secret refs resolved per run at runtime" · "**Self-hosted** control plane on infrastructure you own."
- The page's chosen pull-quote: **"The point of self-hosting is that the honest answer to 'where does our data go' is: nowhere it wasn't already. You run it on your infrastructure, with the sandbox providers you choose and the permissions you grant — nothing more."**

## Definitions and terminology

- **Execution workspace** — an isolated worktree, per project, with `new` / `reused` / `default` behavior configurable per project.
- **Lease** — a provider-tracked hold on an environment for the duration of a run; on release the environment is torn down and cleaned.
- **Network policy / egress rule** — the allow-list restricting a run's outbound destinations; available only on providers that support it.
- **Deny by default** — the sandbox posture shown in the demo policy.
- **Secret reference** — a binding (to agent, project, routine or environment) that the server resolves at dispatch time into the actual credential.
- **User-scoped secret** — a value private to its owner, never displayed back, including to admins.
- **Company role + permission grant** — the two-part human authorization model: role for the baseline, explicit grants on top.
- **Deployment mode** — localhost-only · private (Tailscale/VPN) · authenticated public.

## Evidence and examples

**Re-tabulated UI mock-ups:**

*"Sandbox — network policy"* — header "Deny by default", context "run PAP-1042 · isolated workspace":

| Rule | Destination | Purpose | Verdict |
|---|---|---|---|
| egress | api.github.com | source + PRs | allow |
| egress | api.anthropic.com | model provider | allow |
| egress | registry.npmjs.org | package install | allow |
| egress | * everything else | no egress | **deny** |

This is the most concrete security artifact in the corpus: a three-destination allow-list for a single ticket's run. As a slide it makes "blast radius" tangible for a non-technical audience — the agent working on PAP-1042 can reach exactly three places on the internet.

*"Execution workspace"* — the lifecycle widget, decoded:

| Stage | Value | State |
|---|---|---|
| workspace | isolated worktree · per project | new / reused / default |
| lease | acquired for this run | held |
| privileges | set by provider + image | scoped |
| on release | environment torn down & cleaned | reclaimed |

*"Secret references"*

| Reference | Value | Resolution | Scope |
|---|---|---|---|
| ANTHROPIC_API_KEY | ●●●● | resolved at runtime | agent |
| GITHUB_TOKEN | ●●●● | resolved at runtime | project |
| DEPLOY_KEY | ●●●● | resolved at runtime | **user · private** |

*"terminal"* — the install transcript shown on this page and on `paperclip-open-source.web.md` and `paperclip-extensions.web.md`:

```
$ git clone github.com/paperclipai/paperclip
$ cd paperclip && docker compose up
✓ Paperclip running at http://localhost:3000
→ Hire your first agent to get started
```

**Documentation links the page exposes** (not captured): sandbox-provider reference (`docs.paperclip.ing/reference/adapters/sandbox-providers/`), secret scopes (`docs.paperclip.ing/administration/secret-scopes/`), deployment modes (`docs.paperclip.ing/reference/deploy/deployment-modes/`).

## Inconsistencies / open questions

- **The hedging is the finding.** Unlike every other Paperclip page, this one repeatedly disclaims: sandboxing is "via providers you configure", network policy applies only "on providers that support" it, and "sandbox isolation and privilege boundaries depend on the provider and image you configure." **Paperclip does not itself provide the isolation; it provides the configuration surface for whatever provider you bring.** Any slide claiming Paperclip sandboxes agents would overstate it — the accurate claim is that Paperclip lets you *express* the boundary.
- **Port conflict with the README reconstruction**: the terminal here shows `docker compose up` → port **3000**; `github-paperclip-repo.web.md` reports `pnpm dev` → port **3100**. Two install paths, two ports, neither corroborated.
- **SSO / GRC / RBAC** are claimed on `paperclip-product.web.md` under "Agentic OS" but never appear here, on the page that would carry them. The human authorization model described here is roles + grants, not RBAC in the enterprise sense, and there is no mention of an identity provider.
- **"Never shown back to anyone, including admins"** is a strong claim about user-scoped secrets with no supporting detail about storage or key management ("secrets stay in your configured host or secret provider").
- No security audit, penetration test, CVE history or disclosure policy appears anywhere in the corpus for Paperclip itself. The only CVE in the corpus is for **OpenClaw** (CVE-2026-33579, privilege escalation via the pairing mechanism), reported in `aienterprise-run-company-agents.web.md` — which matters here because that source connects OpenClaw into Paperclip via the gateway adapter. **The composition question — Paperclip's boundary is only as good as the runtime you hire — is not addressed by this page.**
- Self-hosting is presented as the answer to "where does our data go", but the model-provider keys still send prompts and code to Anthropic/OpenAI/Google. The page's own allow-list shows `api.anthropic.com` as an allowed egress. "Nowhere it wasn't already" is doing careful work in that sentence.

## Images / diagrams

No images. `metadata.yaml` lists no assets; the page's visuals are HTML/CSS mock-ups, re-tabulated under Evidence above. The companion folder `paperclip-security.web/images/` exists and is empty, which is a valid state.

## Raw / preserved excerpts

> # Autonomy with a blast radius you set
>
> Agents move fast; the damage they can do stays bounded. Runs can execute in isolated sandbox providers you configure, secret references resolve at runtime for the run that needs them, and the control plane self-hosts on infrastructure you control.

> ## Runs you can lock down
>
> Agents don't have to run loose on your box. Paperclip supports isolated execution workspaces, and projects can choose new, reused, or default workspace behavior. When you run through a sandbox provider that supports network policy, you restrict egress to the destinations a run actually needs. Sandbox isolation and privilege boundaries depend on the provider and image you configure, and providers track leases so environments get torn down and cleaned up when a run releases them.
>
> - Isolated execution workspaces, with new, reused, or default behavior per project
> - Restrict egress to the destinations a run needs, on providers that support network policy
> - Sandbox isolation and privilege boundaries set by the provider and image you configure

> ## Credentials scoped, permissions explicit
>
> Secret references can be bound to agent, project, routine, and environment config; the server resolves them at runtime for the run being dispatched. User-scoped values stay private to their owner — never shown back to anyone, including admins. On the human side, company roles plus explicit permission grants decide who can assign work, manage members, or just watch.
>
> - Secret refs bound to agent, project, routine, or environment — resolved at runtime for the dispatched run
> - User-scoped values stay private to their owner and are never shown back, even to admins
> - Company roles plus explicit grants gate who can act; owner and admin get broad access, viewer none, and assignment can be delegated

> ## It runs on your servers, not ours
>
> Paperclip is self-hosted software: you run the instance, on your own machines or cloud, with your own model-provider keys. Pick a deployment mode to match your exposure — localhost-only for a personal install, private over Tailscale or a VPN for a team, or an authenticated public service. Because you host it, the data path is yours to govern.
>
> - Self-host from the repo — localhost, private-network, or authenticated public modes
> - Bring your own model-provider keys; rotate them on your own schedule
> - Your tasks and threads live in your deployment; secrets stay in your configured host or secret provider

> "The point of self-hosting is that the honest answer to 'where does our data go' is: nowhere it wasn't already. You run it on your infrastructure, with the sandbox providers you choose and the permissions you grant — nothing more."

> ## Security you can read the source of
>
> Self-host it, sandbox it, and grant each agent only what it needs.
