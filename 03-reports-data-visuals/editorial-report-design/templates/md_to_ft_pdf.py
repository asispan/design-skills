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
import html, json, pathlib, re, subprocess, sys
from html.parser import HTMLParser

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
    # python-markdown needs 4-space indents for nested lists; 2-space sub-bullets flatten
    t = re.sub(r"(?m)^  (- |\d+\. )", r"    \1", t)
    t = re.sub(r"(?m)^---\s*$", "", t)
    h = sanitize_html(markdown.markdown(t, extensions=["tables", "sane_lists"]))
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
        body += f'<section class="{cls}"><h2>{sanitize_html(t)}</h2>{md2html(r)}</section>\n'
    html = (f'<!doctype html><html><head><meta charset="utf-8">'
            f'<meta http-equiv="Content-Security-Policy" content="{CSP}"><title>{spec["title"]}</title>'
            f'<style>{css(spec.get("footer", ""))}{EXTRA}</style></head><body>{cover}{body}</body></html>')
    out_html = pathlib.Path(pdf_path).with_suffix(".html")
    out_html.write_text(html)
    subprocess.run([CHROME, "--headless", "--disable-gpu", "--no-pdf-header-footer",
                    f"--print-to-pdf={pathlib.Path(pdf_path).resolve()}", f"file://{out_html.resolve()}"],
                   check=True, capture_output=True)
    print(pdf_path)


if __name__ == "__main__":
    main(*sys.argv[1:4])
