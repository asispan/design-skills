# Font pairing — archetypes and a vetted pair bank

Source: fontpair.co (2,500+ curated free pairs from Google Fonts + Fontshare; browse
`/all`, `/category/{serif,sans-serif,display,monospace,handwriting}`). Every family below is
free for commercial use: Google Fonts = OFL, Fontshare = ITF Free Font License.

Shared by `claude-design`, `ux-design-skill`, `editorial-report-design`,
`pdf-report-generation`. Pick the pair **before** writing CSS, state it in one line
("Pairing: Contrast-classic · Libre Baskerville / IBM Plex Sans"), then build.

## Rules

1. **Contrast, not conflict.** Pair two faces that differ on one clear axis (serif vs sans,
   display vs text, geometric vs humanist) and agree on the rest (x-height, proportions,
   mood). Two faces that are *almost* the same (Inter + Roboto) read as a mistake.
2. **Roles are fixed.** One face = display (headings, cover, KPI figures); one = text (body,
   tables, captions). Optional third = mono for code/data only. Never a fourth family.
3. **Weights ≤ 3 across the pair** (e.g. display 600, text 400/500). Display faces
   (Playfair, Abril Fatface, Clash Display, Tanker) are headline-only: never below ~24px /
   18pt and never for paragraphs.
4. **Match x-height** at the sizes used; if the body looks smaller beside the heading face,
   adjust with `font-size-adjust` or a size bump, not by swapping weights.
5. **Vary the pair across artifacts.** Do not default to the same pair every time (that is
   the same tell as default-Inter). Choose the archetype from the register, then rotate
   within the archetype's bank. Reuse a pair only when the user's brand/series requires it.
6. **Inter / system-ui only as a chosen half of a pair**, never as the unexamined default.
7. **Verify the fonts actually loaded**: screen → `document.fonts.check('16px "Lora"')`;
   PDF → `pdffonts out.pdf` lists the family names, not Helvetica/Times/Arial.

## The eight archetypes (pick one per artifact)

| # | Archetype | Display / Text | Register it fits | Pairs from fontpair.co |
|---|---|---|---|---|
| 1 | **Contrast-classic** | serif / sans | reports, research notes, finance, proposals | Libre Baskerville + IBM Plex Sans · Libre Baskerville + DM Sans · Libre Baskerville + Instrument Sans · Libre Baskerville + Figtree · Libre Baskerville + Libre Franklin · Spectral + Karla · Petrona + Manrope · Recia + Manrope · Gambetta + Karla |
| 2 | **Reverse editorial** | sans / serif | long reads, essays, case studies, books (serif body reads best in print) | Chivo + Lora · Chivo + Spectral · Chivo + IBM Plex Serif · Chivo + Rasa · Manrope + Newsreader · Manrope + Faustina · Alegreya Sans + Merriweather |
| 3 | **Superfamily** | one family, two styles | safest; corporate, multi-language, dense docs | IBM Plex Sans + Plex Serif (+ Plex Mono) · Source Serif 4 + Source Sans 3 · Alegreya + Alegreya Sans · Merriweather + Merriweather Sans |
| 4 | **Display + workhorse** | high-contrast display / neutral text | covers, landing heroes, posters, decks | Playfair Display + Lora · Playfair Display + Be Vietnam Pro · Playfair Display + Fira Sans · Abril Fatface + Fira Sans · Alumni Sans + Libre Franklin |
| 5 | **Modern grotesk duo** | expressive sans / quiet sans | product, SaaS, tech brands, portfolios | Clash Display + Space Grotesk · Clash Display + Archivo · Clash Display + Epilogue · Plein + Switzer · Tanker + Space Grotesk · Manrope + General Sans · Manrope + Sora |
| 6 | **Slab + rounded** | slab serif / soft sans | friendly consumer, education, kids, food | Bitter + Raleway · Bree Serif + Varela Round · Glegoo + Varela |
| 7 | **Technical** | text face / mono | dev docs, data briefs, changelogs, engineering reports | Work Sans + JetBrains Mono · Spectral + Inconsolata · Space Mono + Roboto Mono (mono-only, terminal aesthetic) |
| 8 | **Multi-script** | Latin face / Indic companion | Hindi, Odia, Tamil, Telugu documents | Libre Baskerville + Tenali Ramakrishna · Arsenal + Tiro Tamil · Gurajada + Suravaram (Telugu) |

### Choosing quickly

- Printed / PDF report → 1, 2 or 3 (editorial-report-design's default Source Serif 4 + Plex
  Sans is archetype 1/3; rotate to another 1/2 pair when a series isn't involved).
- Deck or cover → 4 or 5. Product UI / dashboard → 5 or 3 (sans-sans; numbers in the text face
  with `tabular-nums`). Developer surface → 7.
- Content in Hindi/Odia → archetype 8: pick a Latin face whose stroke contrast matches the
  Indic face. Odia options on Google Fonts: Noto Sans Oriya / Noto Serif Oriya, Anek Odia,
  Baloo Bhaina 2 (check availability on fonts.google.com before committing). Hindi: Tiro
  Devanagari Hindi (pairs with Tiro/Libre Baskerville-style serifs), Noto Sans Devanagari,
  Mukta. Have a native reader judge Indic rendering — show a specimen.

## Loading

**Screen HTML** (Google): one `<link>` with only the weights used —
`https://fonts.googleapis.com/css2?family=Chivo:wght@600&family=Lora:ital,wght@0,400;1,400&display=swap`.
**Fontshare**: `https://api.fontshare.com/v2/css?f[]=clash-display@600&f[]=switzer@400,500&display=swap`.
For file:// decks or offline artifacts, download woff2 and use local `@font-face` (or
base64-inline) so the artifact works without network.

**PDF via headless Chrome**: network fonts are racy at print time. Download the TTF/OTF
(Google: `github.com/google/fonts/tree/main/ofl/<family>`; Fontshare: zip from the font page),
install to `~/Library/Fonts/` (Linux `~/.local/share/fonts` + `fc-cache -f`) or reference via
local `@font-face src: url("file:///…")`, then confirm with `pdffonts`.

## CSS skeleton

```css
:root {
  --font-display: "Chivo", "Helvetica Neue", sans-serif;   /* archetype 2 */
  --font-text:    "Lora", Georgia, serif;
  --font-mono:    "JetBrains Mono", ui-monospace, monospace; /* only if needed */
}
h1, h2, h3, .kpi { font-family: var(--font-display); font-weight: 600; }
body             { font-family: var(--font-text); font-weight: 400; }
td.n, .figure    { font-variant-numeric: tabular-nums lining-nums; }
```

Swap a pair = change two tokens. Keep the archetype name in a CSS comment so the next edit
knows why.
