"""Markdown report -> FT-style A4 PDF (cover + sections), via headless Chrome.

Usage:
  python3 md_to_ft_pdf.py report.md out.pdf spec.json

spec.json keys:
  kicker_left, kicker_right, title, standfirst, footer, byline (HTML allowed)
  figures: [["$388M", "FY2025 revenue"], ...]   (3-4 cover KPIs)
  summary_heading: "Executive summary"            (## section rendered inside the cover .finding box)
  page_breaks: ["1.", "5.", "References"]        (## titles starting with these begin a new page;
                                                 all others flow — avoids near-empty pages)
Marks: ✅ -> teal ✓ (verified), ⚠ -> red † (unverified). State the legend in byline.
Verify after: pdfinfo pages; pdftotext per-page line counts (page 2 with <5 lines = cover
overflow); corner pixels of every page == paper colour.
"""
import json, pathlib, re, subprocess, sys

import markdown

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from theme_ft import css

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
EXTRA = """
h3 { margin-top: 14px; break-after: avoid; page-break-after: avoid; }
ul, ol { margin: 0 0 0.85em; padding-left: 1.2em; } li { margin-bottom: 3px; }
.finding p, .finding li { font-size: 9.5pt; line-height: 1.45; }
.ok { color: #0D7680; font-family: var(--sans); font-weight: 600; }
.uv { color: #A6190D; font-family: var(--sans); font-weight: 600; }
a { color: var(--teal); text-decoration: none; word-break: break-all; }
section.flow { margin-top: 20px; }
table { break-inside: avoid; page-break-inside: avoid; }
blockquote { margin: 8px 0 12px; padding-left: 10px; border-left: 2px solid var(--rule); color: var(--sub); }
"""


def md2html(t):
    # python-markdown needs 4-space indents for nested lists; 2-space sub-bullets flatten
    t = re.sub(r"(?m)^  (- |\d+\. )", r"    \1", t)
    t = re.sub(r"(?m)^---\s*$", "", t)
    h = markdown.markdown(t, extensions=["tables", "sane_lists"])
    return (h.replace("✅", '<span class="ok">✓</span>')
             .replace("⚠", '<span class="uv">†</span>'))


def main(md_path, pdf_path, spec_path):
    md = pathlib.Path(md_path).read_text()
    spec = json.loads(pathlib.Path(spec_path).read_text())
    first = md.find("\n## ")
    sections = []
    for part in re.split(r"(?m)^## ", md[first + 1:]):
        if part.strip():
            title, _, rest = part.partition("\n")
            sections.append((title.strip(), rest))
    summ = spec.get("summary_heading", "Executive summary")
    summary = next((r for t, r in sections if t.startswith(summ)), "")
    figs = "".join(f'<div><div class="n">{n}</div><div class="l">{l}</div></div>'
                   for n, l in spec.get("figures", []))
    cover = f"""<div class="kicker"><span>{spec.get('kicker_left','')}</span><span>{spec.get('kicker_right','')}</span></div>
<h1>{spec['title']}</h1><p class="standfirst">{spec.get('standfirst','')}</p>
<div class="figures">{figs}</div><div class="finding">{md2html(summary)}</div>
<p class="byline">{spec.get('byline','')}</p>"""
    breaks = tuple(spec.get("page_breaks", []))
    body = ""
    for t, r in sections:
        if t.startswith(summ):
            continue
        cls = "page" if breaks and t.startswith(breaks) else "flow"
        body += f'<section class="{cls}"><h2>{t}</h2>{md2html(r)}</section>\n'
    html = (f'<!doctype html><html><head><meta charset="utf-8"><title>{spec["title"]}</title>'
            f'<style>{css(spec.get("footer", ""))}{EXTRA}</style></head><body>{cover}{body}</body></html>')
    out_html = pathlib.Path(pdf_path).with_suffix(".html")
    out_html.write_text(html)
    subprocess.run([CHROME, "--headless", "--disable-gpu", "--no-pdf-header-footer",
                    f"--print-to-pdf={pathlib.Path(pdf_path).resolve()}", f"file://{out_html.resolve()}"],
                   check=True, capture_output=True)
    print(pdf_path)


if __name__ == "__main__":
    main(*sys.argv[1:4])
