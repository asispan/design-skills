---
name: design-reference-bank
description: Ground UI design in 287 real-site guides via dbank.py.
version: 1.0.0
---

# Design Reference Bank

A local corpus of **287 DESIGN.md guides reverse-engineered from real
websites** (the Fudge collection), plus the upstream design.md spec repo.
Use it to ground visual direction in evidence instead of inventing a palette
from vibes.

## When to use this

- The user asks for a design/landing page/UI "like X" or "in the style of X"
- You need a real, defensible palette, type pairing, or layout system
- You're about to author a `DESIGN.md` and want grounding first
- The user wants to know how a specific site is put together

For live, screenshot-backed references and user moodboards (`dt_...` IDs), also use the `designtaste` MCP (`search_sites`, `find_similar_sites`, `get_site`, `get_saved_list`); see the `learn-taste` skill for how saved lists count as user taste.

Pair with the **`design-md`** skill, which covers the spec/schema/linting.
This skill is *research*; that skill is *authoring*.

## Layout

```
~/design-bank/
├── dbank.py                    # query CLI (stdlib only, no deps)
├── fudge/design-md/*.md        # 287 real-site guides
├── designmd-spec/docs/spec.md  # upstream spec, source of truth
└── examples/charcoal-editorial/DESIGN.md  # worked example, lints 0/0
```

Refresh either corpus with `git -C ~/design-bank/fudge pull` (or
`designmd-spec`).

## Querying the bank

```bash
cd ~/design-bank

python3 dbank.py stats                      # corpus summary
python3 dbank.py list stripe                # find domains by substring
python3 dbank.py search dark editorial serif # rank guides by relevance
python3 dbank.py show claude.com            # full guide
python3 dbank.py show claude.com Colors     # just one ## section
python3 dbank.py fonts                      # font frequency across the bank
python3 dbank.py fonts "instrument serif"   # which sites use a given face
python3 dbank.py colors 0f                  # guides using a hex family
```

`search` weights domain-name hits 25x and Overview/Visual-language hits 4x
over raw body frequency, so results lead with guides that are *about* the
query rather than ones that mention it in passing.

## Workflow: reference → conformant DESIGN.md

1. **Find references.** `dbank.py search <mood/industry/adjectives>`. Pull 2–3
   guides, not one — you want a synthesis, not a clone.
2. **Read the load-bearing sections.** `show <domain> Colors`,
   `show <domain> Typography`, `show <domain> "Visual language"`. Guides
   separate *captured* facts from *interpretation* — trust the tables (they
   carry measured hex/px values); treat prose as directional.
3. **Synthesize, don't copy.** Map observed values onto the spec's semantic
   names (`primary`, `surface`, `on-surface`, `headline-display`, `body-md`).
   The bank's token names are descriptive labels invented per-site, not
   official naming — rename them to the spec's recommended set.
4. **Author frontmatter yourself** per the `design-md` skill.
5. **Lint and drive to zero:**
   `npx -y @google/design.md lint DESIGN.md`
6. **Export** for the target stack (`css-tailwind`, `json-tailwind`, `dtcg`).

## Pitfalls

- **Bank guides are NOT valid DESIGN.md files.** Verified: 0 of 287 have YAML
  frontmatter and 0 have fenced yaml blocks. Linting one yields "No YAML
  content found." They're prose + markdown tables. Never hand one to the
  linter or an export command and expect tokens.
- **Section names differ from the spec.** The bank uses `Visual language`,
  `Captured pages`, `Responsive behavior`, `Scope note`; the spec's canonical
  order is Overview → Colors → Typography → Layout → Elevation & Depth →
  Shapes → Components → Do's and Don'ts. Translate, don't paste.
- **"Unavailable" appears in value cells.** Guides are honest about what the
  capture couldn't measure. Never transcribe `Unavailable` into a token —
  choose a defensible value and say that you did.
- **Some guides explicitly warn against exact-copying** colors that weren't
  measured. Respect that; keep the *relationships* (dark canvas, one warm
  accent) rather than fabricating precise hexes.
- **Fonts are often licensed commercial faces** (Söhne, Tiempos, ABC Diatype,
  GT America, Circular). Naming one in a token doesn't grant a license — flag
  this and offer a free substitute (Inter, Geist, DM Sans, EB Garamond,
  Instrument Serif) when the user is actually shipping.
- **Trademark/IP:** site names and screenshots belong to their owners. The
  guides are direction, not assets to redistribute.
- `dbank.py fonts` uses a seed list plus table extraction, so a face absent
  from both won't be counted — confirm with
  `dbank.py search "<font name>"` before saying "nobody uses it."

## Sources

- Fudge bank: https://github.com/scroobius-pip/fudge-design-md (MIT for the
  repo structure; referenced materials remain their owners')
- Spec: https://github.com/google-labs-code/design.md (Apache-2.0)

## Inspiration bookmarks

`references/inspiration-sites.md` holds curated live inspiration/asset sites. Browse them for moodboards; append new lists there with source.

## Other collections & first-party files

The local Fudge bank is one of many. See **`references/ecosystem.md`** for the
full verified landscape: the 107k-star `VoltAgent/awesome-design-md` hub,
CJK/iOS/aesthetic-specific collections, URL→tokens extraction tools, and the
live first-party DESIGN.md URLs published by Atlassian, Vercel, Nuxt, Mintlify,
Clerk, and Resend — plus measured lint conformance for each (spoiler: nothing
in the wild lints clean).
