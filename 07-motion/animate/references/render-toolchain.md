# Render Toolchain — motion that ships as a file or a canvas

For motion whose deliverable is a **file** (MP4, GIF, Lottie JSON) or a **canvas scene someone watches** rather than an interface they touch. The rest of this skill is the opposite case: a state change inside a live UI, where interaction speed and interruption matter more than frame fidelity. Don't apply UI-motion rules (300 ms budgets, springs for gestures, `ease-out` on entrances) to a 40-second film, and don't reach for a render framework to animate a dropdown.

Verified 13 December 2026 against the GitHub API and npm/PyPI registries; versions re-checked and every library **executed** on 16 December 2026. Numbers are counts and versions, not opinions. **For the exact deterministic call per library, and working pages, read [library-recipes.md](library-recipes.md) and `templates/frame-adapters/`.**

## 1. Route by output, not by library fashion

| Output | Tool | Why that one |
| --- | --- | --- |
| **A video or GIF from a page you can already draw** (the default) | HTML/Canvas + one pure `__frame(t)` + `scripts/render-frames.mjs` + ffmpeg | No licence, no framework, no build. You get the whole web platform. Measured: 71 ms/frame at 1080², 140 ms/frame at 2160² |
| Video with audio, data-driven, batch, or React components reused | **Remotion** 4.0.550 | React → frames, `<Audio>`, `<Series>`, and a render CLI that does the encoding. Read the licence first (§3) |
| A code-driven scene with a scrubber and live editing | **Motion Canvas** 3.17.2 | `@motion-canvas/2d` generator functions plus a real timeline UI. Best for diagram/vector explainers, not for DOM. No render CLI: headless via `scripts/motion-canvas-render.mjs` |
| Maths, algorithms, "explain the shape of this" | **Manim** 0.22.1 (Python) | Purpose-built `Scene`/`Transform` vocabulary. Overkill for anything without equations |
| One HTML file, vanilla, timeline + stagger + scroll, no bundler | **anime.js** 5.0.1 | 75.9k stars, one `<script>`, WAAPI under the hood, timeline/stagger/scroll/spring, Three.js adapter. The cheapest library lane |
| A designer hands you After Effects JSON | **lottie-web** 5.13.0 | The only correct answer for AE handoff. Don't hand-author Lottie |
| 2D vector/canvas drawing API you animate yourself | **two.js** 0.8.26 | Renderer-agnostic (SVG/Canvas/WebGL), tiny. Use anime.js or Motion as the clock |
| An interactive canvas app (editor, whiteboard, drag handles) | **Konva** 10.14.0 | Scene graph + hit testing + transformers. Not a render pipeline — no frame export |
| 3D | **Blender** (GPL) | Headless `blender -b scene.blend -a` is legitimate for 3D. Never for 2D that HTML could do |
| 3D scenes declared as HTML custom elements (`<lume-box>`) | **Lume** 0.3.0-alpha | Alpha with a drifting dep tree. Run the bundle check in library-recipes first; if it fails, use Three.js directly (`threejs` skill) |
| Frame-level keyframe maths only | **shifty** 3.0.9 (`interpolate()` is pure, so it's seekable), **ola** 1.2.2 (wall-clock, live-only) | Numeric interpolators. Adopt only when something else already owns the clock |
| GIF specifically, in JS | **gifenc** 1.0.3 | 545 stars, an encoder, not an engine. Measured 524 KB against ffmpeg's 23 KB for the same 36 frames. Browser-side export only |

## 2. The default path, end to end (verified)

```bash
# 1. a page whose animation is a pure function of t:
#      window.__frame = (t) => {...};   window.__ready = true;
# 2. frames (uses the installed Chrome via playwright-core — no 150 MB download)
npm i playwright-core
node scripts/render-frames.mjs film.html --out frames --fps 30 --dur 4 --w 1080 --h 1080 --scale 2
# 3. encode
ffmpeg -framerate 30 -i frames/f_%04d.png -c:v libx264 -pix_fmt yuv420p -crf 18 -movflags +faststart film.mp4
ffmpeg -framerate 30 -i frames/f_%04d.png -vf "scale=540:-1:flags=lanczos,split[a][b];[a]palettegen=stats_mode=diff[p];[b][p]paletteuse=dither=sierra2_4a" film.gif
```

A 4 s, 30 fps, 1080² film measured end to end: 120 frames in 8.5 s, encode under a second, 35 KB h264 and a 147 KB GIF at 540². A one-minute 60 fps film is 3600 frames — about 4.5 min at 1080² and 9 min at 2×, so background it and never re-render what didn't change.

**Why `playwright-core`, not `playwright`:** it ships no browsers and launches the Chrome already on the machine (`executablePath`). Same API, no 150 MB download, no Chromium version drift against the user's own browser.

## 3. Licence traps, in the order they bite

- **Remotion is not open source for a company.** Free for individuals and teams of **up to 3 people**; beyond that it is $25/mo per creator seat, or $0.01 per render for automation products with a $100/mo minimum. A four-person startup using it "because open source" is unlicensed. Check headcount before recommending it.
- **Blender is GPL-2.0-or-later.** Fine for output; it constrains distributing derived binaries, not the video you render.
- **Konva and Remotion report `NOASSERTION` to the GitHub API** while package metadata says MIT / custom. Trust the package metadata and the licence page, not the API badge.
- **CreateJS/TweenJS is legacy.** Last commit December 2023, npm stuck at `2.0.0-beta.4`, superseded on every axis by Motion, GSAP and anime.js. Lists still recommending it are reciting 2015.
- **lottie-web last shipped September 2025** and only earns its place when a designer's AE file arrives. Starting fresh on that format, use DotLottie (`@lottiefiles/dotlottie-web` 0.84.0).

## 4. Frame determinism — the rule everything else depends on

**Every frame is a pure function of one number.** A frame drawn from a wall clock, a `rAF` counter, a CSS transition or a CSS animation is a different picture on every run, drifts against the audio, and can't be re-rendered in part.

- `window.__frame(t)` sets the entire scene from `t` seconds. No `Date.now()`, no `performance.now()`, no `rAF`, no CSS `animation`, no `transition`.
- **`__frame` returns nothing — write braces.** `t => tl.seek(t*1000)` returns anime.js's timeline, a *thenable*; `page.evaluate` then awaits an animation that never finishes and the render hangs silently. Motion/GSAP controls are thenables too. (`render-frames.mjs` now discards the return value; other harnesses won't.)
- Screenshot at `t = f / fps`, never "wait 100 ms then grab".
- **Await fonts before the first frame** (`await document.fonts.ready`, then `__ready = true`), or the opening frames render in the fallback face and the type changes mid-shot.
- Fix viewport and `deviceScaleFactor` per render. A layout measured in one shape is wrong in every other.
- The last frame is `(n-1)/fps`, so 4 s at 30 fps ends on 3.967 s. Add a frame if a beat must land on 4.0 s; don't stretch the duration.
- Capturing **audio-driven** scenes: derive `t` from the voice's word timings, and keep one clock for picture and sound (the `html-explainer-video` skill is that pattern at full length).

## 5. Encoding numbers that hold

| need | setting |
| --- | --- |
| Web / social MP4 | `libx264 -pix_fmt yuv420p -crf 18 -movflags +faststart` |
| Alpha (overlay, lower third) | ProRes 4444 (`prores_ks -profile:v 4444 -pix_fmt yuva444p10le`), or VP9 WebM with `-pix_fmt yuva420p` |
| GIF | palettegen `stats_mode=diff` + paletteuse `dither=sierra2_4a`, half resolution, ≤25 fps |
| Look before encoding | `-vf "fps=1,scale=320:-1,tile=6x3" -frames:v 1 sheet.jpg` |
| Voice present | −14 LUFS integrated, true peak under −1 dBTP (`loudnorm`) |
| Retina | render at `--scale 2`; 2160² costs 2× the time of 1080² (140 vs 71 ms/frame) |

## 6. What each tool is genuinely for

**Remotion** — when the film is a React app: real components, props per data row, `<Audio>`, `<Series>` sequences, and `npx remotion render` doing capture and encode for you. The right tool for templated video at scale (100 personalised clips). Wrong for a one-off 6 s sting: a licence question, node_modules and a build step for a hundred lines of canvas.

**Motion Canvas** — a `make()` generator (`yield* text().opacity(1, 0.6)`) is the most readable way to express a narrated vector explainer, and its editor scrubs the timeline. It draws into its own 2D scene graph, not the DOM, so your product's actual UI can't be reused inside it. Cadence has slowed (last commit July 2026) but 3.17 is stable.

**Manim** — `Scene.construct()` with `Create`, `Transform`, `Axes`, `MathTex`, and native LaTeX rendering, which nothing else here does. Its aesthetics are unmistakably lecture-hall; that's a strength only when that's the brief.

**anime.js v5** — the strongest *library* choice for a single HTML file: `animate()`, `createTimeline()`, `stagger()`, `onScroll()`, spring easings, WAAPI where it can, plus a Three.js adapter. Use it when you want a timeline abstraction over DOM/SVG without React. Note v5 is a rewrite: v2 tutorials and Stack Overflow answers don't apply.

**Motion (`motion` 15.0.3)** — the default for React UI, and it does drive WAAPI, but for a *file* it still leaves capture to you. If you're capturing frames yourself, prefer the plain `__frame(t)` shape and skip the dependency.

**Konva / two.js** — drawing layers, not clocks or exporters. Konva gives hit testing, groups, transformers and filters for editors; two.js gives a clean SVG/Canvas/WebGL scene description. Pair either with anime.js and capture with the frame loop above.

**Blender** — the only 3D tool here, and headless rendering is scriptable (`blender -b file.blend -o //frames/#### -F PNG -a`). Minutes per frame makes agent iteration painful; for 2D expressible in CSS/Canvas it's wrong by an order of magnitude.

## 6b. If Remotion is chosen — install its official agent skills first

`remotion-dev/skills` (9.2k stars, tracks Remotion 4.0.549, **no licence file** — the skills are guidance, Remotion's own licence still applies) is the #1 item in lists like the Dec 2026 "animation repos for AI agents" one. It is *not* the engine; it is a router skill (`remotion-best-practices`) over create / markup / captions / maps / multimedia / render / saas / studio / license / upgrade. Install inside the project, don't vendor it into `~/.hermes/skills`:

```bash
npx remotion skills add          # inside a Remotion project
npx skills add remotion-dev/skills   # otherwise
```

Rules worth knowing even without it (verified from the repo, 13 Dec 2026):

- **Drive everything from `useCurrentFrame()` + `interpolate()`.** CSS `transition`/`animation` and Tailwind `animate-*` classes don't render — same determinism rule as §4.
- **`fps` comes from `useVideoConfig()`**; write timing as `from={2 * fps}`, never raw frame numbers, so a frame-rate change doesn't break it.
- **Always clamp:** `extrapolateLeft/Right: "clamp"`, or values overshoot outside the range.
- **Curves:** `Easing.bezier(...)` / `Easing.spring({damping: 200})`; for `scale` pass `output: "perceptual-scale"`.
- **Use the individual `scale` / `translate` / `rotate` CSS properties, inline**, not a `transform` template string — Studio can edit inline keyframes.
- **Keep `useCurrentFrame()` in the smallest component** that needs it; subscribing a whole scene re-renders everything per frame. Exception: audio visualisers — pass `frame` down from the parent, or offset `<Sequence>`s desync the bars.
- Assets in `public/` via `staticFile()`; media via `<Video>`/`<Audio>` from `@remotion/media`, images via `<CanvasImage>`, GIF/APNG via `<AnimatedImage>`. `<Sequence layout="none">` inside `<ThreeCanvas>`.
- **Agent etiquette:** open `npx remotion studio` for preview; **only render when the user explicitly asks** ("export", "give me the MP4"); don't overwrite edits the user made between turns.

## 7. Traps

- **Don't animate `width`/`height`/`top`/`left` in a captured DOM scene.** Layout work makes each frame slower to capture. It can't cause stutter, since playback timing comes from the frame number, but `transform` renders faster and avoids whole-pixel text jumps.
- **Don't capture at 1× and upscale.** An upscaled 1080→2160 encode is soft everywhere type is thin.
- **Don't mix CSS animations into a scene you screenshot.** They run away from `t`, and which frame you get depends on machine speed.
- **Don't ship a GIF when MP4 will do.** The 4 s 1080² test film was 35 KB as h264 versus 147 KB as a half-size GIF, with 256 colours and no audio.
- **Don't run a 3600-frame render in the foreground.** Background it, check the contact sheet, then assemble.
- **If a render prints no `frame 0` line, bisect the harness; don't re-run it blind.** Wrap goto → `__ready` wait → `evaluate(__frame)` → `screenshot` each in `Promise.race` with a ~4 s timeout and log which step stalls. A stalled `evaluate` means `__frame` returned a thenable (§4). Timed-out runs can leave a headless Chrome behind. Close the one your run started, by its process ID; a pattern kill also takes down other Playwright sessions.
- **Never read an animated value back in the same `evaluate` that set it** when the library batches to its own frame loop (Motion). Check the screenshot, or read back in a later call.
- **Don't recommend a repo from a list without checking it's alive and licensed.** In the December 2026 list that prompted this file, TweenJS (2023) and gifenc (2024) are stale, Lume doesn't even install cleanly, Remotion needs a paid licence past 3 people, and item #1 was an agent-skills repo rather than a library — yet the list called all fourteen "open-source animation repos".
