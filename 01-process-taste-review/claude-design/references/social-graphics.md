# Social graphics (Instagram story / post images) as HTML → PNG

For "make an Instagram story/post image for X". Typeset in HTML with real web fonts rather than asking an image model to draw text — image models garble URLs and wordmarks.

## Look defaults (apply from the first draft)
- **Promoting a product / site → use the product's own brand system, modern and neat.** Its palette, its font, its logo, and its signature graphic. Generous whitespace, one hero graphic, one big URL line, one CTA pill. No ornaments, sparkles, frames or textures.
- **"Invert / reverse the colours" means flip the whole canvas**: the brand colour becomes the full background and the foreground (text, logo, graphic) goes white; the CTA becomes a white pill with brand-colour text; secondary accents become a pale tint of the brand colour. It does NOT mean swapping two foreground colours or swapping solid ↔ outline shapes. Make this version directly; don't spend a round on alternative readings.
- Copy comes from the live site (tagline, USPs). No invented stats or speed numbers on the graphic.

## Procedure
1. **Gather the brand source.** Fetch the product's real logo (`/favicon.svg`) and live-page copy; read colours/fonts from the site or its design skill. Only when the brief is a personal/festive post, study the user's own social profile (screenshot the grid, scroll twice, read with vision) and map its motifs to fonts.
2. **Build** one fixed-size HTML file (story 1080×1920, post 1080×1350). Keep text out of the top ~250 px and bottom ~250 px (IG UI), and leave a clear band for a link sticker near the CTA.
3. **Render in ego-browser:** `page.cdp("Emulation.setDeviceMetricsOverride", {width:1080,height:1920,deviceScaleFactor:1,mobile:false})`, goto the `file://` path, wait for `document.fonts.status === "loaded"`, confirm the families via `[...document.fonts].map(f => f.family+' '+f.weight+' '+f.status)` (a `document.fonts.check()` false on an unused weight/subset is harmless), then `Page.captureScreenshot` with an explicit clip, written from base64.
4. **Convert to sRGB:** `sips --matchTo '/System/Library/ColorSync/Profiles/sRGB Profile.icc' out.png` — the capture embeds the Mac display profile, so raw pixels read muddy (a saffron #DD5414 sampled as #BA682D) and phones render it wrong.
5. **Strip metadata** (for anything posted online): re-save pixels only with PIL (`~/.hermes/hermes-agent/venv/bin/python3`), confirm `Image.open(out).info` is empty.
6. **Check with vision** for clipping, crowding and wordmark spacing; sample a few pixels to confirm colours after conversion. Deliver to `~/Desktop/<project>/` with `MEDIA:`, keep earlier versions there, and `finish()` the ego-browser space.

## Pitfalls
- Judge colour only after the sRGB conversion; tuning against the raw capture chases a colour-management artefact.
- A multiply grain overlay dulls saturated grounds; use ≤7% opacity with `soft-light`, or none.
- When deriving a variant by string-replacing the HTML, assert every replacement matched (collect and print the misses) before rendering. A `sed` that matches nothing exits 0, and an `&&` chain then silently skips the re-render while later lines still export the stale PNG.
- Brand marks recoloured to fit a palette: say so in the reply and offer the original colour.
