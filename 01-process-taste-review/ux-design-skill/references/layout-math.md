# Layout Math: ten measurable polish rules

Source: [@jaimintf, "here's the math behind taste"](https://x.com/jaimintf/status/2136486360114659450), ten before/after clips. The rule and before/after lines come from the clips. Code, limits and checks are ours.

Each rule has a number you can measure. Measure the rendered result; don't judge it by eye alone. Helpers with a self-test: `scripts/layout-math.mjs`.

| # | When the screen has | Rule | Measure |
|---|---|---|---|
| 1 | Sidebar, menu, settings list | One column each for icons, labels, counts | 3 alignment lines, not 6 |
| 2 | Smoothed line chart | Curve stays between measured values | Curve max = data max |
| 3 | Nested rounded boxes | Inner radius = outer radius - padding | Corner gap = side gap |
| 4 | Map with a sheet or panel | Fit the route in the uncovered area | Every stop visible |
| 5 | Card row with prices or CTAs | Reserve space for the longest title | One price baseline |
| 6 | Overnight ranges | Cut the day axis where nothing happens | One bar per night |
| 7 | Segmented ring | Shorten arcs for round caps | Visible gap = intended gap |
| 8 | Row of portraits | Same eye height and eye spacing | One eye line |
| 9 | QR code | 4 blank modules on every side | Padding / module = 4 |
| 10 | 360 or spinning object | Rotate about the centre of the base | Base centre never moves |

## 1. Line up the sidebar

Before: avatar, chevrons, row icons, section labels and row labels each had their own x, giving 6 lines. After: 3 lines. Avatar, chevrons and icons share a **centre** line; the workspace name, section labels and row labels share a **left** edge; counts, `+` and compose share the trailing edge. Section headers join the same columns as rows; they get no indent of their own.

```css
.sidebar { display: grid; grid-template-columns: 24px minmax(0,1fr) auto; column-gap: 12px; }
.row { display: grid; grid-column: 1 / -1; grid-template-columns: subgrid; align-items: center; }
.row > :first-child { justify-self: center; }
.row > .trailing { grid-column: 3; justify-self: end; font-variant-numeric: tabular-nums; }
```

Put `.trailing` on the count or action only, never on the label: rows without one must keep their label left-aligned. Size the icon column to the widest leading item. A real tree with nesting still needs indentation; keep one step per level.

## 2. Remove false peaks

Before: readings of 28 at 11:00 and 12:00, but the smoothed curve rose to 32 between them and the callout reported 32 km/h. After: flat at 28. A smoothing spline invents data; a monotone one can't.

- D3 `curveMonotoneX`, Recharts `type="monotone"`, Chart.js `cubicInterpolationMode: 'monotone'`, ECharts `smooth: true, smoothMonotone: 'x'`, Swift Charts `.interpolationMethod(.monotone)`
- Take peak labels and tooltips from the data array, never from the drawn path.
- Use straight segments when precision matters more than softness.

## 3. Keep the border even

Before: 12 px at the sides but 30 px at the corners. After: 12 px all round.

`inner = max(0, outer - padding)`. Diagonal gap = `padding * 1.414 - (outer - inner) * 0.414`.

Equal radii are also wrong: with 12 px padding the corner gap is 17 px. If the corner looks fat, the inner radius is too big. Include border width in the padding. Assumes equal padding on both sides of the corner. More: [Craft, Nested Border Radius](https://craft.gustavofior.com/nested-border-radius).

## 4. Show the whole route

Before: the finish pin sat under the directions sheet. After: the map moved up at the same zoom and both stops showed, with room around the pins.

Pass the covered area as padding, plus about 24-40 px so pins and labels clear the edge:

```js
map.fitBounds(bounds, { top: safeTop + 32, right: 32, bottom: sheetHeight + 32, left: 32 }); // Google
map.fitBounds(bounds, { padding: { top: safeTop + 32, right: 32, bottom: sheetHeight + 32, left: 32 } }); // MapLibre
```

Bounds come from the full route line, not just its two ends. Pan if it already fits at this zoom; zoom out only if it doesn't. Refit when the sheet settles at a new height, unless the user has moved the map. The same idea applies to anything under a sheet, keyboard or sticky bar.

## 5. Line up the prices

Before: names of 1, 2 and 3 lines put prices and Add buttons at 3 heights. After: every name reserves 3 lines, so prices and buttons align. Names stay top-aligned under the image.

```css
/* Web: rows size to the longest name actually present */
.products { display: grid; grid-template-columns: repeat(3, minmax(0,1fr)); column-gap: 12px; }
.product { display: grid; grid-row: span 4; grid-template-rows: subgrid; } /* 4 children: image, name, price, button */
/* Fixed reserve: carousels, native, virtualised lists */
.name { min-height: 3lh; display: -webkit-box; -webkit-box-orient: vertical; -webkit-line-clamp: 3; overflow: hidden; }
```

Subgrid needs the parent grid; inside a flex row each card still sizes itself. Prefer subgrid: a fixed reserve leaves a hole when every name is short. Reserve in lines, not px, so large text still works. Test with the longest real name.

## 6. Keep each night together

Before: a midnight-to-midnight axis split 3 nights into 6 bars. After: noon-to-noon, 3 whole bars, a dashed line at 12 AM and the duration written inside each bar.

Put the cut in the emptiest part of the cycle: noon for sleep, about 4-5 AM for nightlife or late shifts. The same applies to any wrapping scale, e.g. winter seasons or compass bearings around north. Helper: `spanOnAxis(start, end, cut)`; `broken` means the cut is wrong for that row. State which date a row belongs to, because each one now covers two.

## 7. Show each round

Before: 12 round-capped arcs merged into a solid ring. After: 12 separate rounds, 8 lit and 4 dim.

A round cap sticks out half the stroke width past each end. Trim half the stroke width off each end: `arc length = slot - gap - stroke`. Helper: `ringSegments({ n, r, stroke, gap })`. The same goes for round-capped dashes and segmented progress bars.

Segment only when each piece is a real unit (a round, a step). Continuous progress stays one track and one arc. If the arc length nears 0, use fewer segments, a thinner stroke or butt caps.

## 8. Line up the eyes

Before: 3 eye heights, different face sizes, one tilted head, one chin cropped off. After: one eye line, equal eye spacing, heads level.

Measured off the clip: eyes about 43% down the circle, spacing about 31% of its diameter, midpoint centred. Those are good defaults. Get eye points from a face-landmark model (Apple Vision, MediaPipe) or by hand, then `alignEyes(left, right, size)` returns the CSS matrix (`transform-origin: 0 0`).

Check that the photo still covers the whole circle after moving; if not, reduce the spacing for the **whole row**. Skip the levelling for a deliberate tilt, and fall back to a normal crop for profiles or when no face is found.

## 9. Give QR codes space

Before: 1 module of white around the code on a patterned blue pass. After: 4 modules. The code kept its size; the white tile grew.

4 modules is the QR standard's quiet zone, so this is about scanning, not looks. `padding = codeWidth / modulesPerSide * 4`. `qrcode` uses `margin: 4`; `qrcode.react` uses `marginSize={4}`. Check whether the library already adds it before padding again. Keep text, logos, borders and rounded corners out of the zone, and keep a light tile in dark mode. Test with a real phone.

## 10. Keep the bag centred

Before: the axis was off to one side, so the case swung around and left its spot. After: it turned in place, with the axis through the middle of the base.

```js
// Run before the model has a parent: Box3 is in world space, position is in parent space.
model.removeFromParent();
const box = new THREE.Box3().setFromObject(model), c = box.getCenter(new THREE.Vector3());
model.position.sub(new THREE.Vector3(c.x, box.min.y, c.z));
pivot.add(model); // rotate the pivot, never the model
```

If a handle or strap skews the box, measure the feet or wheels only. For photo 360s, align every frame to the base centre before export. Keep the contact shadow on the same axis, outside the spinning group.

## Checking a screen

1. List which rows of the table apply. Most screens hit two or three.
2. Measure in the browser, e.g. count distinct edges: `new Set([...document.querySelectorAll('.price')].map(e => Math.round(e.getBoundingClientRect().top))).size`. Run it per row of cards.
3. Test with awkward content: longest name, two equal peaks, a range over midnight, the sheet open.
4. Report as number before, number after ("prices on 3 lines, now 1").
