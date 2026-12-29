# Typography & Spacing Precision

Adapted from Dragoon0x/designcortex (MIT).

Lookup tables of exact CSS values grounded in perceptual evidence (Material 3, Apple HIG, Ant, Radix converge on them). Use these instead of averaged defaults. Tables preserved verbatim; UI-only sections (state overlays, focus rings, z-index) omitted as irrelevant to static reports except where noted.

## 1. Letter-spacing by size

Large type has open optical counters and looks loose without negative tracking; small type needs neutral or slightly positive tracking.

| Font Size | Letter-Spacing | Why |
|-----------|---------------|-----|
| 11-12px | `+0.03em` | Micro text needs air between glyphs |
| 13-14px | `+0.01em` | Small text, slight openness |
| 15-16px | `0` | Body text, neutral |
| 18-20px | `-0.01em` | Lead text, start tightening |
| 24-28px | `-0.015em` | Subheadings |
| 32-40px | `-0.02em` | Headings |
| 48-56px | `-0.025em` | Display small |
| 64-80px | `-0.03em` | Display large |
| 96px+ | `-0.035em` | Hero / statement |

**Rule:** If a font has built-in optical sizing (variable font with `opsz` axis), reduce these adjustments by ~40%.

Uppercase labels (section labels, table headers, KPI captions) are the exception: track them `+0.06em` to `+0.12em`.

## 2. Line-height by size

As font size increases, line-height ratio decreases. Large text at 1.5 looks double-spaced.

| Font Size | Line-Height |
|-----------|------------|
| 12px | `1.65` |
| 14px | `1.55` |
| 16px | `1.5` |
| 18px | `1.45` |
| 20-24px | `1.35` |
| 28-32px | `1.25` |
| 40-48px | `1.15` |
| 56px+ | `1.1` |
| 80px+ | `1.05` |

**Rule:** Serif body text needs +0.05 to +0.1 more. Monospace needs +0.05 to +0.1 as well.

## 3. Font-weight hierarchy — the 3-weight rule

Use exactly 3 weights. Not 2 (too flat), not 5 (too noisy).

| Role | Weight | When |
|------|--------|------|
| Heavy | `700` | Page titles, primary headings, important numbers |
| Medium | `500` | Subheadings, button labels, active nav, labels |
| Regular | `400` | Body text, descriptions, secondary content |

Exceptions: `600` when `500` lacks contrast against `400` in a specific face. `300` only for display text 48px+ in typefaces designed for light weights. Never for UI text.

## 4. Responsive type scale (clamp formulas)

```css
--font-size-body:    clamp(0.938rem, 0.875rem + 0.25vw, 1rem);
--font-size-lead:    clamp(1rem, 0.875rem + 0.5vw, 1.125rem);
--font-size-h3:      clamp(1.125rem, 0.875rem + 1vw, 1.5rem);
--font-size-h2:      clamp(1.25rem, 0.75rem + 2vw, 2rem);
--font-size-h1:      clamp(1.5rem, 0.5rem + 4vw, 3rem);
--font-size-display: clamp(2rem, -0.5rem + 8vw, 4.5rem);
```

Fluid clamp formula — for value MIN→MAX across viewport VP_MIN→VP_MAX: `clamp(MIN, CALC + Xvw, MAX)`. Example, 16px→48px across 320px→1280px: `padding: clamp(1rem, 0.333rem + 2.08vw, 3rem);`

For fixed-width A4 print, `vw` resolves against the print viewport (~794px at 96dpi) — clamp still works, but fixed rem values are more predictable: body 10.5–11pt, h2 18–20pt, h1 28–34pt.

## 5. Text rendering (always apply)

```css
body {
  -webkit-font-smoothing: antialiased;
  -moz-osx-font-smoothing: grayscale;
  text-rendering: optimizeLegibility;
}
```

Add `font-variant-numeric: tabular-nums;` on any column of numbers, and `font-kerning: normal;` on display headings.

## 6. Paragraph spacing

Space above headings > space below. This binds the heading to its content.

```css
h2 { margin-top: 2.5em; margin-bottom: 0.75em; }
h3 { margin-top: 2em; margin-bottom: 0.5em; }
p  { margin-bottom: 1.25em; }
```

## 7. Optimal reading width

```css
.prose { max-width: 65ch; }
```

Not `680px`. Characters are the unit of reading comfort; `ch` scales with font-size. On A4 with 16–18mm margins a single column at 10.5–11pt lands at ~75–85ch — either widen margins, use two columns, or set body copy inside a `65ch` block with charts/tables allowed to break out to full width.

## 8. Spacing system — base-4 scale

```css
--space-1: 4px;   --space-2: 8px;   --space-3: 12px;  --space-4: 16px;
--space-5: 20px;  --space-6: 24px;  --space-8: 32px;  --space-10: 40px;
--space-12: 48px; --space-16: 64px; --space-20: 80px; --space-24: 96px;
```

Never mix off-scale values (`15px`, `18px`, `22px`) with scale values in the same view.

### Component padding lookup

| Component | Padding (x / y) | Total Height |
|-----------|-----------------|-------------|
| Button sm | `12 / 6` | 32px |
| Button md | `16 / 10` | 40px |
| Button lg | `24 / 14` | 48px |
| Input | `12 / 10` | 40px (matches button md) |
| Card | `24` all | — |
| Card compact | `16` all | — |
| Modal body | `24` all | — |
| Modal header | `24 / 16` | 56px |
| Dropdown item | `12 / 10` | 40px |
| Toast | `16` all | — |
| Table cell | `16 / 12` | — |
| Table cell compact | `12 / 8` | — |

### Section spacing

| Context | Gap |
|---------|-----|
| Within field group | `8px` |
| Between fields | `20-24px` |
| Between sections | `32-40px` |
| Between page sections | `64-96px` |
| Hero to content | `80-120px` |

### Fluid spacing

```css
--section-gap: clamp(3rem, 2rem + 4vw, 6rem);
--container-pad: clamp(1rem, 0.5rem + 2vw, 3rem);
```

### Container widths

| Content | Max-Width |
|---------|-----------|
| Prose | `65ch` |
| Form single-col | `480-560px` |
| Form two-col | `720-800px` |
| Dashboard | `1200px` |
| Marketing | `1280px` |

## 9. Shadow & elevation

```css
--shadow-xs:  0 1px 2px 0 rgba(0,0,0,0.05);
--shadow-sm:  0 1px 3px 0 rgba(0,0,0,0.10), 0 1px 2px -1px rgba(0,0,0,0.10);
--shadow-md:  0 4px 6px -1px rgba(0,0,0,0.10), 0 2px 4px -2px rgba(0,0,0,0.10);
--shadow-lg:  0 10px 15px -3px rgba(0,0,0,0.10), 0 4px 6px -4px rgba(0,0,0,0.10);
--shadow-xl:  0 20px 25px -5px rgba(0,0,0,0.10), 0 8px 10px -6px rgba(0,0,0,0.10);
--shadow-2xl: 0 25px 50px -12px rgba(0,0,0,0.25);
```

| Element | Level |
|---------|-------|
| Card (resting) | `shadow-sm` or border (no shadow) |
| Card (hover) | `shadow-md` |
| Dropdown | `shadow-lg` |
| Modal | `shadow-xl` |
| Toast | `shadow-lg` |
| Sticky header (scrolled) | `shadow-sm` |

**Dark mode:** shadows invisible — use surface lightening instead. **Print:** shadows rasterise poorly and muddy tints; prefer border-only cards (`shadow-xs` at most). Never shadow + border on the same element.

## 10. Motion & timing

Relevant to the HTML/interactive version of a report; irrelevant to PDF.

| Interaction | Duration | Easing |
|-------------|----------|--------|
| Button press | `100-150ms` | `ease-out` |
| Toggle | `200ms` | `ease-in-out` |
| Tooltip show | `150ms` | `ease-out` |
| Tooltip hide | `100ms` | `ease-in` |
| Dropdown open | `200ms` | `ease-out` |
| Dropdown close | `150ms` | `ease-in` |
| Modal enter | `250ms` | `cubic-bezier(0.16, 1, 0.3, 1)` |
| Modal exit | `200ms` | `cubic-bezier(0.4, 0, 1, 1)` |
| Page transition | `300ms` | `cubic-bezier(0.4, 0, 0.2, 1)` |
| Skeleton shimmer | `1500ms` | `linear` (infinite) |
| Stagger gap | `50ms` | — |

**Exit rule:** exits are faster than enters. Always.

```css
--ease-default: cubic-bezier(0.4, 0, 0.2, 1);
--ease-in:      cubic-bezier(0.4, 0, 1, 1);
--ease-out:     cubic-bezier(0, 0, 0.2, 1);
--ease-spring:  cubic-bezier(0.34, 1.56, 0.64, 1);
```

Only animate `transform`, `opacity`, `clip-path`, `background-color` — never `width`, `height`, `top`, `left`, `margin`, `padding`, `border-radius`, `box-shadow`. Always include:

```css
@media (prefers-reduced-motion: reduce) {
  html { scroll-behavior: auto; }
  /* List the selectors that move. Avoid a blanket `*` override: it also kills useful colour and opacity feedback. */
  .animated { animation: none; transform: none; opacity: 1; }
  /* Movement that shows state (a rotated arrow) keeps its transform and just stops animating. */
  .moves { transition-property: color, background-color, border-color, opacity; }
}
```

## 11. Colour precision (the parts that matter for reports)

Dark-mode text — pure white on dark causes halation for ~33% of readers (astigmatism):

| Role | Light Mode | Dark Mode |
|------|-----------|-----------|
| Primary | `#0F172A` | `#F1F5F9` |
| Secondary | `#64748B` | `#94A3B8` |
| Disabled | `#94A3B8` | `#475569` |
| Placeholder | `#94A3B8` | `#64748B` |

Dark-mode surfaces (not pure black): Base `#09090B` · Surface `#0F0F12` · Elevated `#18181B` · Highest `#27272A` · Border `#27272A` · Border-strong `#3F3F46`. Brand colour on dark: desaturate and lighten (`oklch(55% 0.24 264)` → `oklch(68% 0.20 264)`).

State overlays (interactive HTML only): hover `0.08`, focus `0.12`, pressed `0.16`, disabled `0.38` (not 0.5), scrim `0.48`, image-text overlay `0.55–0.65`.

## 12. Anti-slop checklist

3+ matches = the output is slop. Start over.

**Typography:** `Inter` with no justification. `letter-spacing: normal` on 24px+ headings. Same weight for headings and body. `line-height: 1.5` on everything. No `max-width` on prose.

**Color:** Disabled at `0.5`. Hover is `opacity: 0.8`. Pure `#FFF` on dark. Pure `#000` dark bg. Full-saturation brand on dark.

**Spacing:** Mixed `16px` and `15px` in same view. Same spacing for sections and components. Heading margin-top ≤ margin-bottom.

**Shadow:** Same shadow on everything. Shadows on dark mode. Shadow + border on same element.

**Motion:** `transition: all 0.3s ease`. No `prefers-reduced-motion`. Same duration enter/exit. Animating `width`/`height`/`margin`.

**Layout:** `z-index: 9999`. No content max-width. Magic breakpoints. `px` fonts with no scaling.

## 13. Quick reference

### 5 values Claude gets wrong

```
1. Disabled opacity:   0.38    not 0.5
2. Hover overlay:      0.08    not "opacity: 0.8"
3. Dark mode bg:       #09090B not #000000
4. Dark mode text:     #F1F5F9 not #FFFFFF
5. Heading tracking:   -0.02em not normal
```

### 5 CSS values that signal quality

```
1. letter-spacing: -0.02em   (headings — optical awareness)
2. opacity: 0.38             (disabled — system knowledge)
3. outline-offset: 2px       (focus — accessibility care)
4. transition: 150ms ease-out (buttons — motion intent)
5. max-width: 65ch           (prose — reading science)
```

## 14. Presets

| Preset | Feel | Primary | Fonts |
|--------|------|---------|-------|
| **Zinc** | Dev tool, dark | `#3B82F6` | Geist Sans + Mono |
| **Sand** | Editorial, warm | `#B45309` | Newsreader + Inter |
| **Carbon** | Luxury, dark | `#C9A96E` | Instrument Serif + Libre Franklin |
| **Chalk** | SaaS, clean | `#2563EB` | Plus Jakarta Sans |
| **Moss** | Organic, earthy | `#2D6A4F` | DM Sans + Mono |
| **Neon** | Bold, dark | `#A855F7` | Space Grotesk + Mono |

Custom config: decide six things — theme (light/dark), brand colour, fonts, density, radius, separation method (borders vs shadows vs whitespace). For reports, Sand and Carbon pair naturally with the Editorial/FT/Economist house styles; Chalk/Zinc with McKinsey/Fathom/Takram.
