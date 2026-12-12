"""Markdown report -> house-styled A4 PDF (cover + sections) via headless Chrome.

Copy beside the .md, edit the CONFIG block, run with the Hermes venv python
(~/.hermes/hermes-agent/venv/bin/python3 has `markdown`). Then run the skill's
verify loop (pdfinfo, pdftotext per-page heads, pdftoppm + vision_analyze).

Assumes the deep-research report skeleton: '# Title', meta lines, then
'## Executive summary' followed by '## N. Section' headings.
"""
import html, re, sys, subprocess, pathlib, markdown
from html.parser import HTMLParser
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

# ---- HTML sanitising -----------------------------------------------------
# python-markdown passes raw HTML straight through, and reports often quote
# untrusted web text. Keep only an allowlist of formatting tags/attributes so
# <script>, on* handlers, javascript: URLs, iframes etc. never reach Chrome.
# Stdlib-only on purpose (bleach is not in the Hermes venv). A restrictive CSP
# meta tag in the generated <head> is the second line of defence.
CSP = ("default-src 'none'; style-src 'unsafe-inline'; img-src data: file:; "
       "font-src data: file:; base-uri 'none'; form-action 'none'")
_TAGS = {
    "p", "br", "hr", "h1", "h2", "h3", "h4", "h5", "h6", "a", "strong", "b", "em", "i", "u",
    "s", "del", "ins", "mark", "small", "sub", "sup", "abbr", "code", "pre", "kbd", "blockquote",
    "ul", "ol", "li", "dl", "dt", "dd", "table", "thead", "tbody", "tfoot", "tr", "th", "td",
    "caption", "colgroup", "col", "img", "figure", "figcaption", "span", "div", "section",
    # inline-SVG charts (charts.py output)
    "svg", "g", "rect", "line", "polyline", "polygon", "path", "circle", "ellipse", "text",
    "tspan", "title", "desc", "defs", "lineargradient", "stop",
}
_DROP_WITH_CONTENT = {"script", "style", "iframe", "object", "embed", "template", "noscript",
                      "textarea", "select", "frame", "frameset", "applet", "math", "xmp",
                      "noembed", "noframes", "plaintext", "head", "meta", "link", "base"}
_VOID = {"br", "hr", "img", "col"}
_ATTRS = {"class", "id", "title", "style", "align", "colspan", "rowspan", "lang", "dir",
          "role", "aria-label", "aria-hidden", "href", "src", "alt", "width", "height",
          # SVG presentation attributes
          "viewbox", "xmlns", "preserveaspectratio", "x", "y", "x1", "y1", "x2", "y2", "cx",
          "cy", "r", "rx", "ry", "dx", "dy", "d", "points", "transform", "fill", "fill-opacity",
          "stroke", "stroke-width", "stroke-dasharray", "stroke-linecap", "stroke-linejoin",
          "stroke-opacity", "opacity", "font-size", "font-family", "font-weight", "font-style",
          "text-anchor", "dominant-baseline", "letter-spacing", "offset", "stop-color",
          "stop-opacity", "gradientunits"}
_SAFE_HREF = re.compile(r"^(https?:|mailto:|#|[^:/?#]*(?:[/?#]|$))", re.I)
_SAFE_SRC = re.compile(r"^(data:image/(png|jpe?g|gif|webp);|file:|[^:/?#]*(?:[/?#]|$))", re.I)
_BAD_CSS = re.compile(r"url\s*\(|expression|@import|javascript:|behavior|\\", re.I)


class _Sanitizer(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out, self.skip = [], []

    def _attrs(self, tag, attrs):
        keep = []
        for k, v in attrs:
            v = "" if v is None else v
            clean = re.sub(r"[\x00-\x20\x7f]+", "", v)
            if k.startswith("on") or k not in _ATTRS:
                continue
            if k == "href" and not _SAFE_HREF.match(clean):
                continue
            if k == "src" and (tag != "img" or not _SAFE_SRC.match(clean)):
                continue
            if k == "style" and _BAD_CSS.search(v):
                continue
            if re.search(r"javascript:|vbscript:", clean, re.I):
                continue
            keep.append(f' {k}="{html.escape(v, quote=True)}"')
        return "".join(keep)

    def handle_starttag(self, tag, attrs):
        if self.skip or tag in _DROP_WITH_CONTENT:
            if tag in _DROP_WITH_CONTENT and tag not in _VOID and tag not in ("meta", "link", "base"):
                self.skip.append(tag)
            return
        if tag in _TAGS:
            self.out.append(f"<{tag}{self._attrs(tag, attrs)}>")

    def handle_startendtag(self, tag, attrs):
        if not self.skip and tag in _TAGS:
            self.out.append(f"<{tag}{self._attrs(tag, attrs)}/>" if tag not in _VOID
                            else f"<{tag}{self._attrs(tag, attrs)}>")

    def handle_endtag(self, tag):
        if self.skip:
            if tag == self.skip[-1]:
                self.skip.pop()
            return
        if tag in _TAGS and tag not in _VOID:
            self.out.append(f"</{tag}>")

    def handle_data(self, data):
        if not self.skip:
            self.out.append(html.escape(data, quote=False))


def sanitize_html(h):
    s = _Sanitizer()
    s.feed(h)
    s.close()
    return "".join(s.out)
# -------------------------------------------------------------------------

def md2html(t):
    return sanitize_html(markdown.markdown(t, extensions=["tables", "sane_lists"]))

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
contents = " · ".join(f"<span>{sanitize_html(t)}</span>" for t, _ in sections[1:])
cover = f"""<div class="kicker"><span>{KICKER_L}</span><span>{KICKER_R}</span></div>
<h1>{TITLE}</h1><p class="standfirst">{STANDFIRST}</p><div class="figures">{figs}</div>
<div class="finding">{mark(exec_html)}</div>
<p class="byline">{METHOD} <span class="ok">✓</span> verified against a primary source ·
<span class="uv">†</span> secondary or aggregator source, unverified.</p>
<p class="contents">Contents: {contents}</p>"""

secs = "".join(
    f'<section class="{"page" if t.startswith(PAGE_BREAK_PREFIXES) else "flow"}"><h2>{sanitize_html(t)}</h2>{mark(h)}</section>\n'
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
HTML.write_text(f'<!doctype html><html><head><meta charset="utf-8">'
                f'<meta http-equiv="Content-Security-Policy" content="{CSP}"><title>{TITLE}</title>'
                f'<style>{CSS}{extra}</style></head><body><div class="paper"></div>{cover}{secs}</body></html>')
chrome = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
r = subprocess.run([chrome, "--headless", "--disable-gpu", "--no-pdf-header-footer",
                    f"--print-to-pdf={PDF}", f"file://{HTML}"], capture_output=True, text=True)
print("ok" if "bytes written" in r.stdout + r.stderr else "FAILED", PDF)
