---
name: json-render-ui-answers
description: "Answer with json-render UI components, not prose."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [macos, linux, windows]
metadata:
  hermes:
    tags: [json-render, generative-ui, widgets, preview-directive, hermes-desktop]
    related_skills: [hermes-inline-chat-widgets, architecture-diagram]
---

# Answering with json-render UI

## Overview

The user installed `vercel-labs/json-render` so that answers in the Hermes desktop
app arrive as **rendered UI components, not walls of prose**. A prebuilt runtime
lives at `~/.hermes/json-render-kit`. You write a JSON spec; a script inlines it
with the renderer into one self-contained widget file; you deliver it with
`::preview`.

**This is the default answer format in the desktop app** for anything with
structure: comparisons, metrics, status, breakdowns, trends, checklists,
step/timeline data, "which should I pick", portfolio/holdings tables.

## When to Use

Use a widget when the answer has **any** of:
- more than ~2 numbers the user will compare
- a comparison across options (→ `Comparison`)
- status/progress/health (→ `Timeline`, `ProgressBar`, `Badge`)
- a trend or distribution (→ `LineChart`, `BarChart`, `Sparkline`)
- a table that would otherwise be markdown (→ `Table`, `KeyValue`)
- KPIs / headline figures (→ `Metric` in a `Grid`)

**Stay in prose for:** one-line factual answers, yes/no, a single command,
code that should be copyable, or an explanation whose value IS the sentences.
A widget wrapping one sentence is worse than the sentence. Prose + a small
widget is often the right combination — lead with the answer, illustrate below.

## Workflow

```bash
cd ~/.hermes/json-render-kit
# 1. write spec JSON  -> /tmp/spec.json   ({ "spec": {...}, "state": {...} })
node scripts/build_widget.mjs /tmp/spec.json ~/widget.html
# 2. verify it MOUNTED (never skip)
~/.hermes/venvs/widgetverify/bin/python scripts/debug_direct.py ~/widget.html
# if that venv is missing, probe with ego-browser instead:
#   page.goto('file:///…/widget.html'), wait 4s, page.evaluate node/text counts
```

`debug_direct.py` prints console errors + `PROBE:{nodes,txt,hasJR}`.
- `nodes` > 0 and `txt` containing your content ⇒ it rendered.
- `nodes:0` with `hasJR:true` ⇒ **spec/prop error**, read the CONSOLE line.

**A mounted widget is not a complete widget.** Whole sections vanish silently on a
bad prop or enum value (see the `Timeline` and `Comparison` pitfalls), and the
node count still looks healthy. Before delivering, grab `document.body.innerText`
and assert one distinctive string from **every** section you authored —
`t.includes("Hour 24")`, `t.includes("Walk away")` — and for a long report also
confirm the text length roughly matches what you wrote. A section that is absent
from that text is a spec bug, not a layout opinion.

Then deliver with the directive alone on its own line:

```
::preview{file="/absolute/path/widget.html"}
```

For a visual check (layout, clipping, crushed columns) load the file, screenshot
it, and `vision_analyze` the shot. **Inject dark tokens before the screenshot** —
the harness page is white while every token is dark, so an un-themed shot makes
the vision pass report "all text invisible / not shippable" and sends you fixing
CSS that already works:

```js
await page.evaluate(() => {
  const s = document.createElement('style');
  s.textContent = 'html,body{background:#12141a !important} body{--foreground:#e6edf3;' +
    '--muted-foreground:#9aa7b8;--border:#2a3242;--card:#161b24;color:#e6edf3 !important}';
  document.head.appendChild(s);
});
```

`!important` on `html,body` is required — a plain `html{background}` loses to the shell's own
rules and the shot still comes back white. If it is *still* white, prepend a fixed dark div
(`position:fixed;inset:0;background:#12141a;z-index:-1`) and re-shoot before touching any token:
never "fix" a colour bug that is a measurement artefact.

Read `bodyBg=rgba(0,0,0,0)` in the un-themed shot as the only authoritative
background fact. Content sitting flush left with no outer padding is also
expected — the app frame supplies the gutter, so do not add margins of your own.

## Spec format

Flat: a `root` id plus an `elements` map. Every element needs `children` (`[]` if none).

```json
{
  "state": { "tab": "a" },
  "spec": {
    "root": "s",
    "elements": {
      "s":  { "type": "Stack", "props": { "gap": "md" }, "children": ["h","g"] },
      "h":  { "type": "Heading", "props": { "text": "Title", "level": 2, "subtitle": "sub" }, "children": [] },
      "g":  { "type": "Grid", "props": { "columns": 3 }, "children": ["m1"] },
      "m1": { "type": "Metric", "props": { "label": "Cost", "value": "$42", "delta": -12.5 }, "children": [] }
    }
  }
}
```

### Components (24)

| Group | Components |
| --- | --- |
| Layout | `Stack` (direction/gap/align/wrap), `Row`, `Grid` (columns/gap), `Card` (title/subtitle/tone), `Divider` |
| Text | `Heading` (text/level/subtitle), `Text` (content/muted/size/weight), `Badge` (label/tone), `Code` (code/language), `Link` (label/href) |
| Data | `Metric` (label/value/delta/deltaTone/hint), `Table` (columns/rows/align/dense), `KeyValue` (items[]), `List` (items/variant) |
| Charts | `BarChart` (data[{label,value,tone}]/unit/max), `LineChart` (series[{name,points}]/labels/area), `ProgressBar` (label/value/max), `Sparkline` (points) |
| Structure | `Callout` (title/**body**/tone), `Timeline` (items[{title,detail,status}]), `Comparison` (options/rows[{label,values}]/recommended) |
| Interactive | `Button` (label/variant), `Tabs` (tabs[{**id**,label}]/value), `Toggle` (label/value) |

`tone`: `default | accent | positive | negative | warning | muted`.
`Text` and `Heading` support `**bold**` and `` `code` `` inline.
`Metric.delta` accepts a number (`-12.5` → renders `-12.5%`, auto-coloured by
sign) or a preformatted string.

### Dynamic behaviour (verified working)

- `{"$bindState": "/path"}` — two-way bind (`Tabs.value`, `Toggle.value`)
- `{"$template": "Active: ${/tab}"}` — interpolate state into a string
- `{"$state": "/path"}` — read state
- `"visible": [{"$state":"/showDetail"}]` — conditional render (element-level, sibling of `type`). It is **truthiness only**: there is no `== value` form, so a multi-section report cannot switch panes off one state key. Use `Tabs` only when you just need the buttons (they render labels, not panes) and put every section in the tree unconditionally; for a sectioned report, plain `Stack` + `Heading` beats a `Tabs` bar that toggles nothing.
- `"on": {"press": {"action":"askHermes","params":{"prompt":"..."}}}` — a Button
  press sends a hidden user turn via `window.hermes.send`. Respond by
  **rewriting the widget file**, not with prose.
- **Links do NOT work inside a widget.** The preview iframe is `sandbox="allow-scripts"` only (no `allow-popups`, no `allow-top-navigation`), so `Link` anchors and the `openUrl` action (`window.open`) are both silently blocked. Put every URL the user must click in the chat markdown below the `::preview` line; use the widget for the numbers only.

## Pitfalls (all hit and fixed while building this)

- **A `Card` body is a `children` entry, not a sibling.** The card renders its
  children, so a `Text` placed after the card in the same parent `Stack` renders
  *outside* it — the card then reads as a title-only empty box in every review
  pass. Always `Card.children = ["t1"]` and put the prose in that `Text`.
- **Backticks around an HTML tag render literally.** `` `<time datetime>` `` in a
  `Callout.body` shows the backticks; write the words ("no machine-readable
  date") or put the chip on the bare tag name only (`` `time` ``).
- **`Callout.body` is one paragraph.** Three or more findings belong in a `List`
  under a `Heading`; a dense callout buries them and the next pass calls it
  unreadable. Reserve `Callout` for a single takeaway.
- **A quoted `Table` cell must name its real column type.** If a cell holds a URL
  path rather than a host, label the column "host or URL" — a path under a HOST
  header is a silent credibility hit on a teardown.
- **Two component contracts.** Implementations here use the native
  `ComponentRenderer` shape `({ element, children, emit, on, bindings })` and read
  `element.props`. `defineRegistry` from `@json-render/react` unwraps
  `element.props` into `props` — mixing them makes `element` undefined and throws
  `Cannot read properties of undefined (reading 'props')`. `entry.jsx` therefore
  registers `componentImpls` **directly**, no adapter.
- **A wrong prop name renders NOTHING, silently.** Canonical names are in the
  table above. Components accept common aliases (`text`/`content`/`label`/`body`)
  via a `pick()` helper, but do not rely on it — `Callout` wants `body`,
  `Text` wants `content`, `Tabs` items want `id` (not `value`).
- **`Timeline` status is an enum: `done | active | pending | failed`.** Anything else (`current`, `in-progress`, `queued`) is not in the impl's `STATUS` map, so `st.col` throws and the **whole Timeline section renders as nothing** — no error, no partial list. Use `active` for "where we are now".
- **`Comparison.recommended` is an INDEX, not a label.** The impl does
  `typeof p.recommended === "number" ? p.recommended : -1`, so passing the option
  *string* (the natural reading of the docs) silently highlights nothing and drops
  the `PICK` pill — no error, just a plain table. Pass a 0-based number.
- **`Table` has no column-width control** — it is `width:100%` auto-layout, so one
  long prose column crushes the short ones. A trailing `Verdict` column ends up
  wrapping a two-word verdict, and the wrap makes the first word sit above the row
  divider as if it belonged to the row above. Put long text in `Card`s (tone = the
  verdict colour, verdict in the title) instead, and never let a narrow column hold
  wrapping text.
- **Always eyeball the render, not just the probe.** `debug_direct.py` only proves
  it mounted; both defects above passed the probe cleanly and were only visible in
  the `verify_widget.py` screenshot via `vision_analyze`. Run that step for any
  table/comparison widget.
- **zod is stubbed in the runtime bundle** (`src/zod-stub.js`, aliased at build).
  Core builds schemas at module scope so zod cannot be tree-shaken: it was 76% of
  the bundle (415 KB → 96 KB). Safe because the render path never validates —
  the only `safeParse` calls are in explicit spec-lint helpers. **If you ever need
  runtime spec validation, do it at authoring time with real zod** via
  `src/catalog.js`, never by un-stubbing the widget bundle.
- **512 KB widget cap.** Each widget inlines the ~97 KB bundle, so a typical file
  is ~100 KB — fine. Don't inline large datasets; summarise first. Over ~500 KB
  the file is silently truncated and renders as a blank slab.
- **`</script>` in embedded JSON** terminates the host script tag.
  `build_widget.mjs` escapes `</` → `<\/`; keep that if you hand-roll a page.
- **Preact, not React.** Aliased for size. Avoid React-18-only APIs
  (`createRoot` does not exist in `preact/compat` — use `render`).
- **Verifier needs its own venv:** `~/.hermes/venvs/widgetverify` (websocket-client).
  Never pip-install into the Hermes venv.
- **CSS vars need fallbacks** (`var(--foreground, #e6edf3)`) or text can render
  invisible where tokens are absent.
- **Never use `font-family: inherit` in the widget.** A `srcdoc` iframe is its
  OWN document on an opaque origin — there is no parent to inherit from, so it
  falls back to the browser default (**Times/serif**) and every widget looks
  wrong. `build_widget.mjs` names a real stack:
  `var(--font-sans, -apple-system, BlinkMacSystemFont, "Segoe UI", Inter, ...)`.
  Same trap for **form controls**: `button/input/select/textarea` do NOT inherit
  font, so an explicit `font: inherit` rule is required or buttons go serif.
  Verify with `scripts/font_probe.py <widget.html>` — it prints the COMPUTED
  family per element type and asserts `SERIF leftovers : 0`.
- **font_probe / verifier races.** Give the widget ~4s before probing; an
  unmounted page reports missing elements and phantom serif counts. If a probe says
  `mono elements : 0` **and** no table/button rows, it measured too early —
  re-run, don't "fix" the CSS. A vision pass can race the same way: if headings
  and metric values read as "invisible", confirm the dark tokens are injected
  before touching a theme token.
- **A parent page's font cannot reach the widget** (opaque origin), so probing
  by reaching into `iframe.contentDocument` returns `no-doc`. Load the widget as
  a top-level document instead — same "no parent to inherit from" condition.

## Rebuilding

Edit `src/catalog.js` (declaration + description the model reads) **and**
`src/components.jsx` (implementation), keeping prop names in sync, then:

```bash
cd ~/.hermes/json-render-kit && ./scripts/build.sh
node --input-type=module -e "import {catalog} from './src/catalog.js'; console.log(Object.keys(catalog.data.components).length)"
node scripts/build_widget.mjs examples/smoke.json /tmp/t.html   # regression spec
~/.hermes/venvs/widgetverify/bin/python scripts/probe_state.py  # interactivity
~/.hermes/venvs/widgetverify/bin/python scripts/font_probe.py /tmp/t.html  # fonts
```

Changing the widget **shell** (fonts, base CSS, transparent background) means
editing `scripts/build_widget.mjs`, not the components — then rebuild every
widget you still want to ship, since the shell is baked into each file.

`examples/smoke.json` exercises every component, `$bindState`, `$template`,
`visible`, and `askHermes` — use it as the regression test after any change.
