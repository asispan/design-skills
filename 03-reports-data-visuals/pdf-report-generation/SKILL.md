---
name: pdf-report-generation
description: "Build print-quality PDF reports via HTML + headless Chrome."
version: 1.0.0
license: MIT
platforms: [macos, linux, windows]
metadata:
  hermes:
    tags: [PDF, Reports, Documents, Print, HTML, Deliverables]
    category: productivity
    related_skills: [pdf, claude-design, docx, xlsx, popular-web-designs]
---

# PDF Report Generation

Produce polished, client-ready PDF documents — analyses, statements, briefs, proposals,
one-pagers — by authoring HTML+CSS and rendering with headless Chrome.

## When to Use

Use when the user asks for a **formatted / readable / professional / shareable PDF** of
content you have produced: "build this into a PDF", "make me a report", "something I can
send to my accountant/lawyer/advisor", "I wish to download this".

**Do NOT use** for manipulating *existing* PDFs (merge, split, fill forms, extract text,
encrypt) — that is the `pdf` skill. Do not use for slide decks (`powerpoint`) or when the
user explicitly wants Word/Excel (`docx` / `xlsx`).

## Why HTML + Chrome, not reportlab

Chrome is the default path for anything a human will read and judge:

| | HTML + Chrome | reportlab |
|---|---|---|
| Typography, spacing, layout | Full CSS — grid, flex, web-quality | Manual, coordinate-driven |
| Non-Latin / symbol glyphs (₹, —, ·, ✓) | Renders via system fonts | Built-in fonts lack glyphs → **black boxes** |
| Iteration speed | Edit HTML, re-render, done | Recompute coordinates |
| Install needed | None on macOS/most desktops | `pip install reportlab` |

Reach for reportlab only for programmatic bulk generation (thousands of docs, server-side,
no browser available). For a document a person will look at, use Chrome.

## Workflow

### 1. Write the HTML to a persistent path
Put the source next to the output (e.g. `~/Desktop/report.html`), **not** in `/tmp`. Users
frequently want wording changed afterwards; keeping the source means a one-line patch and
re-render instead of a full rebuild. Tell them where it is.

Start from a theme in `editorial-report-design/templates/` (e.g. `theme_ft.py` exports a
complete A4 `CSS` string: cover, KPI figures, sections, tables, callouts).

**Converting an existing Markdown report** (e.g. a deep-research output): copy
`templates/md_to_pdf.py`, set its CONFIG block (cover title, 3-4 KPI figures, which sections
start a page), run it with the Hermes venv python (has `markdown`). It splits on `## `, builds
the cover from the executive summary, and maps ✅/⚠ confidence marks to styled ✓/† glyphs.
Only force page breaks before major sections — breaking before every `##` left short
sections alone on near-empty pages. Nested bullets need 4-space indents for python-markdown
(the template rewrites 2-space ones); otherwise they silently flatten to top level.
A list directly under a paragraph line (e.g. `**Method and caveats**` then `- item`) also
flattens into one run-on paragraph — insert a blank line before any list that follows a
non-list line: `re.sub(r"(?m)^((?!\s*(?:[-*]|\d+\.)\s)(?!\s*\|)\S.*)\n(\s*(?:- |\d+\. ))", r"\1\n\n\2", md)`.

**Consolidating several .md reports into one PDF:** each file becomes a `Part A/B…` section
(`break-before: page`) with its own `# ` title as h1; build one shared cover with 3 KPI
figures, a 4-5 bullet "read this first" box synthesising across the parts, and a two-column
contents list of every part's `##` headings. Keep `build.py` in a `print/` folder beside the
sources so a source edit is a re-run.

**Chapter-based field guides:** Preserve the supplied topic order, one chapter per item. Default to four pages per case for in-depth guides: history, mechanism, evidence and limits, then a worked example with explicit hypothetical inputs, checked arithmetic and a decision rule. Omit comparison tables and worksheets unless requested. Keep the cover, contents and source notes outside the chapter budget. For fixed-length production and preflight, follow `references/chaptered-print.md`.

**Keep citations useful on paper and screen.** Retain clickable URLs and print the publisher, descriptive title and domain beside the link or in numbered source notes. For chapter-local numbering, identify each source by both chapter and number so repeated `[1]` links cannot resolve to another chapter.

### 2. Render

```bash
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" \
  --headless --disable-gpu --no-pdf-header-footer \
  --print-to-pdf="/abs/path/Output.pdf" \
  "file:///abs/path/report.html"
```

Linux: `google-chrome` / `chromium`. Windows: `chrome.exe`, same flags.

- `--no-pdf-header-footer` removes Chrome's default URL/date chrome. Omit it only if the
  user wants those.
- Chrome prints benign `task_policy_set` errors to stderr on macOS — ignore them. Confirm
  success by grepping for `bytes written`.
- Page numbers: emit them yourself in CSS (`@page { @bottom-center { content: counter(page); } }`)
  rather than relying on Chrome's header/footer, so you control the styling.

### 3. Verify — always, before telling the user it is done

```bash
# page count + per-page first lines (catches bad breaks and pagination drift)
pdftotext -layout Output.pdf - | ...   # split on \f, print head of each page

# rasterise and LOOK at it
pdftoppm -jpeg -r 70 Output.pdf pg
```

Then call `vision_analyze` on the cover and on the densest interior page. Check for tofu
boxes, clipped tables, overflow, broken alignment. A PDF you have not looked at is not
verified.

If poppler is missing: `brew install poppler` (macOS) / `apt install poppler-utils`.
A quick page count without poppler: `strings Output.pdf | grep -c "/Type /Page$"`.

**Count pages with `pdfinfo`, not by splitting `pdftotext` output.** `pdftotext` terminates
the last page with a form feed, so a naive split reports one extra empty page and sends you
chasing a blank page that does not exist. Use `pdftotext` for per-page *content*, `pdfinfo`
for the *count*.

**Audit the rendered text against the source data, not just the layout.** When the document
is generated from a dataset, assert in code that every row's key fields appear in the
`pdftotext` output. This catches a row silently dropped by a loop or a page break, which a
visual pass over a long table will not.

**Delete the rasters when you are done looking.** `pdftoppm` writes `pg-1.jpg`, `pg-2.jpg`
… into the current directory, which is usually `~/Desktop` alongside the deliverable. Left
behind they clutter the user's desktop with junk that looks like part of the output. Use a
distinctive prefix so the cleanup glob cannot match the user's own files, and remove them
in the same call that follows the last `vision_analyze`.

### 4. Deliver
Include `MEDIA:/absolute/path/to/Output.pdf` in the reply so it arrives as a download.
For a print-ready guide, give the verified page count, duplex sheet count and flip edge rather than repeating its contents in chat. Preparing a printable PDF is not a request to send it to a printer.

**Evidence pack (a report plus the documents behind it, for a CA, lawyer or insurer):**
1. Drive everything from one list of `(number, title, source)`. Generate the numbered folders, the
   copied files and the PDF's document index from it, so numbering cannot drift.
2. Cite documents in the text as `[1.02]`. Assert that every cited number exists in the index and
   every indexed file exists on disk.
3. Convert emails to PDF with From, To, Date, Subject and attachment names kept. Extract only the
   relevant page of a long bank statement.
4. Put the report first in the folder, zip it, run `testzip()` and check the file count.
5. Tell the user what was left out, which identity numbers the zip contains, and to share it by
   restricted link. Name any older drafts that must not be sent.

### 5. Physical print (when the user says "print it")
The ask itself is the go-ahead — send it, don't re-confirm.

```bash
lpstat -p -d                                   # printers + system default
lpoptions -p <PRINTER> -l | grep -iE "duplex|PageSize|InputSlot"   # real option names
lp -d <PRINTER> -o media=A4 -o sides=two-sided-long-edge -t "<title>" /abs/Output.pdf
sleep 8; lpstat -o <PRINTER>; lpstat -p <PRINTER>   # confirm job is printing ("Starting page N")
```

- On a **mono laser printer**, design for black ink on
  white — no full-bleed paper colour (FT salmon etc. wastes toner and prints grey), no
  colour-only distinctions; hierarchy from rules, weight and greys.
- Default to duplex long-edge for multi-page docs and report sheet count (pages ÷ 2) plus
  the job id/state from `lpstat`, not just "sent".
- Before printing, kill orphan last pages (< ~10 lines on a page per the `pdftotext`
  line-count check): nudge body size 0.2pt or page margins 1mm and re-render — it saves a
  sheet and is invisible to the reader.

## Print CSS foundations

```css
@page { size: A4; margin: 16mm 14mm 18mm 14mm; }
@page { @bottom-center { content: counter(page); } }

section.page   { page-break-before: always; }   /* new page per section */
.avoid, tr,
.callout       { page-break-inside: avoid; }    /* never split these */
thead          { display: table-header-group; } /* repeat headers on spill */
td.n           { text-align: right; font-variant-numeric: tabular-nums; }
```

`display: table-header-group` is the single highest-value line — without it a table that
spills across pages loses its column headers and becomes unreadable.

Typefaces: use the house style's stack from `editorial-report-design` (system Helvetica is
the biggest "generated" tell). Body 10–10.5pt serif or 9.5pt sans, 1.5 line-height.
Always a deliberate **font pair** — display face + text face, chosen by archetype from
`~/.hermes/skills/creative/claude-design/references/font-pairing.md` (fontpair.co bank;
print favours Contrast-classic, Reverse editorial or Superfamily). Install the pair's TTF/OTF
locally before rendering — Google-Fonts `<link>`s may not have loaded when Chrome prints —
and check `pdffonts Output.pdf` lists both families with `emb yes`.
Full-bleed paper colour needs `@page { background: #hex; }` (literal hex, no `var()`); a
`body{background}` or fixed `inset:-30mm` div stops at the page margin and leaves a white
frame. Check all four corner pixels of every page after render.
Group a table's header row with its rows via one `<tbody>` per group +
`tbody { page-break-inside: avoid }`. For simple single-value bar rows — a KPI breakdown, a handful
of magnitudes with no axis — plain divs with percentage widths are enough, and they render
identically every time. Anything with axes, multiple series, or a scale goes to the Charts
section below.

## Charts

When the report contains **computed** numbers, build the charts from the same data structure
that produced the tables. Do not hand-write SVG coordinates or eyeball bar heights — the
numbers will drift apart from the prose and nobody will notice until the user does.

The recipe that works:

1. Compute every figure in `execute_code` and `json.dump` the results (growth paths, scenario
   grids, cost splits) to a file beside the build scripts. A later re-run at a different lump
   sum or horizon is then a data change, not a rewrite.
2. Keep a small **Python generator**: data + chart primitives → HTML string. Copy
   `templates/report-charts.py` (line, grouped bar, stacked bar, log-scale ranked ladder,
   Indian digit grouping) and wrap the report's own prose around it.
3. Write the HTML, run the same headless-Chrome command, run the same verification loop.

Inline SVG is the right primitive: it prints deterministically, needs no JS or network, and
inherits the page fonts so the rupee and dash glyphs stay correct.

**Make every split reconcile to a stated total.** A cost or waterfall chart must sum to the
gross figure printed beside it. If fees + tax + "kept" falls short of the gross gain, a term
is missing — the usual one is *foregone compounding on money already paid out* of the
portfolio, which appears on no fee statement. An unreconciled chart is a wrong chart, and the
reconciliation is also your best bug detector for the model behind it.

Label rules, all learned from a defect that shipped and had to be fixed:
- Give every line chart an **explicit legend**. End-point value labels name the *amount*,
  not the series, so a reader cannot tell which line is which.
- On a log-scale or otherwise long ranked bar chart, reserve a fixed x for right-hand notes
  and keep the value label to the left of it. The longest bar is the one that overflows.
- Anything longer than ~3 characters inside a bar segment is illegible — omit it and keep the
  exact figures in the adjacent table.

## Pitfalls

- **Do not hard-code page breaks at fixed item indices.** Forcing a break after "item 7" of
  a list works once and then strands half-empty pages the moment any block's text length
  changes. Let `page-break-inside: avoid` on the block do the work and only force breaks
  between named sections.
- **Hand-written contents/TOC page numbers drift.** Content reflows during authoring and a
  table you expected to fit on one page spills onto three. ALWAYS derive the real page
  numbers from `pdftotext` output *after* the first render, patch the TOC, and re-render.
  Getting this wrong is the most common visible defect in a long report.
- **Never use Unicode sub/superscript characters** (₀₁₂, ⁰¹²) — use `<sub>` / `<super>`.
- **Rupee, em-dash and middle-dot render fine** through Chrome + system fonts. Do not
  substitute "Rs." for ₹ defensively; write the real glyph and verify visually.
- **Indian digit grouping**: financial documents for Indian users want the lakh/crore
  convention (₹5,88,72,233), not ₹58,872,233. Match the source statement's format.
- **A vision pass can misread chart colour and segmentation.** `vision_analyze` is reliable
  about layout, clipping and overflow, and unreliable about *which* series is which colour —
  it has reported a segment absent that was present. Verify chart geometry in code (parse the
  SVG `rect` fills and widths) before "fixing" anything it flags. Trust it for legibility;
  verify it for data.
- **Long writes truncate silently.** A large single HTML or generator write loses its tail.
  Split the document into `part*.py` modules that each expose a `build()` returning a string,
  assemble in a main module, and check the reported character count is what you expect.
- When patching a generator, use the `patch` tool on the offending source line. Do not
  string-replace against `\uXXXX` escapes in the Python source — hunting the exact escape
  form costs several round trips and silently half-applies edits.
- `/tmp` output disappears. Write deliverables to `~/Desktop` or a path the user named.
  Keep the build scripts and the dumped JSON in one named folder beside the deliverable and
  tell the user where it is, so the next iteration is a one-line change.

## Design — load `editorial-report-design` FIRST

This skill owns the render/verify pipeline; **visual design comes from the
`editorial-report-design` skill**. Load it before writing any CSS: it has nine named house
styles (FT, Economist, McKinsey, Swiss…), bundled typefaces (Source Serif 4 + IBM Plex Sans),
a complete A4 theme, SVG chart primitives and an anti-generic checklist. The user has judged
the former defaults here (navy `<th>` bars, zebra stripes, 9pt system font, "no shadows")
as "very 1990s" — never fall back to them. Keep: totals row with heavier top border,
right-aligned tabular numerals, one accent used sparingly.

Respect explicit content edits: if the user says "remove section X", remove it rather than
relocating or shrinking it, and find another way to carry any genuinely load-bearing
information that section held.

## Related skills

`pdf` (manipulate existing PDFs), `claude-design` (screen-first HTML artifacts),
`popular-web-designs` (design-system references), `docx`, `xlsx`, `powerpoint`.
