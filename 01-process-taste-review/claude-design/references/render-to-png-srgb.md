# Rendering HTML artifacts to PNG (social images, stories)

- Render with ego-browser: `Emulation.setDeviceMetricsOverride` (e.g. 1080x1920, dsf 1), wait `document.fonts.status==='loaded'`, then `Page.captureScreenshot` with clip.
- PITFALL: the capture embeds the Mac display ICC profile; raw pixels look muddy (#DD5414 read as #BA682D). Always `sips --matchTo '/System/Library/ColorSync/Profiles/sRGB Profile.icc' file.png`, then re-save via PIL into a fresh RGB image to strip metadata (always strip metadata on anything posted online).
- `document.fonts.check()` can return false for Google fonts when an unused weight/subset is unloaded — list `document.fonts` statuses instead.
