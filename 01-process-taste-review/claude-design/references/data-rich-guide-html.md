# Data-rich guide pages (field guides, option lists, comparisons)

For artifacts whose value is many entries with practical attributes (a trip field guide, a shortlist of venues, a buying comparison) rather than a marketing page. Editorial look, dense card grid, every entry actionable.

## Structure that works

1. **Hero**: kicker with dates/context, one serif headline, a dek that names the filter, and a small metadata row (base, party, transport).
2. **Glance strip**: 3–4 small stat tiles (weather, deadline, price rule, the one rule). Cheaper than a paragraph and it survives skimming on a phone.
3. **The single rule callout**: one dark panel with the constraint that governs every choice in the page. This is what the reader actually remembers.
4. **Sticky filter chips**: `Everything` plus one chip per category, `aria-pressed` for state. Filter both the cards and their parent sections, and hide subheads whose grid ends up empty.
5. **Sections grouped by the reader's real decision axis** — for travel that is *distance from where they are staying*, not alphabetically or by price. Use a subhead with a small caps qualifier per group.
6. **Card grammar**, identical in every card: title with one badge (verdict, not category) · facts row (area pill, travel time, hours) · two-sentence description · tinted verdict box · two-column "for you" / "with the child" block · link row (primary booking → secondary info → map) · one-line price note.
7. **Skip section**: what was checked and ruled out, with the reason (`Closed`, `7+ only`, `defunct`, `queue`). This is often the most valued part of the page.
8. **Weather panel** (trips only): daily range chart, forecast-vs-normal cards and an hourly comfort ribbon, placed immediately before the plan so the schedule reads as a consequence of the data. Recipe: `weather-forecast-data` → `references/trip-window-panel.md`.
9. **Plan**: 6–7 day cards, one anchor each, with the restaurant named per day.
10. **Practical notes**: lifts, baby rooms, cash, heat, mosquitoes — the things that actually trip people up.
11. **Tab title and favicon**: `<title>Trip - Names</title>` plus an inline SVG data-URI favicon (`<link rel="icon" type="image/svg+xml" href="data:image/svg+xml,…">`) in the page's own ink and accent, and a matching `<meta name="theme-color">`. No second file to lose, and the tab stops looking unfinished.

## Copy rules

- Badge the verdict (`Top pick`, `Walk from hotel`, `Carrier only`), never the category — the section already says the category.
- Write the honest caveat inside the card (closed for renovation, 7+ age policy, bag-size rule). A guide that only sells is not trusted.
- Keep prices as approximate with the unit and the free-child rule; never invent a precise figure you did not read.
- One accent per verdict type: teal = stroller fine, rose = carrier only or warning, gold = best pick.

## Verification loop

```bash
# render the file as Chrome sees it, then look at it
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --disable-gpu \
  --hide-scrollbars --screenshot=/tmp/page.png --window-size=1440,2400 "file://$PWD/guide.html"
```

- Long pages: screenshot again at scroll offsets with the browser tool (`scrollTo(0, y)`) and inspect each one with vision. The top viewport alone hides grid failures in later sections.
- Assert layout numerically: `document.documentElement.scrollWidth === innerWidth` (no horizontal overflow) and `getComputedStyle(grid).gridTemplateColumns` (column count actually achieved).
- Click every filter chip and assert how many sections and cards remain visible; a filter that hides the section but not the subheads looks broken.
- Phone check: headless Chrome `--window-size=390,1600`, or in the browser tool `cdp("Emulation.setDeviceMetricsOverride", {width:390,height:844,deviceScaleFactor:1,mobile:true})` because it exposes no `setViewportSize`. Re-assert `scrollWidth === innerWidth` there; sticky nav and filter-chip rows are the usual overflow sources, and they wrap rather than clip.
- For a weather section, the panel recipe (range chart, forecast-vs-normal cards, hourly comfort ribbon) is in the `weather-forecast-data` skill's `references/trip-window-panel.md`.
- `curl -o /dev/null -w '%{http_code}' -L` every outbound link. Preconnect origins 404 by design; bot-walled sites 403 while loading fine in a browser.
- After editing, reload the user's tab (`osascript -e 'tell application "Google Chrome" to reload active tab of front window'`); a stale tab is not a stale file.

## Mobile pass

A desktop grid that technically fits on a phone is not a mobile design. Rules from
a pass that had to be redone after a "mobile is pathetic" review:

- **Gutter floor 22px**: `padding-inline:max(clamp(22px,4.2vw,64px),env(safe-area-inset-left))`. 18px still reads as text touching the edge at 390px.
- **Header stays one row.** A wrapping nav of eight links costs three rows (~97px)
  of sticky chrome. Use a single scrolling pill row with a right-edge fade mask, or
  collapse to a `<select>` labelled `Sections…`. Never leave the last item
  half-clipped as the only hint that more exists.
- **Charts scroll, they do not scale.** A 780-unit SVG shown at 350px renders 12px
  labels at ~6px. Give the figure `overflow-x:auto`, `svg{min-width:600px}`, an edge
  mask and a `Swipe the chart →` caption.
- **Display sizes**: `h1` ≈ `clamp(27px,7.4vw,38px)`; section headings 22–24px, card
  titles 18–19px, body 14–14.5px. A 30px headline at 320px is still too large.
- **Glance tiles** go 2-up above 400px, 1-up below; four stacked tiles push the first
  real section far down.
- **Tap targets** 36–40px for chips, tabs and card buttons; make card link rows
  `flex:1 1 auto` so they fill the width instead of floating small.
- **No hover lift on touch**: `@media (hover:none){article.card:hover{transform:none}}`.
- Verify at 320, 390 and 430 as well as desktop, asserting `scrollWidth === innerWidth`
  at each. Elements *inside* a scroller legitimately report `right > innerWidth`; the
  document must not.

## Map-linked cards (persistent map panel)

When every entry is a physical place, the page is a map explorer: cards on the
left, one map that never moves on the right.

- **One iframe, no API key:** `https://maps.google.com/maps?q=<urlencoded place>&z=16&output=embed`.
  `output=embed` is the only Maps URL that may be framed; the JS API needs a key
  and billing. It loads fine under `file://`.
- **Query text beats coordinates.** Use name + street ("Bangkok CityCity Gallery,
  13/3 Sathorn 1"). Google resolves the business and pins the entrance; coordinates
  you guessed pin the wrong corner of a mall or the back of a block.
- Store the query on the element (`data-map="..."`), not in the script. One
  delegated listener reads it, sets `frame.src`, updates the panel label and an
  `Open in Maps` href (`https://maps.google.com/?q=`), and toggles `.active` for
  the outline.
- **Layout:** `.layout{display:grid;grid-template-columns:minmax(0,1fr) 396px}`
  with `.map-panel{position:sticky;top:<bar height>px;height:calc(100vh - <bar+32>px)}`.
  Raise the page `--max` to ~1400 so the content column keeps two or three card
  tracks; re-check `gridTemplateColumns` after the change.
- **Ignore clicks on links inside a card:** `if (e.target.closest('a')) return;`
  otherwise every booking button also yanks the map.
- **Mobile: do not auto-open a full-screen sheet on card tap** — it interrupts
  reading. Keep the panel hidden, reveal a fixed bottom pill `Map · <place>` after
  the first selection, and open the sheet only when that pill is tapped. Give the
  sheet a visible close control and close it on `Escape`.
- Seed the map with the hotel/base and label it as such, so the panel is never an
  empty grey rectangle on load.

### Routes from the base, not just pins

When the ask becomes "show a line to the hotel, with the distance", keep the same
iframe and switch it to directions:

- `https://maps.google.com/maps?saddr=<base lat,lng>&daddr=<dest>&dirflg=w&output=embed&z=15`
  — `w` walks, `d` drives. Google draws the route and prints its own distance/time
  bubble inside the frame.
- `/maps/dir/?api=1&…&output=embed` does **not** embed: it renders the broken-page
  placeholder. Only the `maps.google.com/maps?…&output=embed` form works.
- Choose the mode from straight-line distance (walk under ~2 km, drive beyond) and
  put that figure in the panel header as `≈ 3.0 km from the hotel`. Do not print a
  minute estimate beside it — Google's own route time for a 3 km Bangkok crossing is
  26 minutes, and the two numbers measure different things.
- Document cards with no coordinates still route: `daddr=<place name>` lets Google
  resolve the name, which beats a guessed coordinate every time.

**Coordinates are the fragile part.** Open geocoders handle Bangkok business names
badly: Nominatim usually returns nothing for a POI query, and Photon will happily
return a London, Singapore or Taipei address for `"<name>, Bangkok"`. Filter every
hit to the city bounding box (Bangkok ≈ lat 13.60–13.95, lon 100.40–100.85), then
sanity-check the implied distances from the base before shipping (15 km museum,
21 km airport, 27 km suburban restaurant should sort in that order). Where a
coordinate stays uncertain, drop it and let `daddr=<text>` carry the route.

## Tabbed navigation (one panel at a time)

Once the guide runs past a few screens, the ask becomes buttons that swap the view
instead of one long scroll. That is a single-file SPA:

- Tag every view with `data-panel="<name>"` (the hero too, so it shows only on the
  first tab) and render one tab per panel:
  `<button class="tab" role="tab" data-panel="…" aria-selected="false">`.
- Hide the rest with `.is-hidden{display:none!important}`, mirror state into
  `location.hash` with `history.replaceState`, and listen for `hashchange` so
  `#coffee` deep-links and the Back button behave.
- Fold tail sections that do not deserve a tab (skipped places, events, practical
  notes) into one "Good to know" panel.
- Scroll to the top on switch and `scrollIntoView({block:'nearest',inline:'center'})`
  the active tab so it stays visible in a scrolling strip.
- Drop the filter chips once tabs segment the same axis; two controls that both
  narrow the page read as a bug.
- `@media print{.is-hidden{display:block!important}}` so printing still yields the
  whole guide.

**Pitfall that costs a debug round:** if the panel selector is `[data-panel]`, the
tab buttons match it too and every inactive tab hides itself. Scope the query to the
views — `document.querySelectorAll('header[data-panel], section[data-panel]')`.

## Delivering into the trip folder

A trip folder is organised by document type (`Flight/`, `Hotel/`, `Insurance/`,
`Tickets-…/`, `Visa/`). The guide goes in its own subfolder as `index.html`, not
loose at the top.

- **Relative links one level up** (`../Hotel/voucher.pdf`, spaces as `%20`) work
  from `file://` and survive Drive sync. Loop over every target and assert the file
  exists before claiming the links work.
- **Read the documents instead of trusting memory.** These vouchers are scans: render
  with `pdftoppm -r 160 -png` and read with vision. Cross-check dates across all of
  them and surface contradictions in a short watch-outs box — a hotel billed a night
  past the flight, insurance ending before an overnight arrival.
- Add a **Trip file** section that restates what each document says (PNR, flight
  numbers and times, hotel ref and cancellation terms, policy number and cover
  dates, booked attraction slot) with small links out. That is what makes the page
  the entry point instead of a sixth PDF.
- **A "Booked" badge must replace the "book now" CTA** once a ticket exists, and
  the plan's day card must move to the booked time slot. Otherwise the page tells
  the user to buy what they already own.
- Ship a `README.md` beside `index.html`: a folder table (what is in each, booked
  vs to do), the trip in five lines, and the open items. The guide is for browsing;
  the README is for the next session and for anyone else opening the folder.
- The folder copy is the deliverable. Copy after final verification, then open the
  copied `file://` URL and confirm the relative links and the map resolve there — a
  working copy elsewhere can hide a broken path.

## Typography — swapping the font on an existing guide

"Fix the whole font" means every declaration, not the stylesheet's opening rule.
Replacing the Google Fonts `<link>` changes nothing on its own: the file keeps
rendering in the old family until every `font-family` that names it is rewritten.
Count first, replace second, and assert zero remain:

```python
n = h.count('"Instrument Serif"')
h = h.replace('"Instrument Serif",Georgia,serif', '"Newsreader",Georgia,serif')
h = h.replace('"Instrument Serif",serif', '"Newsreader",serif')
assert h.count('Instrument Serif') == 0
print("replaced", n, "declarations")
```

Two failure modes cost real time:

- **A later global weight rule silently wins.** A catch-all like
  `h1,h2,h3,.card h3{font-weight:400}` placed after the individual heading rules
  overrides the `font-weight:500` you just set, and nothing errors — the page just
  looks limp. Check the computed value, not the declaration you wrote:
  `getComputedStyle(document.querySelector('h1')).fontWeight`.
- **Not every serif ships every weight.** Some display serifs exist only at 400; a
  request for 500 or 600 synthesises a fake bold or falls back, and the hierarchy
  goes flat. Before choosing, load the family's CSS2 URL and read the weight axis
  in the response; then either accept 400 with tighter tracking or pick a variable
  family with a real weight axis.

Confirm the swap actually reached the browser rather than trusting the edit:

```javascript
{ font: getComputedStyle(document.querySelector('h1')).fontFamily,
  weight: getComputedStyle(document.querySelector('h1')).fontWeight,
  loaded: document.fonts.check('16px Newsreader'),
  families: [...document.fonts].filter(f=>f.status==='loaded').map(f=>f.family) }
```

Prefer a variable serif with optical sizing (`Newsreader`, `Fraunces`, `Source
Serif`) for long guides: one family covers display and body weights, and the opsz
axis keeps the headline crisp at 64px without extra families. A light 400 display
weight is only safe when the size gap to body text is large; if the hierarchy feels
weak, raise the weight to 500 before adding another font.

## Pitfalls

- **`grid-column: span 2` is not full width** on `repeat(auto-fill, minmax(340px, 1fr))` — it depends on how many tracks fit at the current width. For a feature card spanning the row use `grid-column: 1 / -1`, and check the computed track count.
- **`html { scroll-behavior: smooth }` makes programmatic `scrollTo` return stale rects** in automation. Set `document.documentElement.style.scrollBehavior = 'auto'` before scrolling, then wait a beat before screenshotting.
- **A screenshot edge is not a text overflow.** Vision reports "text cut off at the right edge" when it is simply the viewport boundary; confirm with `scrollWidth` before touching CSS.
- **Vision misreads currency glyphs** (฿ as B) and counts filler characters unreliably — verify numbers and strings in code, not by re-asking.
- Anchor jumps land under a sticky bar: give sections `scroll-margin-top` equal to the bar height.
- Filters must reset cleanly; store no state, recompute visibility from the active chip on every click.
- **Check a screenshot's pixel dimensions before redesigning for it.** `sips -g pixelWidth -g pixelHeight <file>`: a 97px-wide capture is a Drive-preview thumbnail or a cropped sliver, not a phone, and at that width vision invents plausible page content from unreadable pixels. If the width is not a plausible device width (~320–430), fix the viewing path (open the file in a browser, or host it) before touching CSS.
- **Booked ticks collide with the status badge.** Park the tick top-right of the card, hide its text label on venue cards (a 26–30px disc reads as a tick), and add `padding-right` to the title row so the badge and tick never overlap.
