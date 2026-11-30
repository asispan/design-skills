# The DESIGN.md Ecosystem — Other Collections

Verified 2026-08-06 via GitHub API + live linting with `@google/design.md` 0.4.0.
Star counts move fast; re-check with the API snippet at the bottom.

## The landscape

| Repo | Stars | What it actually is |
|---|---:|---|
| `VoltAgent/awesome-design-md` | 107k | **The de-facto hub.** ~74 brands, real YAML frontmatter. 4x Google's own repo. |
| `google-labs-code/design.md` | 27k | The spec + CLI. Source of truth for *format*, not content. |
| `VoltAgent/awesome-claude-design` | 3.3k | 68 systems, README-only (links out) |
| `bergside/design-md-chrome` | 2.6k | Chrome ext: extract styles from any site → DESIGN.md |
| `dembrandt/dembrandt` | 2.4k | CLI: URL → design tokens (TS, MIT) |
| `bergside/awesome-design-skills` | 2.2k | 67 aesthetic *skills* — SKILL.md + DESIGN.md pairs |
| `bergside/typeui` | 1.7k | UI generation tooling |
| `rohitg00/awesome-claude-design` | 963 | Grouped by aesthetic family, remix recipes |
| `kzhrknt/awesome-design-md-jp` | 899 | **Japanese/CJK typography** — genuinely different, not a translation |
| `VoltAgent/official-design-md` | 464 | **Tracker of first-party files.** Highest signal per byte. |
| `kwakseongjae/oh-my-design` | 413 | 400+ quality-graded refs, one-command install |
| `Paidax01/web-to-design-md` | 394 | Website → DESIGN.md converter |
| `Meliwat/awesome-ios-design-md` | 160 | 200 systems, iOS/SwiftUI/Compose slant |
| `shaom/brand-to-design-md-skill` | 180 | Brand URL → source-aware DESIGN.md skill |

Discover more: `https://github.com/topics/design-md` (113+ repos).

## First-party DESIGN.md files (companies publishing their own)

These are live URLs, not reverse-engineered. Fetch directly:

```bash
curl -sSL https://atlassian.design/DESIGN.md   # 80KB, deepest token set seen
curl -sSL https://vercel.com/design.md         # Geist, report-site oriented
curl -sSL https://nuxt.com/design.md           # Nuxt UI + Tailwind v4
curl -sSL https://mintlify.com/design.md       # light/dark paired values
curl -sSL https://clerk.com/design.md          # prose, no frontmatter
curl -sSL https://resend.com/design.md         # stub → points to Agent Skills
```

## Conformance reality check (measured, not assumed)

Sampled 25 `DESIGN.md` files per collection through the linter:

| Collection | clean (0e/0w) | files w/ errors | no-YAML |
|---|---:|---:|---:|
| VoltAgent/awesome-design-md | 0/25 | 0 | 5 |
| bergside/awesome-design-skills | 0/25 | 0 | 0 |
| kwakseongjae/oh-my-design | 0/25 | 0 | 0 * |
| Meliwat/awesome-ios-design-md | 0/25 | 0 | **25** |

\* **A low warning count can hide the worst failure.** `oh-my-design` scored
just 1 warning per file — the *best* raw number in the sample — but it is the
least usable collection of the four. Every one of its **880** files nests all
tokens under a custom `tokens:` key:

```yaml
omd: "0.1"
tokens:
  source: prose-derived
  colors:
    primary: "#f82f62"   # invisible to the spec
```

Verified across all 880: **880 nest under `tokens:`, 0 use top-level schema
keys.** The linter emits exactly one `token-like-ignored` warning and stops —
it can't see inside to report anything else. Consequence:

```
$ design.md export --format css-tailwind <any oh-my-design file>
@theme {
}
```

Every export from all 880 files is empty. Rank collections by *tokens that
survive export*, never by warning count. The fix is mechanical though — lift
the contents of `tokens:` to the top level and the files become usable.

First-party files linted:

| File | errors | warnings | dominant issue |
|---|---:|---:|---|
| vercel | 0 | 0 | *no tokens at all* — prose skill, not a token file |
| clerk | 0 | 1 | no YAML frontmatter |
| resend | 0 | 1 | stub page, redirects to Agent Skills |
| mintlify | 0 | 43 | nested `{light,dark}` maps unsupported by spec |
| nuxt | 0 | 172 | 169 `broken-ref` — uses `brand:`/`theme:` custom keys |
| atlassian | **29** | **445** | 203 broken-ref, 255 orphaned, 11 contrast |

**Nothing in the wild lints clean with tokens.** Not the community collections,
not the companies. Treat every file as *reference material to translate*, never
as drop-in spec-conformant input.

## Pitfalls

- **`0 errors / 0 warnings` can mean "nothing parsed."** Vercel's file scores a
  perfect zero because it has no tokens — its frontmatter is only
  `name`/`description` (a Claude-skill header, not a DESIGN.md schema). Always
  confirm a `token-summary` info finding is present; no summary = no tokens.
- **Verify download completeness before linting.** A truncated fetch of
  atlassian.md (31KB of 80KB) cut the YAML mid-string and produced a bogus
  "No YAML content found." Compare `content-length` to bytes on disk. Some
  hosts omit the header — re-fetch and compare sizes instead.
- **Custom top-level keys silently break refs.** Nuxt uses `brand:` and
  `theme:` instead of `colors:`, so all 169 `{theme.*}` references dangle. The
  `token-like-ignored` rule is the tell — 3 fired on exactly those keys.
- **Nested light/dark values aren't in the spec.** Mintlify's
  `base-default: { light: '#fff', dark: '#0a0b0f' }` makes the linter read the
  map's numeric indices as typography properties. Emit two token sets instead.
- **Star counts are not quality.** The 107k-star hub still had 461 warnings
  across a 25-file sample and 5 files with no YAML whatsoever.
- **iOS collection is prose-only.** All 25 sampled had no YAML — same posture
  as the Fudge bank.

## Re-checking the landscape

```bash
curl -sS "https://api.github.com/search/repositories?q=topic:design-md&sort=stars&order=desc&per_page=50" -o /tmp/d.json
python3 -c "import json;[print(f\"{r['stargazers_count']:>8,} {r['full_name']}\") for r in json.load(open('/tmp/d.json'))['items']]"
```

Write the curl output to a file first — piping large GitHub API JSON through
terminal capture gets truncated and fails to parse.
