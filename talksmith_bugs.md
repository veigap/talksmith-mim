# Talksmith bugs

> Inconsistencies and malfunctions **Talksmith itself** hit while running this working
> directory's workflow — not feedback about the talk. Written by Talksmith, append-only;
> safe to edit or prune by hand. Every entry carries context, a repro (or an explicit
> "unknown"), and — where offered — a **suggested** fix: a hypothesis from the session,
> never a verified diagnosis. Format: [`${CLAUDE_PLUGIN_ROOT}/schemas/talksmith-bugs.md`](${CLAUDE_PLUGIN_ROOT}/schemas/talksmith-bugs.md).
> Worth reporting upstream: https://github.com/veigap/talksmith/issues

## Entries

<!-- Talksmith appends entries below this line, newest at the bottom. -->

- id: BUG-20260826-01
  date: 2026-08-26
  talk: orquestacion-de-agentes
  step: 5.5 (Live HTML view)
  where: skills/md-to-deck/build_html.py — the `python3 ... build_html.py --talk <t> --draft`
    invocation printed verbatim in orchestrator.md § Step 5.5 and in md-to-deck SKILL.md
  what: the documented command fails on this machine because the `python3` on PATH is not
    the interpreter that has `jinja2`
  context: refreshing the live view after Review round 8 on talks/orquestacion-de-agentes.
    `python3` resolves to Homebrew 3.14.7 (/opt/homebrew), which has no jinja2;
    /usr/bin/python3 (3.9, system) has jinja2 3.1.6. Every other Talksmith helper used this
    session (feedback_cycle.py, find_open_notes.py, polish_ascii.py) is stdlib-only and runs
    fine under either, so this is the first command where the interpreter choice matters.
  expected: html-strict is documented as "Cowork-independent — needs only Python + jinja2"
    (md-to-deck SKILL.md line 11) and the spec prints `python3 ...` as the command to run
    (orchestrator.md § Step 5.5 — Dispatch)
  actual: |
    Traceback (most recent call last):
      File ".../skills/md-to-deck/html_style.py", line 429, in <module>
        from jinja2 import Environment, FileSystemLoader, select_autoescape
    ModuleNotFoundError: No module named 'jinja2'
  repro: on a mac with both Homebrew python and system python, where only one has jinja2, run
    `python3 ${CLAUDE_PLUGIN_ROOT}/skills/md-to-deck/build_html.py --talk talks/<Talk> --draft`
  impact: degraded
  workaround: re-ran the same command under /usr/bin/python3, which got past the import.
    (It then stopped for a separate, expected reason — no slide-model.draft.json — see
    BUG-20260826-02.)
  suggested_fix: SUGGESTION, unverified — worth checking whether build_html.py could fail
    with a readable message naming the missing dependency and the install command instead of
    a raw traceback from a transitive import, and whether SKILL.md's *Prerequisites* could
    say how to verify the right interpreter (e.g. `python3 -c "import jinja2"`) since the
    scripts are invoked as `python3` and not through a pinned venv.
  seen: 1
  status: open
  plugin_version: 0.89.2

- id: BUG-20260826-02
  date: 2026-08-26
  talk: orquestacion-de-agentes
  step: 5.5 (Live HTML view)
  where: orchestrator.md § Step 5.5 — "Refresh on change" vs. the FILL/RENDER split in
    md-to-deck SKILL.md (Path B)
  what: the spec asks for a silent background refresh of the live view after every Review
    round that materially changes draft.md, but a refresh cannot be silent — RENDER refuses
    to run without a FILL pass, and FILL is LLM work (classify every slide against the
    template catalog, one classifier-critic per slide), not a script
  context: after Review round 8 the deck went from 46 to 39 slides. The live view on disk
    (talks/orquestacion-de-agentes/output/html/index.html, written 2026-08-25 14:18) carries
    53 slides, so it was already two rounds stale before this round touched anything — the
    "refresh on change" step appears not to have run in rounds 6 or 7 either.
  expected: "Re-fire silently after each Step-5 round that materially changes `draft.md`
    (superseding any in-flight render)" (orchestrator.md § Step 5.5)
  actual: |
    failed: talks/orquestacion-de-agentes/output/slide-model.draft.json not found
    — run the md-to-deck fill step first
  repro: change draft.md in a Talk whose output/ has no slide-model.draft.json, then run
    `build_html.py --talk talks/<Talk> --draft`
  impact: degraded
  workaround: none applied — left the stale view in place and told the presenter it is stale
    rather than spending a full 39-slide FILL pass they had not asked for. Step 5.5 declares
    a missing or failed live view non-fatal.
  suggested_fix: SUGGESTION, unverified — two things worth checking. (a) Whether the
    per-round refresh should be scoped to a re-FILL of only the slides whose source changed,
    reusing the prior slide-model for the rest, so "silent" is achievable. (b) Whether the
    orchestrator should track live-view staleness (slide count / draft hash at last render)
    so it can say the view is out of date instead of the presenter finding out by reading an
    old deck — which is what happened here, since the file was open in their editor.
  seen: 1
  status: open
  plugin_version: 0.89.2
