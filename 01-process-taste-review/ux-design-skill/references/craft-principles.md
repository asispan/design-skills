# Craft Principles — distilled from 3,800+ DESIGN.md files

Every principle below was observed repeatedly across the verified corpus
(287 Fudge guides, VoltAgent 74 brands, first-party files), not invented.
Domains in parens are consultable via `dbank.py show <domain> <section>`.

## Color

1. **One canvas, one ink, one accent.** The strongest systems run 3 semantic
   roles plus grays (claude.com, 10er.com, 1600.agency). Atlassian's 445
   warnings show what happens past ~50 tokens: drift and dead refs.
2. **Warm near-black beats pure black.** #141413 (claude), #0d253d (stripe
   ink) — pure #000 reads harsh next to text. Reserve it for poster moves
   (15th.plus-ex.com).
3. **Depth = surface temperature, not shadows.** Dark systems layer
   #141413 → #1A1918 → #1F1E1D and let borders do the rest.
4. **The accent must earn scarcity.** Terracotta on claude.com appears in
   <5% of the surface area. If the accent exceeds ~10%, it's a canvas.
5. **Every component pair ≥ 4.5:1.** The linter enforces it; fix by
   repointing pairs, not deleting tokens (two-warning loop).

## Typography

6. **Pair one expressive voice with one workhorse.** Serif display + sans
   body (claude: Tiempos+Inter; affinity.studio: serif poster + quiet sans),
   or heavy grotesk display + same-family body (1600.agency).
7. **Corpus font census** (`dbank.py fonts`): Inter 70, Circular 51,
   Geist 29, Times 26, Google Sans 13 — Inter is the default workhorse; an
   expressive display face is what differentiates.
8. **Display must jump ≥1.8x over body**, usually with negative tracking
   (-0.01 to -0.02em) and weight *drop* (stripe runs 300-weight at 56px).
9. **Licensed faces — substitute and disclose:** Söhne→Inter/Instrument
   Sans, Tiempos→Fraunces/Source Serif 4, Circular→DM Sans/Manrope,
   ABC Diatype→Inter, GT America→Public Sans, Neuehaasgrotesk→Inter Tight.

## Layout & shell

10. **Quiet shell, loud content** (youworkforthem.com is the canonical
    case): chrome stays monochrome and small; specimens/imagery/claims
    carry the personality.
11. **Editorial confidence = fewer, larger moves.** Oversized centered
    claims + generous whitespace (100x.bot, 10er.com). Density is a choice
    for tools (cavalry.studio), not a default.
12. **Polarity flips as chapters.** White↔black section alternation gives
    rhythm without new colors (alpine.inc, affinity.studio, cotool.ai).
13. **Rounded is an identity decision.** Tight radii read technical/serious;
    `full` pills read consumer. Never mix sharp and rounded in one view
    (spec Do's/Don'ts).

## Tokens & system hygiene

14. **Semantic names describe role, not appearance**: `canvas`, `ink`,
    `action`, `action-ink`, `accent`, `border`, `surface-raised`. The
    corpus's best files (VoltAgent stripe) read like a story.
15. **Variants are sibling keys**: `button-primary-hover`, never nested.
16. **Declare gaps with `omitted:`** instead of eating warnings.
17. **Wire every token to a component or delete it** — orphans signal an
    unmaintained system (Atlassian: 255 orphans).

## The Koto layer (studio behavior, not artifact)

18. **Name the idea before choosing hex.** A design direction you can't
    phrase in one sentence will not survive contact with a second screen.
19. **Optimism bias**: when two options are equal, pick the more confident
    one — bigger type, plainer language, fewer decorations.
20. **Critique is a phase, not a feeling.** Run the checklist; say which
    rules were bent deliberately.

## Pre-ship checklist

- [ ] One-sentence idea stated
- [ ] Exactly one loud move
- [ ] ≤1 accent color; accent <10% of surface
- [ ] Display/body jump ≥1.8x
- [ ] All pairs ≥4.5:1 (lint clean, 0e/0w)
- [ ] Export emits tokens (not the empty-file false pass)
- [ ] No licensed fonts shipped silently
- [ ] Real copy in comps
- [ ] `deslop-ui.md` quick pass done: every count at its target or the exception named
- [ ] Web pages: `page-anatomy-gates.md` hard floor clear, cold review done, exceptions named
- [ ] Applicable `layout-math.md` rules measured on the rendered page, not eyeballed
