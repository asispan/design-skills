"""Markdown report -> house-styled A4 PDF (cover + sections) via headless Chrome.

Copy beside the .md, edit the CONFIG block, run with the Hermes venv python
(~/.hermes/hermes-agent/venv/bin/python3 has `markdown`). Then run the skill's
verify loop (pdfinfo, pdftotext per-page heads, pdftoppm + vision_analyze).

Assumes the deep-research report skeleton: '# Title', meta lines, then
'## Executive summary' followed by '## N. Section' headings.
"""
import re, sys, subprocess, pathlib, markdown
sys.path.insert(0, str(pathlib.Path.home() / ".hermes/skills/creative/editorial-report-design/templates"))
from theme_ft import CSS  # swap for another house style from editorial-report-design

# ---- CONFIG -------------------------------------------------------------
D = pathlib.Path(__file__).parent
MD = D / "report.md"
HTML = D / "report.html"                # keep beside the PDF for one-line re-edits
PDF = D / "Report.pdf"
KICKER_L, KICKER_R = "Brief · Subject", "1 January 2026"
TITLE = "Headline title"
STANDFIRST = "One-sentence deck describing what the reader gets."
FIGURES = [("$19", "label"), ("95%", "label")]   # 3-4 cover KPIs
FOOTER = "Subject · brief"
METHOD = "Method note."
# Sections starting a new page; others flow on (avoids half-empty pages).
PAGE_BREAK_PREFIXES = ("1.", "References")
# -------------------------------------------------------------------------

src = MD.read_text()
body_md = src[src.index("## Executive summary"):]
# python-markdown needs 4-space indents for nested lists; 2-space flattens them
body_md = re.sub(r"(?m)^  (- )", r"    \1", body_md)
# emoji render as colour bitmaps / inconsistent glyphs in print -> styled marks
body_md = body_md.replace("✅", "✓").replace("⚠", "†")

def md2html(t):
    return markdown.markdown(t, extensions=["tables", "sane_lists"])

def mark(h):
    h = h.replace("✓", '<span class="ok">✓</span>').replace("†", '<span class="uv">†</span>')
    return h.replace('<a href=', '<a class="lk" href=')

sections = []
for p in re.split(r"(?m)^## ", body_md):
    if p.strip():
        title, _, rest = p.partition("\n")
        sections.append((title.strip(), md2html(re.sub(r"(?m)^---\s*$", "", rest))))

exec_html = sections[0][1]
figs = "".join(f'<div><div class="n">{n}</div><div class="l">{l}</div></div>' for n, l in FIGURES)
contents = " · ".join(f"<span>{t}</span>" for t, _ in sections[1:])
cover = f"""<div class="kicker"><span>{KICKER_L}</span><span>{KICKER_R}</span></div>
<h1>{TITLE}</h1><p class="standfirst">{STANDFIRST}</p><div class="figures">{figs}</div>
<div class="finding">{mark(exec_html)}</div>
<p class="byline">{METHOD} <span class="ok">✓</span> verified against a primary source ·
<span class="uv">†</span> secondary or aggregator source, unverified.</p>
<p class="contents">Contents: {contents}</p>"""

secs = "".join(
    f'<section class="{"page" if t.startswith(PAGE_BREAK_PREFIXES) else "flow"}"><h2>{t}</h2>{mark(h)}</section>\n'
    for t, h in sections[1:])

extra = f"""
@page {{ @bottom-left {{ content: "{FOOTER}"; font-family: "IBM Plex Sans"; font-size: 7.5pt; color: #8C8279; }} }}
@page :first {{ @bottom-left {{ content: none; }} }}
h3 {{ margin-top: 14px; break-after: avoid; }}
ul, ol {{ margin: 0 0 0.85em; padding-left: 1.2em; }} li {{ margin-bottom: 3px; }}
.finding p {{ font-size: 10pt; }}
.ok {{ color: #0D7680; font-family: var(--sans); font-weight: 600; }}
.uv {{ color: #A6190D; font-family: var(--sans); font-weight: 600; }}
a.lk {{ color: var(--teal); text-decoration: none; word-break: break-all; }}
section.flow {{ margin-top: 20px; }}
table {{ break-inside: avoid; }}  /* short tables: never strand one row on the next page */
"""
HTML.write_text(f'<!doctype html><html><head><meta charset="utf-8"><title>{TITLE}</title>'
                f'<style>{CSS}{extra}</style></head><body><div class="paper"></div>{cover}{secs}</body></html>')
chrome = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
r = subprocess.run([chrome, "--headless", "--disable-gpu", "--no-pdf-header-footer",
                    f"--print-to-pdf={PDF}", f"file://{HTML}"], capture_output=True, text=True)
print("ok" if "bytes written" in r.stdout + r.stderr else "FAILED", PDF)
