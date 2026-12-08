#!/usr/bin/env python3
"""Render a mission's Markdown to an institutional PDF (Universidad Austral).

Usage:
    /usr/bin/python3 missions/build_mission_pdf.py missions/Paperclip/mission.md --program DIAA [-o out.pdf]

The Markdown is the source of truth and is never modified: this script only changes the look.
It converts the subset of Markdown the missions use (headings, paragraphs, lists, tables,
blockquotes, images, inline bold/italic/code/links), wraps it in the institutional template and
prints it with headless Chrome. Decorative emoji are dropped from headings and callouts; the
callout's colour carries its kind instead.
"""
from __future__ import annotations

import argparse
import base64
import html
import mimetypes
import re
import subprocess
import sys
import tempfile
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
LOGO = REPO / "config" / "logo-universidad-austral.png"  # official, from austral.edu.ar
DEFAULT_PROGRAM = "Master in Management (MiM)"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

EMOJI_RE = re.compile(
    "[\U0001F000-\U0001FAFF☀-➿⬀-⯿⌀-⏿️‍]+\\s*"
)

# Callout kind by the emoji that opens it (the emoji itself is not printed).
CALLOUT_KIND = {
    "🔑": "key", "⚠": "warn", "⏱": "note", "🌐": "info", "🏁": "success",
}


def data_uri(path: Path) -> str:
    mime = mimetypes.guess_type(path.name)[0] or "application/octet-stream"
    return f"data:{mime};base64,{base64.b64encode(path.read_bytes()).decode()}"


def strip_emoji(text: str) -> str:
    return EMOJI_RE.sub("", text).strip()


def inline(text: str) -> str:
    """Inline Markdown → HTML. Code spans are protected first."""
    codes: list[str] = []

    def keep_code(m: re.Match) -> str:
        codes.append(f"<code>{html.escape(m.group(1))}</code>")
        return f"\x00{len(codes) - 1}\x00"

    text = re.sub(r"`([^`]+)`", keep_code, text)
    text = html.escape(text, quote=False)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", text)
    text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', text)
    text = re.sub(r"\x00(\d+)\x00", lambda m: codes[int(m.group(1))], text)
    return text


def render_blocks(lines: list[str], base: Path) -> str:
    out: list[str] = []
    i = 0
    n = len(lines)

    def is_list_item(s: str) -> re.Match | None:
        return re.match(r"^(\s*)([-*]|\d+\.)\s+(.*)$", s)

    while i < n:
        line = lines[i]
        s = line.strip()
        if not s:
            i += 1
            continue
        # horizontal rule
        if re.fullmatch(r"-{3,}|\*{3,}", s):
            out.append('<hr>')
            i += 1
            continue
        # heading
        m = re.match(r"^(#{1,6})\s+(.*)$", s)
        if m:
            level = len(m.group(1))
            out.append(f"<h{level}>{inline(strip_emoji(m.group(2)))}</h{level}>")
            i += 1
            continue
        # image on its own line
        m = re.fullmatch(r"!\[([^\]]*)\]\(([^)]+)\)", s)
        if m:
            alt, src = m.group(1), m.group(2)
            p = (base / src)
            svg = p.with_suffix(".svg")
            if svg.exists():
                p = svg  # vector twin of the same diagram prints sharper
            uri = data_uri(p) if p.exists() else src
            out.append(
                f'<figure><img src="{uri}" alt="{html.escape(alt)}"></figure>'
            )
            i += 1
            continue
        # blockquote / callout
        if s.startswith(">"):
            buf = []
            while i < n and lines[i].strip().startswith(">"):
                buf.append(re.sub(r"^\s*>\s?", "", lines[i]))
                i += 1
            first = buf[0].lstrip()
            kind = "quote"
            for emo, k in CALLOUT_KIND.items():
                if first.startswith(emo):
                    kind = k
                    break
            if kind != "quote":
                buf[0] = strip_emoji(first)
            out.append(f'<div class="callout {kind}">{render_blocks(buf, base)}</div>')
            continue
        # table
        if s.startswith("|") and i + 1 < n and re.match(r"^\s*\|[\s:|-]+\|\s*$", lines[i + 1]):
            def cells(row: str) -> list[str]:
                row = row.strip().strip("|")
                return [c.strip() for c in re.split(r"(?<!\\)\|", row)]
            head = cells(lines[i])
            i += 2
            rows = []
            while i < n and lines[i].strip().startswith("|"):
                rows.append(cells(lines[i]))
                i += 1
            t = ["<table><thead><tr>"]
            t += [f"<th>{inline(h)}</th>" for h in head]
            t.append("</tr></thead><tbody>")
            for r in rows:
                t.append("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>")
            t.append("</tbody></table>")
            out.append("".join(t))
            continue
        # list
        if is_list_item(line):
            out.append(render_list(lines, i, base))
            # advance past the list
            while i < n and (is_list_item(lines[i]) or (lines[i].startswith("  ") and lines[i].strip())):
                i += 1
            continue
        # paragraph
        buf = []
        while i < n:
            t = lines[i]
            ts = t.strip()
            if (not ts or ts.startswith(("#", ">", "|")) or re.fullmatch(r"-{3,}", ts)
                    or is_list_item(t) or re.fullmatch(r"!\[[^\]]*\]\([^)]+\)", ts)):
                break
            buf.append(ts)
            i += 1
        out.append(f"<p>{inline(' '.join(buf))}</p>")
    return "\n".join(out)


def render_list(lines: list[str], start: int, base: Path) -> str:
    """Render a (possibly nested) list starting at `start`."""
    items: list[tuple[int, bool, str]] = []
    i = start
    while i < len(lines):
        m = re.match(r"^(\s*)([-*]|\d+\.)\s+(.*)$", lines[i])
        if m:
            items.append((len(m.group(1)), m.group(2)[0].isdigit(), m.group(3)))
        elif lines[i].startswith("  ") and lines[i].strip() and items:
            ind, ordered, txt = items[-1]
            items[-1] = (ind, ordered, txt + " " + lines[i].strip())
        else:
            break
        i += 1

    html_out: list[str] = []
    stack: list[tuple[int, str]] = []
    for ind, ordered, txt in items:
        tag = "ol" if ordered else "ul"
        if not stack or ind > stack[-1][0]:
            if ordered and not stack:
                first_num = re.match(r"^\s*(\d+)\.", lines[start])
                st = f' start="{first_num.group(1)}"' if first_num and first_num.group(1) != "1" else ""
            else:
                st = ""
            html_out.append(f"<{tag}{st}>")
            stack.append((ind, tag))
        else:
            while stack and ind < stack[-1][0]:
                html_out.append(f"</li></{stack.pop()[1]}>")
            html_out.append("</li>")
        html_out.append(f"<li>{inline(txt)}")
    while stack:
        html_out.append(f"</li></{stack.pop()[1]}>")
    return "".join(html_out)


CSS = """
@page {
  size: A4;
  margin: 24mm 20mm 20mm 20mm;
  @top-left { content: "Universidad Austral"; font: 600 7.5pt 'Helvetica Neue', Arial, sans-serif; color: #1D24AB; letter-spacing: .08em; text-transform: uppercase; vertical-align: bottom; padding-bottom: 4mm; }
  @top-right { content: "__DOCTITLE__"; font: 7.5pt 'Helvetica Neue', Arial, sans-serif; color: #6b7280; vertical-align: bottom; padding-bottom: 4mm; }
  @bottom-left { content: "__PROGRAM__ · Agentes Inteligentes"; font: 7.5pt 'Helvetica Neue', Arial, sans-serif; color: #6b7280; vertical-align: top; padding-top: 4mm; }
  @bottom-right { content: counter(page) " / " counter(pages); font: 600 7.5pt 'Helvetica Neue', Arial, sans-serif; color: #1D24AB; vertical-align: top; padding-top: 4mm; }
}
@page :first {
  margin-top: 16mm;
  @top-left { content: none; }
  @top-right { content: none; }
}
:root { --blue: #1D24AB; --navy: #141A78; --tint: #EEEFFA; --ink: #23262f; --muted: #6b7280; --line: #d7dae6; }
* { box-sizing: border-box; }
html { -webkit-print-color-adjust: exact; print-color-adjust: exact; }
body { margin: 0; color: var(--ink); font: 9.6pt/1.5 'Helvetica Neue', Helvetica, Arial, sans-serif; }

.masthead { display: flex; align-items: center; gap: 6mm; padding-bottom: 5mm; border-bottom: 2.2pt solid var(--blue); margin-bottom: 8mm; }
.masthead img { height: 16mm; }
.masthead .inst { line-height: 1.45; border-left: .8pt solid var(--line); padding-left: 6mm; }
.masthead .inst .school { font-weight: 700; color: var(--blue); font-size: 10.5pt; letter-spacing: .04em; text-transform: uppercase; }
.masthead .inst .program { color: var(--muted); font-size: 9pt; }
.masthead .kind { margin-left: auto; text-align: right; font-size: 8pt; color: var(--muted); text-transform: uppercase; letter-spacing: .12em; }
.masthead .kind b { display: block; color: var(--blue); font-size: 11pt; letter-spacing: .06em; }

h1, h2, h3, h4 { font-family: Georgia, 'Times New Roman', serif; color: var(--navy); font-weight: 700; break-after: avoid; }
h1 { font-size: 23pt; line-height: 1.15; margin: 0 0 6mm; color: var(--blue); }
h2 { font-size: 14.5pt; margin: 9mm 0 3mm; padding-bottom: 1.6mm; border-bottom: .8pt solid var(--line); }
h3 { font-size: 11.8pt; margin: 6mm 0 2mm; color: var(--blue); }
h4 { font-size: 10.4pt; margin: 4.5mm 0 1.5mm; font-family: 'Helvetica Neue', Arial, sans-serif; color: var(--navy); }
p { margin: 0 0 2.6mm; orphans: 3; widows: 3; }
strong { color: #111; }
a { color: var(--blue); text-decoration: none; }
code { font: 8.4pt 'SF Mono', Menlo, Consolas, monospace; background: var(--tint); color: var(--navy); padding: .2mm 1.2mm; border-radius: 1mm; }
hr { border: 0; height: 0; margin: 4mm 0; }

ul, ol { margin: 0 0 3mm; padding-left: 6mm; }
li { margin: 0 0 1.4mm; }
ol > li::marker { color: var(--blue); font-weight: 700; }
ul > li::marker { color: var(--blue); }

table { width: 100%; border-collapse: collapse; margin: 2mm 0 5mm; font-size: 8.6pt; break-inside: auto; }
thead { display: table-header-group; }
th { background: var(--blue); color: #fff; text-align: left; font-weight: 600; padding: 2mm 2.6mm; }
td { padding: 1.8mm 2.6mm; border-bottom: .6pt solid var(--line); vertical-align: top; }
tbody tr:nth-child(even) td { background: #f6f7fb; }
tr { break-inside: avoid; }

figure { margin: 4mm 0 5mm; text-align: center; break-inside: avoid; }
figure img { max-width: 100%; max-height: 120mm; }
figcaption { font-size: 8pt; color: var(--muted); font-style: italic; margin-top: 2mm; }

.callout { margin: 3.5mm 0 4.5mm; padding: 3.2mm 4.5mm; border-left: 3pt solid var(--blue); background: var(--tint); break-inside: avoid; border-radius: 0 1.5mm 1.5mm 0; }
.callout > :last-child, .callout > :last-child > :last-child { margin-bottom: 0; }
.callout.lead { background: var(--blue); color: #fff; border-left: 0; border-radius: 1.5mm; padding: 5mm 6mm; font-size: 10.4pt; line-height: 1.55; }
.callout.lead strong { color: #fff; }
.callout.lead code { background: rgba(255,255,255,.15); color: #fff; }
.callout.warn { border-left-color: #B7791F; background: #FBF4E6; }
.callout.success { border-left-color: #2F7D5B; background: #EDF6F1; }
.callout.note { border-left-color: var(--muted); background: #F3F4F6; }
.callout.quote { border-left-color: var(--navy); background: #fff; border: .8pt solid var(--line); border-left: 3pt solid var(--navy); }
"""


def build(md_path: Path, program: str = DEFAULT_PROGRAM) -> str:
    text = md_path.read_text(encoding="utf-8")
    lines = text.splitlines()
    body = render_blocks(lines, md_path.parent)
    # the first callout right after the title is the mission's challenge — set it as the lead
    body = body.replace('<div class="callout quote">', '<div class="callout lead">', 1) \
        if re.search(r"</h1>\s*<div class=\"callout quote\">", body) else body
    title_m = re.search(r"<h1>(.*?)</h1>", body)
    title = re.sub(r"<[^>]+>", "", title_m.group(1)) if title_m else md_path.stem
    plain_title = html.unescape(title)
    css = CSS.replace("__DOCTITLE__", plain_title.replace('"', "").replace("\\", "")).replace("__PROGRAM__", program.replace('"', ""))
    masthead = (
        '<header class="masthead">'
        f'<img src="{data_uri(LOGO)}" alt="Universidad Austral">'
        f'<div class="inst"><div class="program">{html.escape(program)}</div>'
        '<div class="program">Agentes Inteligentes</div></div>'
        '<div class="kind">Consigna<b>Misión</b></div>'
        "</header>"
    )
    return (
        "<!DOCTYPE html><html lang=\"es\"><head><meta charset=\"utf-8\">"
        f"<title>{html.escape(plain_title)}</title><style>{css}</style></head>"
        f"<body>{masthead}{body}</body></html>"
    )


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("md", type=Path)
    ap.add_argument("-o", "--out", type=Path)
    ap.add_argument("--html", type=Path, help="also keep the intermediate HTML here")
    ap.add_argument("--program", default=DEFAULT_PROGRAM, help='course shown on the page, e.g. "DIAA"')
    a = ap.parse_args()
    md = a.md.resolve()
    out = (a.out or md.with_suffix(".pdf")).resolve()
    doc = build(md, a.program)
    with tempfile.TemporaryDirectory() as td:
        h = Path(a.html).resolve() if a.html else Path(td) / "mission.html"
        h.write_text(doc, encoding="utf-8")
        r = subprocess.run(
            [CHROME, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
             f"--print-to-pdf={out}", h.as_uri()],
            capture_output=True, text=True, timeout=120,
        )
        if r.returncode != 0 or not out.exists():
            sys.stderr.write(r.stderr[-2000:])
            return 1
    print(out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
