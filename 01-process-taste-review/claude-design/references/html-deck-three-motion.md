# Editable, directable HTML deck (16:9 + three.js + motion)

Recipe for a presentation deck the user will edit in-page and then direct slide by slide ("slide 6: make the stack explode on step 2"). Build the *framework + placeholders* first; the user directs motion afterwards, so every knob must be a data attribute, not hard-coded JS.

## File layout (multi-file, opens straight from file://)

Put it in the folder name the user gives you. If they give none, use a short project folder under `~/projects/`.

```
<deck>/index.html        slides + <template data-tpl> blanks + directing cheatsheet comment
<deck>/css/deck.css      tokens, type scale, layout helpers, edit affordances, HUD
<deck>/vendor/three.global.js   three r160 converted to window.THREE (scripts/three-module-to-global.py)
<deck>/js/textures.js    window.LP_TEX = {name: dataURL} for every 3D texture (scripts/build-textures.py)
<deck>/js/stage3d.js     IIFE, reads window.THREE, sets window.Stage3D
<deck>/js/deck.js        IIFE: scaling, nav, motion, builds, editing, persistence, overview
<deck>/fonts/ assets/    local copies (webp via `cwebp -q 86`)
<deck>/present.command   optional http launcher
```
Load them in order with plain `<script src>` tags: three.global, textures, stage3d, deck. The user opens `index.html` directly. Under file://, `type="module"` fails silently and leaves a black stage. WebGL `texImage2D` of a local file throws a cross-origin error, but data-URL images are same-origin. So `tex(name)` should prefer `window.LP_TEX[name]` and fall back to the asset path, with a console warning on file://. DOM `<img>`, fonts and IndexedDB all work on file:// in Chrome. Downscale the inlined textures (about 540 px wide for phone screens, 1400 px for wall boards), which keeps the total under about 1 MB.

## Stage
- Fixed `#stage` 1920×1080, `transform: translate(-W*s/2,-H*s/2) scale(s)` with `s=min(innerWidth/1920, innerHeight/1080)`, `left/top:50%`, origin 0 0.
- Canvas `#gl` sits inside the stage under `#deck` (z 1 vs 2) at 1920×1080 CSS px; set `renderer.setPixelRatio(s*dpr)` so it renders at displayed resolution.
- Slides that show 3D get `class="see-through"` (transparent bg).
- **Frame + pastel card** (The user's slide style): put one `#frame` div in the stage (`position:absolute; inset:var(--frame-gap); border-radius:var(--frame-r); transition:background-color .5s`) under the canvas. Set the stage background to the palette white and make every `.slide` background transparent. Each slide carries `bg-<hue>` classes that define `--bg` plus text tokens. `go()` sets `#frame.style.backgroundColor = getComputedStyle(next).getPropertyValue('--bg')`. Unregistered custom properties resolve `var()` at computed time, so the value is a real colour. Clip the canvas with `clip-path: inset(var(--frame-gap) round var(--frame-r))` so 3D never covers the frame. The overview thumbnails need their own `::before` card, because they clone slides without `#frame`.
- **Text tokens per hue:** dark ink on the light pastels and a deeper accent on lavender or periwinkle for contrast. Use near-white text on saturated violet.
- **Palette files** (e.g. a Coolors PDF) carry the hex codes as text. Extract the text (PyMuPDF `page.get_text()`) rather than eyeballing a render.

## Motion vocabulary (WAAPI, no library)
- `data-m=rise|fade|drop|slide-l|slide-r|scale|blur|wipe|wipe-up|rule|split|count`, `data-d` delay, `data-dur`, `data-ease`.
- `split`: wrap words in overflow-hidden spans, stagger translateY(105%)→0, then **restore the original innerHTML on finish** so contenteditable never sees the span soup.
- Loops: `.phone[data-scroll=secs]` scrolls a long screenshot inside a DOM phone; `.pan[data-pan=secs] > :first-child` pans a wide track/board (alternate, ease-in-out). Cancel loops on slide leave.
- Long Figma boards (sections thousands of px wide) look like grey slabs when panned: render the **child frames** individually and lay them out as a reel of phones with state-name captions instead.
- **Edit-safe count-up** (`[data-count]`): call `countUp(slide)` from `go()` (skip when `instant`). On each entry, cancel any running tick and restore the saved text. Then read the target number from the element's *current text* with a regex, animate only that substring from 0 (ease-out cubic, about 1.4 s), and finally restore the exact original text. Because the target is whatever the user typed, in-page edits stay correct; never hard-code the target in a data attribute.
- CSS-only entry motion keyed on `.slide.is-active` (bar `scaleX` grow, SVG arrow drawn with `pathLength="1"` plus `stroke-dashoffset` 1→0) re-runs on every entry without any JS.

## Builds + 3D steps
- Default to **no** `data-step` on text content. Use staggered `data-m="rise"` with increasing `data-d` so everything is visible on entry. Keep steps only for 3D state changes or when the user asks for click-to-reveal.
- `data-step=n` elements start opacity 0; → reveals the next step before advancing.
- Scene params carry `"steps":{"1":{...}}`; merge base+steps≤n on each step.
- `maxStep(slide)` must include BOTH DOM `[data-step]` and the keys of `scene-params.steps`, else a slide with only 3D steps skips straight to the next slide.

## Stage3D scene registry
- One renderer; `setScene(name, params)`: same name as current → tween to new params (camera-move feel across slides); different name → fade canvas out ~380ms, swap, fade in.
- Each scene = `{scene, camera, enter(params, snap), update(t, dt)}`; params helper damps numbers (`a+(b-a)*(1-exp(-k*dt))`) and snaps strings/arrays.
- Useful starters: shader `ribbon` (domain-warped fbm silk in brand colours, falloff keeps the type side dark), `phone` (ExtrudeGeometry rounded handset + ShapeGeometry screen with remapped UVs; scroll a tall screenshot via `texture.repeat.y = imgW*(SH/SW)/imgH`, `offset.y=(1-rep)*(1-scroll)`; supports `phones:[...]` arrays), `stack` (flat floor planes with canvas-text labels, isometric root tilt, `explode`/`highlight`), `wall` (image planes grid + camera drift/focus), `dots` (6k points morphing scatter/sphere/ring/grid/wave).
- **Handset models:** the `phone` scene takes a `device` param (`iphone` by default, or `android`). In `enter()`, when a set's device differs from the requested one, build the other mesh, remove the old one from the scene and add the new one in place. Keep the same `userData {screenMat, SW, SH}` contract so screen binding still works.
- **Realistic Android build:** a flat dark-grey aluminium extrude (MeshPhysical, metalness about 0.85, roughness about 0.26, clearcoat, small bevel) and a black glossy glass face. The display has thin bezels (screen about 95% of the body width, corner radius just inside the body's). Add a punch-hole camera (black circle plus a tiny blue-black glint) about 0.036 units below the top edge, and right-edge volume and power keys as thin boxes. Lay a canvas-gradient glare over the display (additive blending, about 0.16 alpha falling to 0 at a third of the diagonal). A triple-lens camera island on the back shows when the phone turns. Use the Figma home frame whose status bar is already Android-style.
- Placement for a hero phone beside text: about `x 0.86, ry -0.45, rx 0.05, rz 0.03, scale 0.86`, with `autoscroll 0` (static per the user's preference). At scale 1.0 or more, the top and bottom get clipped by the card.
- Expose `deck.Stage3D.tweak({...})` on window for live directing from the console.
- **Endless balancing act** (a see-saw that keeps trying to hold a ball still but never manages): use a PD controller on the plank angle, `cmd = kp*(x_seen - x_target) + kd*v_seen`, clamped to ±0.22 rad.
  - The controller sees the ball position late (a ring buffer of about 0.15 s).
  - The plank follows the command with first-order lag (`servo` about 3/s).
  - Ball acceleration is `-g*0.55*sin(angle)` plus a sum-of-sines nudge (`wobble*(sin 1.1t + 0.6 sin(2.3t+1) + 0.4 sin(0.37t+2))`).
  - Integrate at a fixed 1/120 s substep, with the ball clamped between the box face and the plank end.
  - Tune offline with a 20-line Python simulation before wiring: aim for the ball staying on the far half and the plank swinging about ±0.15 rad. A good starting point is kp 0.5, kd 0.3, lag 0.15, wobble 0.4.
  - Use `toneMapped:false` on pastel materials, because ACES tone mapping turns pastels to khaki.
- Size check for 3D props: with a FOV-30 camera at z=11, half-width is about 5.2 units. Keep a prop's right edge inside the card, roughly `x + halfLength*scale < 4.4`.
- First-pass scenes are usually too dark/too big: screenshot every slide (with all steps built) and tune brightness, scale and y so 3D never crosses the coord rule or the title.

## In-page editing (user wants to edit placeholders on the page)
- Auto-tag leaf text blocks with `data-edit`; edit mode toggles `contenteditable="plaintext-only"`. Keyboard nav must ignore keys while `activeElement.isContentEditable` (Esc blurs).
- `.ph` figures: double-click → file picker, or drag-drop → data URL into the `<img>`.
- Slide ops: Shift+N template menu (`<template data-tpl>`), Shift+D duplicate, Shift+⌫ delete, Shift+↑/↓ move.
- Autosave cleaned `#deck` innerHTML to **IndexedDB** (data-URL images blow localStorage's 5 MB). Store `data-version` with it and ignore a snapshot whose version differs from the file — otherwise later agent edits to index.html are silently masked by stale browser state. Bump `data-version` whenever you edit the file.
- ⌘S: `showSaveFilePicker` once, keep the handle in IndexedDB, write the baked HTML (strip contenteditable/runtime classes) back to index.html; fallback download.
- Placeholder copy = `<span class="todo">[…]</span>`, styled as plain text (no highlight for the user). Never invent metrics; unknowns stay bracketed.

## Bulk edits to index.html (Python regex)
- The directing cheatsheet comment contains a literal `<section class="slide …" data-title=…>` example, so slide-matching regexes catch it and miscount. Either strip comments first or anchor the pattern so it excludes `[`/`|` in the class.
- Split templates off (`h.index('<template')`) before renumbering or recolouring slides, then handle templates separately.
- Insert or delete slides by anchoring on a neighbour's `data-title` (`re.search(r'<section class="slide[^"]*" data-title="X".*?</section>\n', h, re.S)`), not on slide numbers, which shift. To "delete slide N onwards", cut from the end of slide N-1 up to `</main>`; templates live after `</main>` and survive.
- Removing a structural element (such as a coord bar) must also cover `<template>` blanks and saved-slide templates. Grep for leftovers afterwards.
- Bump `data-version` on every file edit. Stale IndexedDB snapshots then fall back to the file, and the user's own in-page edits stay recoverable with Shift+L.
- The execute_code kernel can reset between calls. Redefine path variables (`R`, `D`) at the top of every snippet instead of relying on earlier state.

## Slide patterns (case-study decks)
- **A → B → C flow with arrows** (people or steps → result): use a 5-column grid, `[visual fixed px][1fr arrow][visual fixed px][1fr arrow][visual fixed px]`. Headers go in row 1 and span visual+arrow (`grid-column:1/3`). Visuals go in row 2. That makes the arrows the same length and they touch both visuals. With equal 1fr columns plus gap columns, the arrows float unevenly because the visuals are narrower than their columns.
- **Arrow look**: a dashed 3px rail at about 0.22 opacity plus an SVG chevron with round caps. In the active state, recolour it to the accent, run the dashes with a `background-position` animation, and send a glowing dot along it. Toggle a static version with a class (`.on`), not a `data-on` attribute, because the ⌘S clean/bake step strips runtime attributes. Centre the arrows on the visuals with `padding-top`, measured and not guessed (see Verify).
- **Escalation flow** (before due → missed → still unpaid): the same 5-column grid as above, with cropped status strips stacked on white cards in the first two columns and a phone showing the blocking sheet in the last. Under the grid goes a row of editable chips for channels the source has no screens for.
- **Urgency ladder** (calm → alert states of one component): 5 columns, each with a 5-pip meter (the last one red), a serif level name, the card render and a one-line note. A CSS spotlight keyframe with `animation-delay: calc(var(--i)*2s)` walks across the cards.
- **Structured vs open-ended**: two panels, light and dark, each with 3 renders that grow from 1 to 3 rows. Cap the image height and fade the bottom with `mask-image:linear-gradient(#000 80%,transparent)`.
- **Impact / KPI magnitude**: a saturated card colour with light text, laid out as a `520px | 1fr` grid.
  - Left side: a meta line (e.g. "Impact · at 20% rollout"), then a drawn SVG up-arrow (thick round stroke in a pastel, gentle bob after drawing) beside a 300px display-serif count-up number, then a 44px serif label.
  - Right side: a 3×2 grid of off-white cards. Each card has a circular arrow badge (green when the change is good, whether ↑ or ↓), a 72px count-up number, a short label, and old vs new bars on a shared max that grow in. Use paired thin bars for multi-bucket metrics, and small coloured labels for mixed results (green up, red down).
  - Make the last cell an outlined "trade-off" card for the metric that got worse.
  - Each big number must be exactly what its label claims. If it is one bucket of several, say which in the label.
- **Product index beside a 3D phone**: a `see-through` slide with the `phone` scene on the right and, on the left, a display-l title, a one-line positioning sentence, and a hairline-separated list. Each row has a mono number, a serif category, then the bold product name · a few words from its own tile.
- `mt-auto` stops pushing once content overflows. On dense slides use an explicit `margin-top` and size image `max-height` to the measured free space.

## Verify
**Measure the geometry** after every layout change, even when screenshots work. In `page.evaluate`, take `k = frame.height/1024` and map every key element into card coordinates: `(rect.left-frame.left)/k`. Then assert:
- the bottom edge stays at or below about 932,
- the title line count is right (height about 83 means one line),
- headings and visuals don't overlap,
- arrow centres match the visual centres,
- every `img.naturalWidth > 0`,
- elements still mid-`rise` read lower than they will settle, so wait for the longest `data-d` plus the duration before asserting bottoms.
This catches overflow and misalignment that a downscaled screenshot hides. Navigate with `window.deck.go(i)`: `i` is 0-based over the content slides, and changing only the URL hash on an already-open page doesn't move the deck. To check a count-up, sample the `[data-count]` text about 0.9 s after entry (it should read mid-count) and again after about 3.5 s (it should be back to the final text).

**Seeing a 3D scene:** grab the WebGL canvas inside a frame callback: `page.evaluate(() => new Promise(r => requestAnimationFrame(() => r(document.querySelector('canvas').toDataURL('image/jpeg', .85)))))`. Write the base64 to a file and vision-check it for framing and clipping. This works even when a full-page screenshot is slow. To collect script errors, install `addEventListener('error', …)` into a `window.__errs` array from `page.evaluate`, then read it back later.

Open the **file://** URL (that is how the user opens it). Checking only on localhost hides the module and texture failures above. Assert that `window.deck`, `window.THREE` and the `LP_TEX` count all exist, and that 3D phone screens are not black.
ego-browser: `goto()` first, then `Emulation.setDeviceMetricsOverride` 1600×900 (cdp before the first goto errors), and reuse page `p1` of a new task space, clear the deck's IndexedDB, `deck.go(i)` + step through all builds per slide, screenshot each, tile with `ffmpeg -pattern_type glob -i 's*.png' -vf "scale=640:-1,tile=4x5"` and vision-check the sheet. Also test: type into a heading, → must not navigate, reload restores the edit; then clear the test edit.
