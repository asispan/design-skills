---
name: ux-design-skill
description: Studio-grade UX/UI design process with Koto-level craft.
version: 1.0.0
---

# UX Design Skill — Operate as a Design Studio

Turns a design request into studio-quality output by running a compressed
version of how top brand/product studios (Koto, DesignStudio, Instrument)
actually work: **strategy → direction → system → build → critique**. Never
skip straight to pixels.

Grounded in a verified local corpus: 287 Fudge guides (`~/design-bank/`),
VoltAgent/bergside/oh-my-design collections (`/tmp/dmd/`, re-clonable), and
first-party DESIGN.md files (Atlassian, Vercel, Nuxt, Mintlify, Clerk).
Companion skills: `design-reference-bank` (research), `design-md` (authoring).

## When to use

Any request to design, redesign, or art-direct a UI: landing pages, product
interfaces, dashboards, portfolios, decks-as-sites, brand surfaces. Also for
critique requests ("does this look good?").

## Always: keep a decision log

Every time this skill is used, whatever the size of the task: while
implementing, keep a running list of the taste and design decisions you run
into that weren't in the user's prompt. Output them at the end, along with the
other options you considered for each one.

- Log each decision when you make it. A list rebuilt at the end invents
  alternatives you never weighed.
- Put the list in the final reply itself, not only in a file. It is a requested
  deliverable, so a general reply-length limit doesn't drop it.
- If one option was the only one you considered, say so.
- If the prompt settled everything, say there were no unprompted decisions.

For each entry give the decision, why, and the other options considered.

## The five phases

### 1 — Strategy (the Koto move: words before pixels)

For a website or landing page, read `references/page-anatomy-gates.md` now:
list the real material, name the visitor's job, and take the section order from
that job. For any redesign, its section 7 comes before the first edit.

Before any visual choice, write a 5-line brief. If the user's ask is vague,
draft it yourself and show it — don't interrogate them:

- **Audience**: who must this convince, and of what?
- **One idea**: single memorable concept the design expresses (Koto calls
  this the brand idea — e.g. Venmo = "money as conversation")
- **Emotional register**: pick 2 adjacent + 1 tension adjective
  ("calm, editorial — with one loud move")
- **The loud move**: every memorable design has exactly one. Oversized type,
  a single saturated accent, an unexpected mark. Name it explicitly.
- **What this must NOT feel like**: the anti-reference kills genericism.

### 2 — Direction (ground in real references, never invent from vibes)

```bash
cd ~/design-bank && python3 dbank.py search <adjectives from brief>
python3 dbank.py show <domain> Colors      # measured palettes
python3 dbank.py show <domain> Typography
python3 dbank.py fonts <family>            # who uses what
```

Pick a named recipe from `references/direction-recipes.md` or blend two.
Present 2–3 directions max, each in 3 lines (name, loud move, reference
domains). Make them differ in structure, not just styling. Let the user pick
unless they've delegated taste.

Each direction carries a **font pair**, not a font: choose an archetype and pair from
`~/.hermes/skills/creative/claude-design/references/font-pairing.md` (fontpair.co bank —
free Google/Fontshare faces, so it doubles as the licensed-face substitute list). Give the
2–3 directions different archetypes so the user is choosing a voice, not a weight. Encode
the pair as `typography` tokens with roles (`display`, `body`, optional `mono`).

### 3 — System (tokens before screens)

Author a spec-conformant DESIGN.md (see `design-md` skill for schema):
semantic token names (`canvas`, `ink`, `action`, `accent` — not `blue-500`),
component variants as sibling keys, `omitted:` for deliberate gaps.

```bash
npx -y @google/design.md lint DESIGN.md          # 0 errors, 0 warnings
npx -y @google/design.md export --format css-tailwind DESIGN.md
```

Non-negotiables from the craft file: one accent max, WCAG AA (4.5:1) on all
component pairs, depth via surface temperature not shadow stacks, type scale
with ≥1.8x jump between body and display.

### 4 — Build

Read `references/deslop-ui.md` first: less text, fewer borders, better layout.
Its collision table says which rule wins when it disagrees with a recipe.

On web pages, build and review the hero alone before anything below it
(`page-anatomy-gates.md`, section 6).

Apply the exported tokens. The shell stays quiet; content carries
personality (verified pattern across the whole corpus). Real copy, never
lorem ipsum — placeholder text hides rhythm problems. Design dark/light both
if the recipe calls for polarity flips.

### 5 — Critique (the team's second half)

Self-review against `references/craft-principles.md` checklist, then:

```bash
npx -y @google/design.md lint DESIGN.md   # re-lint after build drift
```

Run the quick pass at the end of `references/deslop-ui.md`, then delete more.

Then run the measurable pass in `references/layout-math.md`: ten rules with a
number each (sidebar columns, chart smoothing, nested radii, maps under
sheets, card prices, overnight axes, segmented rings, portrait crops, QR
quiet zone, 360 pivots). Read it **before building** any of those, and
measure the rendered page. Tested helpers: `scripts/layout-math.mjs`.

For web pages, also clear the hard floor and measure the numbers in
`references/page-anatomy-gates.md`, then get its cold review from a subagent
that didn't build the page.

Check the two-warning cleanup loop (contrast fix → orphan fix, see
`design-md` skill). For live pages, load `web-ux-auditing` skill. State in
the summary which craft rules you bent and why — studios break rules
deliberately, not accidentally. End the reply with the decision log.

## Pitfalls

- **A perfect lint score can be an empty file.** No `token-summary` finding
  means nothing parsed (the Vercel false-pass). Verify export emits tokens.
- **Don't ship licensed faces silently.** Söhne, Tiempos, Circular, ABC
  Diatype appear constantly in references; substitute free equivalents
  (see craft file) and tell the user.
- **Two loud moves = zero loud moves.** If the accent color AND display type
  AND a gradient all shout, cut until one remains.
- **Corpus /tmp/dmd/ is ephemeral.** Re-clone per ecosystem.md in
  `design-reference-bank` if missing; `~/design-bank/` is permanent.
