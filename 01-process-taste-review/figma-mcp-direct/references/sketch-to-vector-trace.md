# Hand sketch / photo → vector outline in Figma

Use this when the user photographs a hand-drawn layout (a stage backdrop, a floor plan, a prop sketch) and wants it redrawn as clean outlines on a Figma frame, usually with all handwriting removed.

## Procedure
1. **Read the brief.** Outlines only means: black strokes, no fills, and no text. Treat handwritten words, letters and numerals ("LOGO", a big "1") as text and leave them out, but say what you left out so the user can ask for it back. Leave out annotation arrows and labels ("Balloon splash →") too. A second photo that only shows where the thing goes (a venue shot) is context — don't draw it unless asked.
2. **Get the photo's geometry into numbers.** Use the Hermes venv's PIL, numpy and scipy (`~/.hermes/hermes-agent/venv/bin/python3`).
   - Downscale to half resolution. Ink = locally darker than the background: `bg = grey_dilation(a, 51) → uniform_filter(31)`, then `ink = (bg - a) > 40 & a < 170`.
   - Print an ASCII density map of a crop (around 150 columns, using ` .:-=+*#%@`) with a known pixel-per-cell scale. Read the edges, arch tops and sides off it as coordinates. This works even when image vision is rate-limited.
   - Don't use connected-component bounding boxes or long-row/column scans. The notebook cover, the binding bar and the shadows merge into a single component that covers the whole page.
3. **Write a shape spec** in one coordinate space: `{name: (kind, points)}`, where kind is `poly`, `closed` or `smooth` (Catmull-Rom → cubic Béziers). Add cylinders/pedestals as top ellipse + sides + bottom arc. Name the shapes semantically (`backdrop_rect`, `left_arch_2`, `pedestal_1_top`).
4. **Overlay check (the key step).** Draw the spec in magenta over the photo crop, save it as a PNG and look at it with `vision_analyze`. It shows the image natively. Fix mismatches and render again, until each magenta stroke sits on ink. Things that often go wrong on the first pass:
   - Overlapping arches: the front arch has both sides drawn, but the back arch's side disappears behind it, or shows as a separate slanted inner line. Trace each visible side.
   - Phantom lines added from a guess with no ink under them.
   - Lines that run past where the ink actually stops.
   - Small props on top of pedestals (a box with a diagonal) that got missed.
   Hand-drawn lines that are nearly straight should be straight `poly` segments, not a wobbly `smooth` path.
5. **Map to the frame.** Fit the spec's bounding box to roughly 85% of the frame's width and centre it. Write one SVG file (`stroke="#000" stroke-width="4" fill="none"`, round caps and joins).
6. **Import.** In one `use_figma` call:
   - `getNodeByIdAsync(frameId)`, then delete any previous group with the same name, so re-running the script is safe.
   - `figma.createNodeFromSvg(svg)`, name it (e.g. `Stage outline`), `frame.appendChild(node)`, and set `x = y = 0`.
   - Set `fills = []` on the group and on each vector.
   - Return the counts of vectors and TEXT nodes. The TEXT count must be 0.
7. **Verify** with `get_screenshot` of the frame, view it, and only then report. Keep the reply short: what you drew, what you left out, and the frame link.
