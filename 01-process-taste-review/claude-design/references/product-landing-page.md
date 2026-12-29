# Product landing page (app download site)

Use for a one-page site whose job is "get this app installed" (e.g. a Play Store app), especially
when the user names reference sites to draw inspiration from.

## Brief rules

- **Inspired, never copied.** Take posture from the references (serif display + calm paper ground,
  before/after demos, one idea per section). Choose *different* visual artifacts and drop their
  signature motifs. Example: when the references use a scrolling transcript/text wave, use none.
  Copying a reference's colour scheme also counts as ripping it off; pick a palette of your own.
- **Brand palette is sacred once approved.** When the user approves a palette, write it to the repo
  (`brand/PALETTE.md`: core tokens, the signature gradient, glow recipes, type) and use it for
  every later visual for that product (site, app UI, store assets, Figma).
- **No device-model names** on the public site (the test phone stays private), including in demo
  captions.
- **Footer/outbound links open in a new tab** (`target="_blank" rel="noopener"`).
- **No decorative ornaments** (squiggles, dividers, flourish SVGs over the eyebrow). The user removes them.
- **Logo stays a plain wordmark** in the chosen display font and ink colour. Heavy effects
  (inflated/3D bubble, filters, gradient fills) were rejected. Don't propose them again.
- **Text over glows needs real contrast.** Coloured text on a coloured glow fails; put eyebrows
  in ink on a frosted white pill (`rgba(255,255,255,.78)` + blur + soft shadow).
- **Primary CTA = official store badge + a QR code to the same listing**, in the hero and again in
  a closing CTA block. Hide the QR on narrow screens and keep a compact "Get the app" pill in the nav.
  - Badge and QR must read as one proportional unit: put them in a single card (left: label,
    badge ~60px tall, fine print; right: QR panel). Mismatched heights look "odd".
  - QR at least ~130px on desktop. Smaller ones get flagged as too small.
  - Badge: Google's official PNG
    (`play.google.com/intl/en_us/badges/static/images/badges/en_badge_web_generic.png`). Trim
    its transparent padding once with PIL (`im.crop(im.getchannel('A').point(lambda a:255 if a>40
    else 0).getbbox())`) instead of negative margins, so it sizes exactly like its neighbours.
  - QR: generate it locally as SVG, e.g. `segno.make(url, error='m').save('qr.svg', scale=8,
    border=0, dark='<ink>', light=None)` in a scratch venv. Don't use a third-party QR API.
- **India-modern** (when asked): use motifs as structure, not stickers. Examples: a kolam
  dot-lattice shader, a bindu, Indic-script typography, ₹0, a local place name. Avoid violet tech
  hues and truck-art cliché.
- **Multilingual display:** show real scripts in Noto families (Devanagari, Oriya, Bengali, Tamil,
  Telugu, Kannada, Malayalam, Gujarati, Gurmukhi). Keep each script
  conservative and correct; have a native reader check it. Tag support honestly ("Today" vs "Coming") after checking the app
  code.
- **Show the product working:** a looping real screen recording inside a realistic Android frame
  beats static screenshots (recording recipe: `android-phone-adb` → `references/screen-recording-demo.md`).
- **No behind-the-scenes captions.** Never caption how a demo was made ("real screen recording",
  "2× speed", "pauses trimmed", model/engine name, test device). Product claims are fine; production
  notes read as over-sharing and get angrily removed.
- **Hero layout the user settled on:** copy (eyebrow, headline, lede, download card) left-aligned in the
  left column, the looping demo phone in the right column; demo video sped up 2× (`setpts=0.5*PTS`)
  so the loop is ~10 s. Below it, product sections use static phone mocks (keyboard + voice mode).
- **Website source never goes in the app's GitHub repo.** Keep it in `web/` locally but exclude it
  via `.git/info/exclude` (not `.gitignore`, which would mention it publicly). The VPS copy is the
  deploy target. If it was committed but not pushed, strip it with
  `git filter-branch --prune-empty --index-filter 'git rm -r -q --cached --ignore-unmatch web' origin/main..HEAD`
  after `git branch backup HEAD` — the rewrite deletes the now-untracked files from the worktree,
  so restore them with `git archive backup web | tar -x`, diff against the live copy, then delete
  the backup branch and `refs/original` so a push-all can't leak them.
- Small edits: deploy straight to the live site (`rsync -az --delete --exclude '_*' web/ vps:…/site/`)
  and report the URL.
- **Big structural redesigns ("show me a possible implementation") ship as a preview, not live:**
  write `web/preview.html` beside `index.html` (same assets), deploy it, and copy the live
  `index.html` to a backup **outside the docroot** (e.g. `…/app-download/backups/index.prev.html`,
  plus a local private copy) — a backup left in `site/` is publicly served. Promote = copy preview
  over index and delete `preview.html`; rollback = copy the backup back. Give them both URLs and the
  two one-word options (ship / drop).
- **Extra pages at clean paths** (`/global`, `/privacy`): ship `web/<name>.html` and give the
  nginx container a mounted `default.conf` with `try_files $uri $uri.html $uri/ =404;` and
  `absolute_redirect off;` (back up `docker-compose.yml` first, add the `./default.conf:/etc/nginx/conf.d/default.conf:ro`
  volume, `docker compose up -d`, `nginx -t`). Use root-absolute asset paths (`/img/…`) in those
  pages. Verify `/`, `/<name>`, an asset and a bogus path (404) with curl.

## Motion: "make the colours move / give it pop"

The user wants a living page, not a static one. These work together without looking busy:

- Hero glow as 3–4 absolutely positioned radial-gradient blobs inside a `filter:blur(56px)`
  container, each drifting with its own `alternate` keyframe (13–21 s). Size them
  `max(40vw, 320px)` so they stay visible on phones.
- One headline line in gradient text: `background-clip:text`, `background-size:300%`, animate
  `background-position` (~9 s linear).
- Big gradient cards: `background-size:180%` with drifting `background-position`, plus a blurred
  radial highlight that roams. Don't use a rotating conic sheen, which draws a hard wedge.
- Colour crossfades via a `::before` with the alternate gradient animating `opacity`.
- Small accents: pulsing kicker dots, card glows that drift, springy scroll reveals
  (`cubic-bezier(.18,1.35,.4,1)` + slight scale), hover lift, and a CTA pill whose gradient sweeps
  on hover.
- List every animated selector in the `prefers-reduced-motion` block.

## Living set pieces that landed

- **Voice → text card** (replaces a static rotating word): a 2D `<canvas>` over the shader. 4–5
  lanes; on the left a speech-like waveform per lane (sum of sines × moving abs-sine envelope,
  tapered to flat at a vertical seam ~44% across, faint idle ripple when silent); at the seam a
  soft glowing band and a riding dot; on the right the lane's phrase is revealed by a moving clip
  rect with a glowing caret, small uppercase language label beneath, hold, fade, next language.
  Lanes are phase-offset so 2–3 speak at once. Same message across ~12 Indic languages + Hinglish.
  Canvas `fillText` shapes Indic scripts fine; shrink the font to fit long phrases; pause off-screen.
- **Pulsing stat orb:** 6 s `ease-in-out` breathe — `scale(1)→1.04` plus a widening rani glow
  `box-shadow`, and a `::before` radial core whose opacity/scale rise in sync. Stack it with the
  orb's existing colour drift as a second animation.
- **Cinematic scroll hero** (Superwhisper-style, built as a preview): `.cine{height:330vh}` with a
  sticky 100vh pin; the full-bleed palette sky card shrinks to an inset rounded card (inset/radius
  driven by a JS-set `--a`), the centred copy + side elements (voice rings left, tilted phone mock
  right) fade/slide out (`--b`), then "Hold. Speak. Let go." + the demo phone rise in (`--c`). One
  rAF scroll handler maps progress p with eased windows `--a:p/.32`, `--b:p/.26`, `--c:(p-.18)/.28`
  — overlapping windows matter; a gap leaves an empty card. White text on the sky; keep the
  download card white. Disable copy pointer-events once faded. Mobile: hide side phone + QR, stack
  demo vertically. The sticky pin must use `overflow-x:clip; overflow-y:visible` (not
  `overflow:hidden`, which slices the card shadow at the pin's bottom), leave ≥5vh bottom inset
  for the shadow, and cap the demo phone at `width:min(300px,(100vh - 200px)*.44)` so it never
  slides under the fixed nav on laptop-height screens.
- **Alternate positioning page** (e.g. a privacy-first `/global` page for a non-India audience):
  a different posture from the home page but the same palette and fonts — dark `night` ground with
  teal/rani glows, no Indic scripts. Structure that landed: hero headline + store/QR card beside
  an SVG "sealed phone" (equaliser bars + a self-typing transcript inside; dashed lines to
  "Cloud servers / Analytics / Crash reports / Ad networks" nodes, each cut by a rani ✕, with
  SMIL `animateMotion` packets that fade before the cut); then one numbered card per promise, each
  with a *proof visual* (airplane-mode panel still transcribing, masked key field + checklist,
  zero-count tiles); a two-column "follow your voice" path comparison (generic competitor, never
  named); an open-source "verify it yourself" CTA. Alternate ivory sections with rounded joins
  into the dark ones.
- **Privacy claims must match the code.** Before writing "no cloud / no analytics / keys stay
  local", grep the manifest and sources: `INTERNET` uses (model download host, optional BYO-key
  engines), analytics/crash SDKs, `allowBackup`. Phrase absolutes so the open-source code can't
  disprove them ("no servers of its own", "bring your own key, sent only to that provider"), and
  object once in the reply when the user's wording overclaims, then comply with the safe phrasing.

## Realistic Android device frame (CSS)

Use an aluminium frame (multi-stop grey linear gradient plus an inset highlight), a ~6px black
bezel, rounded glass (`overflow:hidden`) and a centred punch-hole camera in a CSS status bar
(time, signal, wifi and battery as inline SVG). Add side keys as 4px pills on the right edge and
a faint diagonal glass reflection (`::after`). Put
`<video autoplay muted loop playsinline poster>` with an MP4 source and a GIF `<img>` fallback
inside, cropped so the phone's real status bar and browser URL bar are gone. Static mocks use the
same frame (smaller `.device.sm` variant) with a screencap cropped the same way (below Chrome's URL
bar) and the CSS status bar on top; hide the status-bar clock/icons under ~600px or they collide
with the punch-hole. Recapture mocks after any app colour change — old-accent shots break the
palette rule.

## Shader hero recipe (no three.js needed)

A single full-screen triangle + fragment shader on a `<canvas>` behind the hero, with a
left-to-right paper gradient over it for text legibility:

- Kolam field: Truchet quarter-arcs per cell (`min(|len(g)-.5|, |len(g-1)-.5|)`), with orientation
  from `hash(abs(id+.5))` for mandala symmetry around the centre and dots (pulli) at cell centres.
  Rotate 45° so it reads as a diamond lattice.
- Ripples: `sin(d*26 - t*2.6)` times `exp(-d*2.1)` reveal the lines near the centre. Pointer
  movement raises an `energy` uniform.
- Pass the focal point as a uniform computed from a DOM element's rect, so the shader centre stays
  locked to the HTML element on top of it at every breakpoint.
- Never name a GLSL variable `dot`, `length`, etc.; it shadows the built-in and the shader fails to
  compile, leaving a blank canvas.
- Cap DPR at about 1.75, pause when off-screen (IntersectionObserver), render a still under
  `prefers-reduced-motion`, and provide a CSS fallback when WebGL is missing.

## Shadows and clipping

- Card shadows should be neutral ink and bottom-weighted:
  `0 10px 18px -12px rgba(ink,.18), 0 34px 56px -30px rgba(ink,.30)`. A tinted, widely spread
  shadow reads as a halo ring around the card.
- A parent section with `overflow:hidden` cuts the shadow off in a hard line. Use
  `overflow-x:clip` on hero/sections that only need horizontal clipping.

## Verify (in addition to the main workflow)

- `100svh` heroes and scroll-reveal classes (`opacity:0` until intersecting) make tall headless
  screenshots show only the hero, or empty sections. Screenshot a throwaway copy with the reveal
  disabled (`sed` into `_test.html`, deploy with `rsync --exclude '_*'`), or scroll a real browser.
- Screenshot `clip` rectangles are in page coordinates. After `scrollTo`, a clip at y=0 shows the
  top of the document, not the fixed nav. Take a full-viewport shot and crop it instead.
- `1fr` grid tracks overflow on long unbreakable words. Use `repeat(n, minmax(0,1fr))` +
  `overflow-wrap:anywhere`, fix any element that is still too wide, and assert `scrollWidth === innerWidth` at
  390 px in a real browser (ego-lite + `Emulation.setDeviceMetricsOverride`).
- Chrome rendering traps with SVG-filtered elements: a child with an SVG `filter` inside a parent
  with `backdrop-filter` can blur out or vanish, so put the parent's backdrop on a `::before`
  layer. An infinite CSS transform animation on a filtered SVG can also stop painting, so keep
  transform animations one-shot and animate the gradient (SMIL) for idle motion.
- After deploy, `curl` every asset URL for 200, and confirm the store link and QR target are the
  same URL. Say so if the listing isn't public yet.
