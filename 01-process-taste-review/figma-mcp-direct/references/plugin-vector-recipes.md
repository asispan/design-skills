# Vector, gradient, text and image recipes for `use_figma` and dev plugins

## vectorPaths: coordinate space and syntax
- Figma normalises assigned `vectorPaths` to the node's own origin. Absolute design coordinates baked into the path are shifted again by `node.x/y`, so everything lands doubled or offset. Fix: translate the path so its bbox min is (0,0), then set `node.x = minx; node.y = miny`.
- Figma's path parser accepts only explicit absolute `M L C Q Z`. It rejects `H`/`V` and implicit lineto pairs after `M` ("Failed to convert path to network, invalid commands data"). fontTools' `SVGPathPen` and many SVG sources emit both, so rewrite them while tracking the current pen point (H/V need the current y/x).
- Validate before sending: every command's argument count must be a multiple of its arity (M/L 2, C 6, Q 4, Z 0), and each contour must start with M and end with Z.
- Author reusable unit shapes at about 100 px, then `node.rescale(L/100)`. At 1 px scale, 1-decimal coordinate formatting destroys the curves.
- Rotate about a base point with `relativeTransform`. For a petal whose base is the bottom-centre of its bbox, with base local point `(w/2, h)`: `[[c,-s, cx-(c·w/2 - s·h)], [s,c, cy-(s·w/2 + c·h)]]`.
- Check placement with `absoluteBoundingBox` relative to the frame, not `x/y`. Nested frames and normalised paths make `x/y` misleading.
- `clone()` + `rescale()` of library glyph frames gives sizes and offsets that drift (the rotation is baked in). For exact ornament rows, draw the glyphs from code.

## Linear gradient along an arbitrary axis
In normalised node space, map gradient space so that A→(0,0.5) and B→(1,0.5):
```js
function grad(A, B, ca, cb) { const dx=B[0]-A[0], dy=B[1]-A[1];
  const M=[[dx,-dy,A[0]+0.5*dy],[dy,dx,A[1]-0.5*dx]], det=M[0][0]*M[1][1]-M[0][1]*M[1][0];
  const inv=[[M[1][1]/det,-M[0][1]/det,0],[-M[1][0]/det,M[0][0]/det,0]];
  inv[0][2]=-(inv[0][0]*M[0][2]+inv[0][1]*M[1][2]); inv[1][2]=-(inv[1][0]*M[0][2]+inv[1][1]*M[1][2]);
  return {type:'GRADIENT_LINEAR', gradientTransform:inv, gradientStops:[{position:0,color:{...rgb(ca),a:1}},{position:1,color:{...rgb(cb),a:1}}]}; }
```
For a petal: set the fill before rotating, with `grad([0.5,1],[0.5,0], deep, light)` (deep at the base, light at the crown). The gradient rotates with the node.

## Live text placed by its ink, not its line box
A text box's top is the line box, not the glyph top. To match a layout measured in glyph terms, or an old outlined layer's bbox:
```js
function placeInk(t, frame, x, y) { const rb=t.absoluteRenderBounds, fb=frame.absoluteTransform;
  t.x += x-(rb.x-fb[0][2]); t.y += y-(rb.y-fb[1][2]); }
```
Stack blocks by `absoluteRenderBounds` bottoms plus fixed gaps. Use `setRangeFills` / `setRangeFontSize` / `setRangeLineHeight` for multi-colour or label/name pairs in a single node. Measure fit widths beforehand with uharfbuzz + fontTools against the same font files.

## Images inside a dev plugin
Inline the JPEG as base64 in `code.js` (1–2 MB is fine). Then:
`figma.createImage(figma.base64Decode(B64))` → `{type:'IMAGE', imageHash, scaleMode:'FILL'}`.
Keep the long side ≤ 4096 px, and strip EXIF with PIL (re-save the pixel data only).

## Local preview of vector art
Emit the same path data into an SVG (gradients via `linearGradient gradientUnits="userSpaceOnUse"`), then run `Google Chrome --headless=new --screenshot=out.png --window-size=W,H file://…svg` and critique the PNG before any Figma write.
