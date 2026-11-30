# Live web app → editable Figma screen catalogue

Use when asked to "put all the designs/screens of <site> into Figma so we can tweak them and port changes back". Deliverable: every UI state, web + mobile, as editable layers built from components and colour variables that map 1:1 to the site's CSS.

## 1. Inventory states from source, not from browsing
Read `index.html`, the CSS (`:root` vars, breakpoints, `@media`) and the JS render functions. List every state: default + each mode toggle, search results / no matches, every toast string, popups, panel loading / filled / empty / form / error, dialog ready / running / done / error, secondary pages (About). Use real API responses for one fully-populated record and one empty record (`curl` the site's own API) so copy and numbers are true.

## 2. File structure
- Pages: `🖥📱 Screens · Web + Mobile`, `🧩 Foundations & Components`, `📸 Live reference`. **One screens page, each web frame immediately followed by its mobile twin** (web 1440, 80 gap, mobile 390, 240 between pairs; row height = tallest frame in the row + 320). The user wants the two side by side for comparison, not on separate Web/Mobile pages. Pair the Live reference screenshots the same way.
- Rows grouped by flow (A map & search, B feedback, C panel states, D dialog states, E full-length scroll versions + static pages), with a row label TEXT above each. Frame names `Web / 11 Place · tested` and `Mobile / 11 Place · tested` share the number, so pairing is a regex on `^(Web|Mobile) / (\d+)`. A "full-length" variant (frame grown to panel height) is the one the user edits copy in.
- Converting an older two-page file: move the mobile frames with `webPage.appendChild(frame)` (that works across pages after `setCurrentPageAsync` on both), re-flow the rows, update the header text, then remove the emptied page. Keep the page that has comments pinned on it: comments anchored to a node follow that node, but the comment's `pageId` stays the same.
- Desktop 1440×900, mobile 390×844, matching the CSS breakpoint.

## 3. Foundations first (one call), then components (one call)
- Colour variables in one collection, names = CSS var names, `setVariableCodeSyntax('WEB', 'var(--x)')`; include JS-only constants (tier colours, brand colours). Effect styles for each box-shadow; text styles for each recurring font rule. Inter stands in for system-ui.
- Atoms as components/variant sets (button kind×state, toggle mode, legend mode×size, badges, stat tile, marker tier×ring, logo badges). Composite cards stay frames built by functions — content varies too much for useful components.
- Persist `{componentName: setId}` to `ids.json`; inject into later calls.

## 4. Canvas/map backgrounds
Capture with ego-browser at 2× DPR with UI hidden by an injected `display:none` style, upload once onto holder frames on the Live reference page (`upload_assets` + `nodeIds`), keep the returned `imageHash`es, and fill every screen's background rect with `{type:'IMAGE', imageHash, scaleMode:'FILL'}`; lock that layer.

## 5. Build harness (keeps calls small and re-runnable)
- `lib.js` (fonts, `paint(varName)` binding variables, `T()`, `AL()` auto-layout helper) is prepended to every `use_figma` code string by a Python runner; `screens_lib.js` (instance helper `I(name, variant)`, `txt(inst, layer, s)`, card builders) is spliced in on a marker; `__FILE:x.json__` placeholders inline data. One runner script, one tiny entry file per row (`const MOBILE=…; const ONLY=['C'];`).
- Each row build deletes frames by exact name before recreating → idempotent; row y-offsets computed from existing frame heights so rebuilding one row doesn't move others.
- One `use_figma` call per row (~5 frames); run rows sequentially (same page), in a background terminal when the total exceeds the foreground cap.
- QA every row with the `get_screenshot` tool (saved via a small snap script) and a vision check before moving on.

## 6. Adding brand assets later (e.g. logos)
Upload SVGs with `upload_assets` (no `nodeIds`) → editable vector trees on the page → wrap each in a fixed-size badge frame (round, clip, ring stroke OUTSIDE), `rescale` the vector to fit, `createComponentFromNode`, `combineAsVariants` with a monogram fallback variant, add the set id to `ids.json`, update the builders, rebuild only the rows that render them.

## 7. Syncing shipped site changes back into the existing screens
Use when the site changed (often from a comment round) and the user says "update the Figma designs". Edit the existing frames in place; don't rebuild the catalogue.
1. Global sweeps first, one call across all screens: delete removed components' instances (match `type==='INSTANCE'` + name), move layout chrome (e.g. sidebar left→right: set x, flip the shadow offset, shift the controls and attribution that it would cover), repurpose obsolete screens (rename the frame, remove the dead layer) instead of deleting them, and put fixed overlays back under dialog backdrops (`insertChild(indexOf(backdrop), node)`).
2. New atoms on Foundations (CTA, chevron, tooltip, new text style), each with a `description` that states the behaviour rule (when shown, where placed). Renamed badge copy goes into the main component, but instances often carry text overrides, so set the text on each instance too.
3. Panel rebuild: write ONE `rebuild(CFG)` function that edits a panel in place (clone siblings for new cards so styling carries over, remove dead columns per table row, turn cards into accordions). Run it on one screen, screenshot, fix it, then loop it over the rest with per-screen configs (`kind`, `inRange`, `accOpen`, `cta`, `full`) inside `try/catch`, returning one line per screen. Guard re-runs with a marker child (`if (F(panel,'Content')) return`) so a retry never doubles clones.
4. Use real numbers from the production API for the records shown (curl it first). For conditional UI, show both states across the pair of screens (e.g. out-of-range vs in-range), and rename the frames to say which.
5. Only the "full-length" screens get resized to their content; viewport screens keep 1440×900 / 390×844 and let the sidebar clip. After a padding or copy change, re-fit the full screens and re-place anything positioned from the bottom (CTA, tooltip).
6. Match column widths to the live site: measure `td.getBoundingClientRect()` widths in the browser and copy them, rather than guessing fixed widths that overflow when the padding changes.
7. If a layer differs from what you last wrote (e.g. a header retyped), the user edited it by hand: treat that as the spec, apply it to every screen AND the live code, and say so.

### Auto-layout: footer pinned to the bottom when content is short, following it when long
Panel = vertical auto-layout, HUG, padding 0, `minHeight` = viewport height, `primaryAxisAlignItems = 'SPACE_BETWEEN'`; children = `Content` (HUG) + `Footer`. Do NOT give `Content` `layoutGrow = 1`: it then stops hugging its children, clips the last card, and the panel's height stops growing with the content.

## Pitfalls
- Concatenated libs share one scope: a duplicate top-level `const`/function name fails the whole script before it runs.
- Text nodes have no padding; to reserve space (e.g. beside a close button) give the text a FIXED width.
- `layoutGrow` must be 0/1; FILL text inside a WRAP auto-layout collapses — set FIXED width.
- Reproduce live bugs faithfully (e.g. a nowrap toast overflowing on mobile) and name the frame so; flag it to the user rather than silently fixing it in the design.
