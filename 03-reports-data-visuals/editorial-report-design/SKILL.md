---
name: editorial-report-design
description: "Use when an HTML/PDF report must look well designed."
version: 1.0.0
license: MIT
platforms: [macos, linux]
metadata:
  hermes:
    tags: [design, report, pdf, html, typography, charts, editorial]
    category: creative
    related_skills: [pdf-report-generation, data-craft, claude-design, design-reference-bank]
---

# Editorial Report Design

House styles (FT, Economist, McKinsey…), A4 print CSS, inline-SVG charts, real typefaces.
Makes a report someone opens and says "this is well designed". It layers on top of
`pdf-report-generation` (which owns the Chrome render + verify loop) and REPLACES that
skill's "design defaults" section — the navy `<th>` bars, zebra stripes, 9pt system font
and "no shadows, no gradients" advice produce a 2008 accountant's memo. Do not use them.

Three sources are folded in, each as a reference file:

| File | Gives you | Load when |
|---|---|---|
| `references/house-styles.md` | 9 named house styles (Financial Times, McKinsey, The Economist, Goldman, Swiss/NZZ, Fathom, Takram, Editorial, Minimal): exact hex, type stacks, chart palettes, layout signatures | always — pick one by name before writing CSS |
| `references/typography-precision.md` | Lookup tables: letter-spacing and line-height by size, 3-weight rule, heading margin-top > margin-bottom, 65ch measure, base-4 spacing | always — apply while writing CSS |
| `references/anti-generic.md` | The AI-design tells (cream+terracotta, eyebrow labels, `01 ·` numbering on non-sequences, one italic word per headline, `→` on links) and the plan→review→build process | before the first render, as a self-audit |
| `references/components.md` | HTML+CSS for masthead, KPI row, callout, segmented bar, badges, table, tabs, comparison/risk grids, timeline, 5 SVG diagram patterns — all on `var(--…)` tokens | when you need a component |

For **screen-first** briefings (dark themes, interactive ECharts, no A4 constraint) use the
`data-craft` skill instead. This skill is for documents that will be printed or sent as PDF.

## Workflow

1. **Name the house style out loud** ("This is an FT-style research note") and the surface
   (a report is a *Learn* surface: one finding per section, charts follow the paragraph that
   introduces them). Read that style's block in `house-styles.md`.
2. **Write the token block first** — 5–6 named colours, two typefaces with roles, page
   margins. Check it against `anti-generic.md`: if it is what you would produce for any
   report, change something deliberately.
3. **Copy the templates** into the project folder and adapt:
   - `templates/theme_ft.py` — complete A4 print CSS for the FT style (the other styles are
     a token swap: paper/ink/rule/accent colours + type stack).
   - `templates/charts.py` — inline-SVG `ranked_bars`, `segmented_bar`, `stacked_rows`,
     `legend`. Pure functions, data in → SVG string out.
   - `templates/build_example.py` — a full 10-page build (cover, figures, grouped table,
     two-column reasoning, caveats) driven from `rows.json` + `content.json`.
   - `templates/md_to_ft_pdf.py` — **existing Markdown report → FT PDF** in one command
     (`md spec.json`): cover with KPI figures + executive summary box, `##` sections, ✅/⚠
     → ✓/† verification marks. Use this when a research report already exists as `.md`.
     Set the running footer via `theme_ft.css(footer)` — never ship another report's footer.
4. **Render with headless Chrome** and **verify with the `pdf-report-generation` loop**:
   `pdfinfo` for page count, `pdftotext` per-page line counts to catch orphans, `pdftoppm`
   contact sheet → `vision_analyze`, and a code assertion that every source row's name and
   code appear in the PDF text.
5. Deliver `MEDIA:` the PDF; keep the `.py` + `.json` beside it so edits are a re-run.

## Typefaces — the half of "wow" that costs nothing

Georgia/Arial fallbacks are the single biggest tell. Bundled in `assets/fonts/` (OFL):
**Source Serif 4** (Regular/It/Semibold/SemiboldIt/Bold/BoldIt) and **IBM Plex Sans**
(Regular/Medium/SemiBold/Bold). Install once with
`cp ~/.hermes/skills/creative/editorial-report-design/assets/fonts/* ~/Library/Fonts/`
(Linux: `~/.local/share/fonts/` + `fc-cache -f`). Headless Chrome then embeds them; confirm
with `pdffonts out.pdf` — you want `SourceSerif4-*` and `IBMPlexSans` rows, not Helvetica.

Pairing used by the FT template: serif for display and body (600 weight for headings, never
700), Plex Sans for every number, label, table cell and caption. Three weights total.

**Font pairing beyond the bundled pair.** Source Serif 4 + Plex Sans is one pair from the
*Contrast-classic / Superfamily* archetypes, not the only answer. Pick the archetype and pair
from `~/.hermes/skills/creative/claude-design/references/font-pairing.md` (fontpair.co bank)
and name it next to the house style in step 1: "FT-style note · Pairing: Reverse editorial ·
Chivo / Lora". For print, favour archetypes 1–3 (serif in the body reads best on paper);
rotate pairs between unrelated reports and keep one pair across a series. A new pair must be
installed locally before render (headless Chrome does not reliably wait for web fonts) and
confirmed in `pdffonts`. Map it into the house-style tokens: display face → headings/cover/
KPI figures, text face → body; numbers, labels and tables go in whichever half is the sans.
Hindi/Odia content uses the Multi-script archetype — show a specimen page first.

**A brand that mandates its own faces wins over the bundled pair.** Fetch from the foundry (Fontshare
serves a zip per family: `curl -sL -o f.zip https://api.fontshare.com/v2/fonts/download/<family>`),
install into `~/Library/Fonts`, `fc-cache -f`, and confirm in `pdffonts` exactly as above. Do not
substitute a lookalike: the palette names the faces and the deliverable is judged against it.

## Print-CSS rules learned the hard way

- **Full-bleed paper colour — every page, edge to edge**: put the background on the page
  box itself: `@page { background: #FFF1E5; }` (literal hex — `var()` does not resolve
  inside `@page`) plus `print-color-adjust: exact` on `html`. `background` on `html`/`body`
  AND the old `<div class="paper">` with `position:fixed; inset:-30mm` both stop at the
  `@page` margin in headless Chrome, leaving a white frame the user rejected. Verify by
  sampling corner pixels of every page (`pdftoppm -r 30` + PIL `getpixel` at all four
  corners must equal the paper colour) — a vision pass misses a thin white margin.
  Applies to any non-white house style (FT salmon, Economist, Editorial paper tones).
- **Keep a table group with its rows**: wrap each group in its own `<tbody class="grp">`
  and set `tbody.grp { page-break-inside: avoid }`. `tr { page-break-inside: avoid }` alone
  lets a group header strand at the foot of a page.
- **Cover overflow**: a cover that is two lines too long pushes the byline onto a page of its
  own. Check `pdftotext` per-page line counts after every render; a page with < 5 lines is
  an orphan. Trim vertical margins on the cover before trimming content — then shrink the
  summary box text (9.5pt), `h1` (28pt) and drop the contents line.
- **Don't start every `##` section on a new page**: short sections leave pages 1/3 full.
  Page-break only the big sections (snapshot, deep-dives, references); let the rest flow.
  Small tables get `table { break-inside: avoid }` so one row never strands on the next page.
- **Nested Markdown lists need 4-space indents in python-markdown**; 2-space sub-bullets
  silently flatten into the parent list. Re-indent before converting.
- **Charts belong where the text discusses them**, and a half-page chart after a heading
  will not fit — a `figure { page-break-inside: avoid }` then leaves a near-empty page.
  Move the figure or shrink `row_h`; do not force breaks at item indices.
- **Two-column reasoning** (`columns: 2; column-rule`) with `.indblock { break-inside: avoid }`
  reads far better than a stacked list and halves page count. Run-in labels
  (`<span class="runin">2008</span>`) beat ALL-CAPS eyebrows.
- Chart titles state the finding ("Listed depth is thinnest where the counter-cyclical logic
  is strongest"), the sub-line names the measure, the caption carries the source. Legend
  colours: one accent for the thing the reader should notice, one neutral for the rest.
- `svg text { font-family: "IBM Plex Sans" }` so chart labels match the page.
- **SVG silently clips at the viewBox edge.** Chrome defaults `svg` to `overflow:hidden`, so a
  value label whose start x is near the right edge loses its last character — a chart showed
  "$8.67bn" as "$8.67b" with no error. Size the label gutter to the *formatted* string, not a
  bare number (`value_w` must fit `$8.67bn`, not `8.67`), and verify by grepping the formatted
  label in `pdftotext` output. A vision pass reads a clipped label as a typo or misses it.
- **`h3 { break-after: avoid }`** (plus the legacy `page-break-after`). Without it a heading at
  the foot of a page strands with its figure on the next — and the per-page line-count orphan
  check will not catch it, because the page is otherwise full.
- **TOC page numbers need a two-pass render**: match unique opening headings only after the last front-matter page, not from a fixed page number. A separate contents page repeats section titles and can make every chapter appear to start there. Re-render with measured starts and verify they still match.

## Anti-tells checklist (run before delivering)

- No ALL-CAPS tracked labels; no `01 ·` numbering unless content is a sequence.
- No single italic/coloured word in a headline as decoration.
- No left-border accent cards; hierarchy comes from rules, scale and weight.
- No `#0B0B0B`/`#111` posing as black in a light theme — use the style's ink value.
- Exactly two families with fixed roles (+ mono only for code); pairing archetype named;
  `pdffonts` shows both, no Helvetica/Times fallbacks.
- No `→` appended to links or contents lines.
- Numbers are tabular (`font-variant-numeric: tabular-nums`) and right- or left-aligned
  consistently within a column.

## Pitfalls specific to this toolchain

- `read_file` output is line-numbered (`12|code`). Never write it back to disk via
  `execute_code` without stripping the prefix — it silently corrupts the build script.
- Probe the rendering interpreter with `from PIL import Image` before choosing a contact-sheet backend. For a PyMuPDF pipeline, compose page pixmaps directly using the recipe in `pdf-report-generation/references/chaptered-print.md`.
- **Long HTML written by hand: write it in part files and `cat` them together.** A single
  multi-KB `write_file` truncates; `cat p1.html p2.html p3.html > index.html` keeps each write
  small and still gives one renderable file. Split at section boundaries.
- `pdftoppm` rasters go to `/tmp/<prefix>-NN.jpg`, not the Desktop; delete after viewing.
- **Derive every deliverable from one content module.** Build the `.md` and the `.html`/PDF from
  the same section data via a converter, not by hand-editing a second copy. A hand-copied
  Markdown version silently lost three table columns and their citations while still looking
  complete; a converter makes drift impossible and makes the citation numbering consistent.
- **Assert numbers agree across artifacts.** A chart rounded independently of the prose
  (`$620m` label vs `$619m` body) is a real defect a reader will notice. Grep that each key
  figure string appears in both the PDF text and the Markdown.
- **A footnote-style citation scheme should number on first use, not by hand.** Write citations
  as `[[r:key]]` against a keyed reference registry and let the builder assign numbers in order
  of appearance, then assert the sets of cited and defined numbers are equal — that catches
  dangling and orphaned references mechanically.
- **Cap screenshot height and pair phone shots 2-up.** A full-column-width portrait screenshot
  eats a third of an A4 page: eighteen of them took the same report from 18 to 33 pages. Set
  `figure img { max-height: 74mm }` (84mm when paired, ~62mm in a three-up) and put two in a flex
  row. Check the page count after the first render and re-render if it inflated.
- **When two vision passes contradict each other, measure the pixels.** Thin light display faces
  antialias into apparent grey at 70 dpi, and reviewers then read 4.5:1 text as a contrast
  failure. Sort the darkest pixels in the text band (`PIL`, `getpixel`) before changing a colour:
  if they reach the ink value, the type is fine and the complaint is a rasterisation artefact.
- **A section that overflows by a couple of lines leaves an orphan page.** Tighten that section
  (`.tight { font-size: 9.5pt }` with reduced list margins) rather than deleting content, and
  re-check the per-page line counts — an orphan page is 20 lines and under.
