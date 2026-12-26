# Library Recipes — the 14 "animation repos for AI agents", made usable

Companion to `render-toolchain.md` (which says *which* tool). This file says *how*: the exact call that makes each library deterministic for capture, the live-UI shape, and the traps found by actually running them.

**Verified 16 Dec 2026** on macOS / Chrome 159 / Node 26, by rendering a probe of each through `scripts/render-frames.mjs` and checking contact sheets. Two renders of the same anime.js page were byte-identical PNGs (md5 match), so the frame bridge is deterministic. Working pages for six libraries live in `templates/frame-adapters/` (pinned jsDelivr CDN, `file://`-safe). Copy one instead of starting from a blank file.

| # | Repo | Version | Status on 16 Dec 2026 |
| --- | --- | --- | --- |
| 1 | remotion-dev/skills | tracks remotion 4.0.550 | Agent skills, not an engine. See render-toolchain §6b |
| 2 | motion-canvas/motion-canvas | 3.17.2 | ✅ rendered headless (85 frames) via `scripts/motion-canvas-render.mjs` |
| 3 | motiondivision/motion | 15.0.3 | ✅ both seek styles render |
| 4 | franciscop/ola | 1.2.2 | Live-only (wall clock). Can't be seeked |
| 5 | juliangarnier/anime | 5.0.1 | ✅ after fixing the thenable trap below |
| 6 | ManimCommunity/manim | 0.22.1 | ✅ rendered a 480p15 MP4 after a brew install (see below) |
| 7 | jeremyckahn/shifty | 3.0.9 | ✅ `interpolate()` is pure |
| 8 | jonobr1/two.js | 0.8.26 | ✅ |
| 9 | airbnb/lottie-web | 5.13.0 | ✅ `goToAndStop` is frame-exact |
| 10 | CreateJS/TweenJS | 2.0.0-beta.4 | Legacy (last commit Dec 2023). Not tested, not recommended |
| 11 | lume/lume | 0.3.0-alpha.46 | ⚠️ alpha.46 failed to bundle from npm; run the build check first (see below) |
| 12 | mattdesl/gifenc | 1.0.3 | ✅ works, but files come out about 23× bigger than ffmpeg's |
| 13 | konvajs/konva | 10.14.0 | ✅ `Tween.seek` + `layer.draw()` |
| 14 | blender/blender | — | Not installed here. `brew install --cask blender`, then use headless `-b … -a` |

## The bridge rule (applies to every JS library)

```js
window.__frame = (t) => { lib.seekTo(t); };   // braces: return NOTHING
window.__ready = true;                          // after fonts + first draw
```

**Trap found the hard way:** `anime.js` `timeline.seek()` returns the timeline, and v5 animations are **thenables**. A concise arrow `t => tl.seek(t*1000)` hands a promise-like back to `page.evaluate`, which then waits for an animation that never completes while paused, so the render hangs with no output. Motion and GSAP controls are thenables too. `render-frames.mjs` now discards the return value, but write the braces anyway so any other harness is safe.

Library authors' own clocks (`autoplay`, `two.play()`, `Konva.Animation`, `lottie autoplay`) must be **off** for capture. You own the clock.

## Per-library recipes

### anime.js v5 — the best single-file library lane
```html
<script src="https://cdn.jsdelivr.net/npm/animejs@5.0.1/dist/bundles/anime.umd.min.js"></script>
<script>
const { createTimeline, stagger, splitText } = anime;
const tl = createTimeline({ autoplay: false, defaults: { ease: 'outExpo', duration: 1000 } })
  .add('.card', { y: [24, 0], opacity: [0, 1], delay: stagger(60) })
  .add('#hero', { scale: [0.96, 1] }, '<<+=200');      // v5 position syntax
window.__frame = t => { tl.seek(t * 1000); };
</script>
```
- v5 is a rewrite. v3 tutorials (`anime({targets})`, `'-=200'`) are wrong. Use `animate(targets, params)`, `createTimeline`, `'<'`/`'<<'` positions, and `ease: 'outExpo'` (not `easeOutExpo`).
- The UMD bundle exposes more than most people know: `splitText`, `scrambleText`, `createLayout` (FLIP), `createDraggable`, `onScroll`, `svg.morphTo` / `svg.createDrawable` / `createMotionPath`, `createSpring`, and `waapi.animate` (compositor-run). Reach for these before adding a second library.
- Live UI: `onScroll({ target, enter: 'bottom top', sync: true })` as an animation's `autoplay` gives scroll-linked motion with no ScrollTrigger.

### Motion 15 (vanilla `animate`) — two ways to seek
```js
const { animate, transform, cubicBezier } = Motion;
// A) controls: the value lands on Motion's NEXT frame tick
const c = animate(0, 1, { duration: 1, ease: [0.23,1,0.32,1], autoplay: false,
  onUpdate: v => el.style.transform = `translateX(${400*v}px)` });
// B) pure mapping: synchronous, zero clock
const mapX = transform([0, 1], [0, 400], { ease: cubicBezier(0.23,1,0.32,1) });
window.__frame = t => { c.time = t; el2.style.transform = `translateX(${mapX(t)}px)`; };
```
- Measured: **A** renders correctly under `render-frames.mjs`, because each screenshot waits for a frame. Reading the style back **in the same tick** gives the previous value, though. For capture prefer **B**: `transform()` + `cubicBezier()` is Motion's maths with none of its scheduler.
- For a *file*, Motion adds little over a hand-written ease. Its value is live React UI (springs, layout, exit), which is the main SKILL.md lane.

### shifty 3 — pure interpolation
```js
const s = shifty.interpolate({ x: 0, r: 0 }, { x: 400, r: 90 }, progress, 'easeOutQuint');
```
- `interpolate(from, to, position, easing)` is a pure function. It handles numbers inside strings (`'rgb(…)'`, `'10px'`) and per-property easing objects. It's the cleanest primitive when you hand-roll `__frame`.
- `tween()` / `Tweenable` run on their own clock. They're for live UI and resolve as promises (`await tweenable.tween({to})`).

### ola — live only
`const pos = Ola({ x: 0 }); pos.set({ x: 100 }); read pos.x in your loop`. The value eases toward its target on the wall clock, so it **can't be seeked**. Use it for "follow the cursor / smooth a noisy sensor value" in a live page, never in a captured scene. Under 1 KB.

### two.js 0.8 — renderer-agnostic 2D drawing
```js
const two = new Two({ type: Two.Types.svg, width: 600, height: 400, autostart: false }).appendTo(document.body);
const r = two.makeRoundedRectangle(70, 200, 60, 60, 12); r.fill = '#0E8C8C'; r.noStroke();
window.__frame = t => { r.translation.x = 70 + 400 * ease(t); r.rotation = ease(t) * Math.PI/2; two.update(); };
```
- `appendTo(document.body)` in `<head>` throws (`body` is null). Put the script in `<body>`.
- Switch `Two.Types.svg` / `.canvas` / `.webgl` without touching the scene. It can run headless in Node with the `canvas` package (not tested here).

### Konva 10 — interactive canvas apps that can also be captured
```js
const tw = new Konva.Tween({ node: rect, duration: 1, x: 470, rotation: 90, easing: Konva.Easings.StrongEaseOut });
window.__frame = t => { tw.seek(Math.min(t, 1)); layer.draw(); };   // seek in SECONDS
stage.toDataURL({ pixelRatio: 2 });                                // a still without a browser screenshot
```
- Konva's real job is editors: `draggable: true`, `Konva.Transformer` handles, hit-testing, groups, filters. Node backends are available (`konva/canvas-backend`, `skia-backend`).
- Set `offsetX/offsetY` to half the size, or rotation pivots around the top-left corner.

### lottie-web 5.13 — designer AE handoff
```js
const a = lottie.loadAnimation({ container, renderer: 'svg', loop: false, autoplay: false, animationData });
a.addEventListener('DOMLoaded', () => { window.__frame = t => { a.goToAndStop(t * 1000, false); }; window.__ready = true; });
```
- `goToAndStop(value, isFrame)`: `false` means milliseconds. Probe read-back: t=0.25 s → frame 7.50 of 31. It's exact.
- Opened directly over `file://`, `path:` fetches fail, so the template inlines `animationData`. `render-frames.mjs` serves the page from localhost, limited to its own folder (`--root` widens it), so `path:` works there. New work: `@lottiefiles/dotlottie-web` 0.84.0.

### Motion Canvas 3.17 — narrated vector explainers
Scaffold without the interactive `npm init @motion-canvas`:
```
package.json   deps: @motion-canvas/core, @motion-canvas/2d  dev: @motion-canvas/ui, vite-plugin, ffmpeg, vite@^4, typescript
vite.config.ts plugins: [motionCanvas(), ffmpeg()]
src/project.ts makeProject({ scenes: [scene] })  ← import scene from './scenes/x?scene'
src/scenes/x.tsx makeScene2D(function* (view) { view.add(<Rect ref={box} …/>); yield* all(box().x(400, 1, easeOutExpo), box().rotation(90, 1)); })
tsconfig.json  { "extends": "@motion-canvas/2d/tsconfig.project.json", "include": ["src"] }
```
- **With `"type": "module"`, `motionCanvas is not a function`.** The plugins are CJS. Use `const motionCanvas = (mod as any).default ?? mod`, or drop `"type": "module"`.
- **There's no render CLI.** Run `npx vite --port 9000`, then `node scripts/motion-canvas-render.mjs` clicks the editor's Render button headlessly. PNGs land in `output/<project>/`. Pick the FFmpeg exporter in Video Settings to get an MP4 instead. Default is 60 fps.

### Manim 0.22 (Python) — maths
```bash
brew install pkgconf pango                      # pycairo has NO macOS wheels; it builds from source
uv venv -p 3.13 .venv && uv pip install -p .venv manim
env -u PYTHONPATH .venv/bin/manim -ql --disable_caching scene.py Probe   # -qh for 1080p60
```
- **Inside Hermes, `PYTHONPATH` leaks Hermes's own Python 3.14 site-packages**, and numpy fails with `_multiarray_umath … cpython-314`. Always use `env -u PYTHONPATH`.
- `MathTex`/`Tex` need a LaTeX install (MacTeX/BasicTeX); none here. `Text` uses Pango and works.
- Output: `media/videos/<file>/<quality>/<Scene>.mp4`.

### gifenc 1.0.3 — GIF encoding in JS, when ffmpeg isn't available
```js
import gifenc from 'gifenc';                   // Node: it's CJS — named ESM imports THROW
const { GIFEncoder, quantize, applyPalette } = gifenc;
const palette = quantize(midFrameRGBA, 64);     // one shared palette = no colour flicker
const gif = GIFEncoder();
frames.forEach((rgba, i) => gif.writeFrame(applyPalette(rgba, palette), W, H, { palette: i ? undefined : palette, delay: 33, repeat: 0 }));
gif.finish(); writeFileSync('out.gif', gif.bytes());
```
- Measured: 36 frames at 300×200 encoded in 452 ms, but the file was **524 KB against 23 KB from ffmpeg palettegen/paletteuse**. gifenc writes full frames with no inter-frame diff/transparency, and it has no dithering. Use it only in-browser (client-side export button) or where ffmpeg can't run.

### Lume — build-check before adopting
It's alpha, and its dependency tree can drift. Before writing scene code, prove it bundles: `npm i lume three && printf "import * as L from 'lume'; L.defineElements();" > e.js && npx esbuild e.js --bundle --outfile=b.js`. At 0.3.0-alpha.46 this failed because `@lume/element` imported an export (`__isPropSetAtLeastOnce`) that the resolved `classy-solid` didn't have. esm.sh failed too: its rebuild pulled `three` shader `.glsl` sources that 404. If the check fails, don't patch around it. Use Three.js directly (`threejs` skill), or `<model-viewer>` for a single GLB.

## Vetting a library that isn't listed here

Do this before recommending any repo from a list:
1. Check liveness and licence: `gh api repos/OWNER/REPO --jq '[.stargazers_count,.license.spdx_id,.pushed_at,.archived]'`, plus `npm view PKG version`.
2. Write a probe page with `__frame(t)` and `__probe()` (which reads back the animated state). Evaluate at t = 0, 0.25, 1, then **0.25 again**. Coming back to 0.25 catches libraries that can't seek backwards, or that apply the value a tick late.
3. Render it through `render-frames.mjs` and look at a contact sheet (`select='not(mod(n\,6))',tile=6x1`). Only a library that passes all three goes into this file.

### TweenJS — don't
Last commit December 2023; npm is stuck at `2.0.0-beta.4`. Anything it does, anime.js v5 or Motion does better and is maintained.

### Blender — real 3D only
`blender -b scene.blend -o //frames/#### -F PNG -a` (headless). Script scenes with `blender -b -P build.py`. Minutes per frame, so it's for genuine 3D renders, never for 2D that HTML can draw.
