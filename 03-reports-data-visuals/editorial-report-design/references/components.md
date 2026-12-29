# Component Library

Adapted from dongzhang84/data-analysis-skill (MIT) and yanyuliu01/interactive-report (MIT). Chinese labels in the originals translated to English; theme colours replaced with CSS custom properties so every component works under any house style from `house-styles.md`.

## Token contract

Every component below references only these variables. Map a house style onto them once in `:root` and nothing else changes.

```css
:root {
  /* surfaces */
  --bg: #FFFFFF;            /* page background — html AND body, no side strips */
  --surface: #FFFFFF;       /* card / table background */
  --surface2: #F5F5F3;      /* alternate row, inset panel, chip background */
  --border: #E0E0DC;        /* hairlines, rules, grid */
  /* text */
  --text: #1A1A1A;
  --muted: #6B6B66;
  /* brand */
  --accent: #1D4ED8;        /* one accent — rules, labels, primary series */
  --accent-light: #EEF2FF;  /* tint for callouts / hero tag */
  /* semantic (each with a tint) */
  --positive: #1B7A3C;  --positive-light: #E3F3E8;
  --warn:     #8A5200;  --warn-light:     #FDF0D8;
  --negative: #A8200D;  --negative-light: #FBEAE8;
  --info:     #1D4ED8;  --info-light:     #EEF2FF;
  /* chart series — copy from the house style's sequence table */
  --s1: var(--accent); --s2: #9E9E9E; --s3: #424242; --s4: #BBBBBB; --s5: var(--negative);
  /* type */
  --serif: Georgia, "Times New Roman", serif;
  --sans: Inter, -apple-system, "Helvetica Neue", Arial, sans-serif;
  --mono: "IBM Plex Mono", "SF Mono", Consolas, monospace;
  --radius: 6px;            /* 0 for Swiss/Minimal, 8–10px for Takram */
  --shadow: 0 1px 3px rgba(0,0,0,.08);   /* none for Swiss/Minimal */
}
```

Colour meaning is fixed across styles: `--negative` = problem/decline, `--positive` = healthy/growth, `--muted`/`--border` = reference/neutral.

## Page shell

```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Report title</title>
<!-- Chart.js only when a chart has numerical axes -->
<!-- <script src="https://cdn.jsdelivr.net/npm/chart.js@4.4.1/dist/chart.umd.min.js"></script> -->
<style>
  /* :root tokens here */
  *, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }
  html { background: var(--bg); }
  body {
    background: var(--bg); color: var(--text);
    font-family: var(--sans); font-size: 15px; line-height: 1.6;
    -webkit-font-smoothing: antialiased; text-rendering: optimizeLegibility;
  }
  .page { max-width: 780px; margin: 0 auto; padding: 0 24px 80px; }  /* 1200px for dashboard-style */
  h1 { font-family: var(--serif); font-size: 2.25rem; font-weight: 700; line-height: 1.15; letter-spacing: -.02em; margin-bottom: .5rem; }
  h2 { font-family: var(--serif); font-size: 1.6rem; line-height: 1.25; margin: 2.5rem 0 1rem; }
  h3 { font-size: .9rem; font-weight: 700; letter-spacing: .02em; margin: 1.5rem 0 .6rem; }
  p  { margin-bottom: .75rem; }
  .divider { border: none; border-top: 1px solid var(--border); margin: 2rem 0; }
  /* component CSS here */
</style>
</head>
<body>
<div class="page">
  <!-- hero -->
  <!-- sections -->
  <!-- footer -->
</div>
<script>/* all JS in one block */</script>
</body>
</html>
```

Footer:

```html
<div class="footer">
  <span>Source: [data source] · All figures in [unit] unless noted</span>
  <span>Prepared [date]</span>
</div>
```
```css
.footer {
  margin-top: 64px; padding-top: 24px; border-top: 1px solid var(--border);
  display: flex; justify-content: space-between; flex-wrap: wrap; gap: 12px;
  font-family: var(--mono); font-size: 11px; color: var(--muted);
}
```

## 1. Hero / masthead

```html
<header class="hero">
  <div class="hero-tag">Category · Month YYYY</div>
  <h1>Headline stating the conclusion <em>with one emphasised phrase</em></h1>
  <p class="hero-desc">One or two sentences framing the key finding.</p>
  <div class="meta-row">
    <div class="meta-item"><span class="meta-label">Prepared for</span><span class="meta-value">Client</span></div>
    <div class="meta-item"><span class="meta-label">Author</span><span class="meta-value">Name</span></div>
    <div class="meta-item"><span class="meta-label">Data as of</span><span class="meta-value">DD Mon YYYY</span></div>
  </div>
</header>
```
```css
.hero { padding: 64px 0 40px; border-bottom: 1px solid var(--border); margin-bottom: 48px; }
.hero-tag {
  display: inline-flex; align-items: center; gap: 6px;
  font-family: var(--mono); font-size: 11px; letter-spacing: .08em; text-transform: uppercase;
  color: var(--accent); background: var(--accent-light);
  padding: 4px 12px; border-radius: 99px; margin-bottom: 20px;
}
.hero-tag::before { content: ''; width: 6px; height: 6px; border-radius: 50%; background: var(--accent); }
.hero h1 { font-size: clamp(28px, 5vw, 48px); margin-bottom: 16px; }
.hero h1 em { font-style: italic; color: var(--accent); }
.hero-desc { font-size: 16px; color: var(--muted); max-width: 600px; line-height: 1.7; margin-bottom: 24px; }
.meta-row { display: flex; flex-wrap: wrap; gap: 20px; }
.meta-item { display: flex; flex-direction: column; gap: 2px; }
.meta-label { font-family: var(--mono); font-size: 10px; letter-spacing: .08em; color: var(--muted); text-transform: uppercase; }
.meta-value { font-size: 13px; font-weight: 500; }
```

Variant for FT/Economist/Editorial: drop `.hero-tag` pill, use a plain small-caps byline and a 1px rule under the h1. Variant for Goldman: add a rating badge (see Badges) floated top-right with the price target as a large number beside it.

## 2. Section label

Numbered labels (`01 ·`, `02 ·`) create reading rhythm; the trailing rule ties the label to the page edge.

```html
<section class="section">
  <div class="section-label">01 · Section title</div>
  <h2>Heading in conclusion form</h2>
  <p>Body text…</p>
</section>
```
```css
.section { margin-bottom: 48px; }
.section-label {
  font-family: var(--mono); font-size: 10px; letter-spacing: .1em;
  color: var(--muted); text-transform: uppercase; margin-bottom: 12px;
  display: flex; align-items: center; gap: 10px;
}
.section-label::after { content: ''; flex: 1; height: 1px; background: var(--border); }
```

Exhibit/Figure label (McKinsey, Fathom, Goldman): same styling in `var(--accent)`, placed immediately above a chart title: `<div class="section-label exhibit">Exhibit 3</div>` with `.exhibit { color: var(--accent); font-weight: 700; letter-spacing: .12em; } .exhibit::after { display: none; }`.

## 3. KPI / metric cards

Two flavours: **KPI card** (dashboard, with delta and context) and **compact metric** (inline highlight numbers).

```html
<div class="kpi-grid">
  <div class="kpi-card">
    <div class="kpi-label">Revenue</div>
    <div class="kpi-value">$4.98M</div>
    <div class="kpi-delta up">▲ +12.4% vs prior period</div>
    <div class="kpi-context">Best quarter since Q2 2022</div>
  </div>
</div>

<div class="metric-grid">
  <div class="metric-card">
    <div class="metric-val mc-positive">28.4</div>
    <div class="metric-label">BLEU score<br><span style="color:var(--positive)">+2.0 vs SOTA</span></div>
  </div>
  <div class="metric-card">
    <div class="metric-val mc-warn">3.5<span style="font-size:14px"> days</span></div>
    <div class="metric-label">Training time<br>8× P100</div>
  </div>
</div>
```
```css
.kpi-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 1.5rem; margin: 2rem 0; }
.kpi-card { background: var(--surface); border: 1px solid var(--border); border-radius: var(--radius); padding: 1.25rem 1.5rem; box-shadow: var(--shadow); break-inside: avoid; }
.kpi-label { font-size: .75rem; text-transform: uppercase; letter-spacing: .08em; color: var(--muted); margin-bottom: .4rem; }
.kpi-value { font-family: var(--serif); font-size: 2.25rem; font-weight: 700; line-height: 1; font-variant-numeric: tabular-nums; }
.kpi-delta { margin-top: .4rem; font-size: .85rem; font-weight: 500; }
.kpi-delta.up { color: var(--positive); }
.kpi-delta.down { color: var(--negative); }
.kpi-context { font-size: .75rem; color: var(--muted); margin-top: .3rem; }

.metric-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 10px; margin: 16px 0; }
.metric-card { background: var(--surface2); border-radius: var(--radius); padding: 14px; text-align: center; break-inside: avoid; }
.metric-val { font-family: var(--serif); font-size: 28px; line-height: 1.1; font-variant-numeric: tabular-nums; }
.metric-label { font-size: 11px; color: var(--muted); margin-top: 4px; line-height: 1.4; }
.mc-positive { color: var(--positive); } .mc-warn { color: var(--warn); }
.mc-accent { color: var(--accent); }     .mc-negative { color: var(--negative); }
```

Drop `.metric-val` to 20–22px when the value is long (e.g. "132.9bn"). For the Swiss/Minimal "number as hero": one `.kpi-value` at 5–6rem, weight 900, no card chrome.

## 4. Callout / insight box

Variants: default (`--accent`), `.positive` for conclusions, `.warn` for caveats, `.negative` for risks. Also serves as executive summary (list inside) and pull quote (italic, larger).

```html
<div class="callout positive">
  <div class="callout-title">Key finding</div>
  Content stated as a complete sentence. Can include <strong>bold</strong> and <code>code</code>.
</div>

<section class="callout exec-summary">
  <div class="callout-title">Executive summary</div>
  <ul>
    <li>Most important conclusion</li>
    <li>Second conclusion</li>
    <li>Key risk or watch item</li>
    <li>Top recommendation</li>
  </ul>
</section>

<blockquote class="callout pullquote">"The single most important sentence on this page."</blockquote>
```
```css
.callout {
  border-left: 3px solid var(--accent); background: var(--accent-light);
  padding: 16px 20px; border-radius: 0 var(--radius) var(--radius) 0; margin: 20px 0; font-size: 14px;
  break-inside: avoid;
}
.callout.positive { border-color: var(--positive); background: var(--positive-light); }
.callout.warn     { border-color: var(--warn);     background: var(--warn-light); }
.callout.negative { border-color: var(--negative); background: var(--negative-light); }
.callout-title { font-weight: 700; font-size: 12px; letter-spacing: .05em; text-transform: uppercase; margin-bottom: 6px; color: var(--accent); }
.callout.positive .callout-title { color: var(--positive); }
.callout.warn .callout-title     { color: var(--warn); }
.callout.negative .callout-title { color: var(--negative); }
.exec-summary { border-left-width: 4px; padding: 1.5rem 2rem; }
.exec-summary ul { padding-left: 1.25rem; margin: .5rem 0; }
.exec-summary li { margin-bottom: .6rem; }
.pullquote { font-family: var(--serif); font-style: italic; font-size: 1.15rem; line-height: 1.5; }
code { font-family: var(--mono); font-size: 13px; background: var(--surface2); padding: 2px 6px; border-radius: 4px; color: var(--accent); }
```

## 5. Segmented / stacked bar

Composition or share in one horizontal bar. Hide the inline label on segments below `flex:8` — too narrow for text.

```html
<div class="seg-bar">
  <div style="flex:55;background:var(--s1)">Life insurance 55%</div>
  <div style="flex:30;background:var(--s2)">Banking 30%</div>
  <div style="flex:15;background:var(--s3)">15%</div>
</div>
<div class="seg-legend">
  <div class="seg-legend-item"><span class="seg-legend-dot" style="background:var(--s1)"></span>Life insurance</div>
  <div class="seg-legend-item"><span class="seg-legend-dot" style="background:var(--s2)"></span>Banking</div>
  <div class="seg-legend-item"><span class="seg-legend-dot" style="background:var(--s3)"></span>Other</div>
</div>
```
```css
.seg-bar { display: flex; height: 28px; border-radius: var(--radius); overflow: hidden; margin: 12px 0; }
.seg-bar div { display: flex; align-items: center; justify-content: center; font-size: 10px; font-weight: 600; color: #fff; min-width: 3px; }
.seg-legend { display: flex; flex-wrap: wrap; gap: 12px; margin-top: 8px; }
.seg-legend-item { display: flex; align-items: center; gap: 5px; font-size: 11px; color: var(--muted); }
.seg-legend-dot { width: 8px; height: 8px; border-radius: 2px; }
```

For light series colours set `color: var(--text)` on that segment. Multiple rows of `.seg-bar` with a shared legend make a compact 100%-stacked comparison without Chart.js.

## 6. Badges

Inline status labels for cards, tables, and ratings (BUY / NEUTRAL / SELL).

```html
<span class="badge badge-positive">On track</span>
<span class="badge badge-warn">Watch</span>
<span class="badge badge-negative">At risk</span>
<span class="badge badge-solid badge-positive">BUY</span>
```
```css
.badge { display: inline-block; font-size: 11px; padding: 3px 10px; border-radius: 99px; font-weight: 500; line-height: 1.4; }
.badge-positive { background: var(--positive-light); color: var(--positive); }
.badge-warn     { background: var(--warn-light);     color: var(--warn); }
.badge-negative { background: var(--negative-light); color: var(--negative); }
.badge-accent   { background: var(--accent-light);   color: var(--accent); }
.badge-solid { color: #fff; font-family: var(--mono); font-weight: 700; letter-spacing: .08em; border-radius: 3px; }
.badge-solid.badge-positive { background: var(--positive); }
.badge-solid.badge-warn     { background: var(--warn); }
.badge-solid.badge-negative { background: var(--negative); }
```

## 7. Data table (static) and sortable table

### Static striped table

Numbers right-aligned with tabular figures; header row may be solid (`--accent` background, white text — McKinsey/Goldman) or hairline (uppercase mono over a 1px rule — everyone else).

```html
<div class="table-wrap">
  <table class="data">
    <thead><tr><th>#</th><th>Category</th><th class="num">Revenue</th><th class="num">Growth</th><th class="num">Margin</th></tr></thead>
    <tbody>
      <tr><td class="muted">1</td><td><strong>Category A</strong></td><td class="num">$1.25M</td><td class="num up">▲ +18.2%</td><td class="num">72.4%</td></tr>
    </tbody>
    <tfoot><tr><td colspan="2">Total</td><td class="num">$4.98M</td><td class="num up">▲ +14.7%</td><td class="num">68.9%</td></tr></tfoot>
  </table>
</div>
```
```css
.table-wrap { overflow-x: auto; margin: 1.5rem 0; }
table.data { width: 100%; border-collapse: collapse; font-size: .9rem; }
table.data th {
  padding: 10px 14px; text-align: left; font-family: var(--mono); font-size: 11px;
  letter-spacing: .06em; text-transform: uppercase; color: var(--muted);
  border-bottom: 1px solid var(--border);
}
table.data td { padding: 10px 14px; border-bottom: 1px solid var(--border); vertical-align: top; }
table.data tbody tr:nth-child(even) { background: var(--surface2); }
table.data tfoot td { font-weight: 600; border-top: 2px solid var(--text); border-bottom: none; }
table.data .num { text-align: right; font-variant-numeric: tabular-nums; }
table.data .muted { color: var(--muted); }
table.data .up { color: var(--positive); } table.data .down { color: var(--negative); }
table.data tr { break-inside: avoid; }
/* solid header variant */
table.data.solid th { background: var(--accent); color: #fff; border-bottom: none; }
```

### Sortable table (JS)

Data lives in JS arrays; each row is built once, then moved or hidden on sort/filter, so keyboard focus and open detail rows survive. Header and row-name buttons sort and expand, by mouse or keyboard. Interactive only — in print, render the default order and skip the JS.

```html
<div class="filter-row">Minimum rating:
  <button class="filter-btn active" onclick="setMin(0,this)">All</button>
  <button class="filter-btn" onclick="setMin(3,this)">★3+</button>
  <button class="filter-btn" onclick="setMin(4,this)">★4+</button>
</div>
<table class="matrix"><thead><tr id="mHead"></tr></thead><tbody id="mBody"></tbody></table>
```
```js
const PRODUCTS = [
  { name: 'Product A', color: 'var(--s1)', scores: { Price: 5, Quality: 3, Support: 4 },
    detail: { summary: '…', pros: '…', cons: '…' } },
];
const DIMS = ['Price', 'Quality', 'Support'];
let sortCol = null, sortDir = 1, minStar = 0;

const stars = n => Array.from({length: 5}, (_, i) =>
  `<span aria-hidden="true" style="color:${i < n ? 'var(--warn)' : 'var(--border)'}">★</span>`).join('') + `<span class="sr-only">${n} out of 5</span>`;

function doSort(col) { if (sortCol === col) sortDir *= -1; else { sortCol = col; sortDir = -1; } updateTable(); }
function setMin(n, btn) {
  minStar = n;
  document.querySelectorAll('.filter-btn').forEach(b => b.classList.remove('active'));
  btn.classList.add('active'); updateTable();
}
const rows = [];
function buildTable() {
  document.getElementById('mHead').innerHTML = '<th scope="col">Product</th>' + DIMS.map(d =>
    `<th scope="col" data-dim="${d}"><button type="button" onclick="doSort('${d}')">${d}<span class="arr" aria-hidden="true"></span></button></th>`).join('');
  PRODUCTS.forEach((p, i) => {
    const tr = document.createElement('tr');
    tr.innerHTML = `<td><button type="button" class="prod-name" aria-expanded="false" aria-controls="det-${i}" onclick="toggleDet(${i},this)">
      <span class="prod-dot" style="background:${p.color}"></span>${p.name}<span class="prod-expand" aria-hidden="true">▸</span></button></td>
      ${DIMS.map(d => `<td>${stars(p.scores[d])}</td>`).join('')}`;
    const dr = document.createElement('tr'); dr.className = 'detail-row'; dr.id = 'det-' + i;
    dr.innerHTML = `<td colspan="${DIMS.length + 1}"><div class="detail-inner">
      <h4>${p.name}</h4><p>${p.detail.summary}</p>
      <p><strong>✓ Strengths:</strong> ${p.detail.pros}</p>
      <p><strong>✗ Weaknesses:</strong> ${p.detail.cons}</p></div></td>`;
    rows.push({ p, tr, dr, open: false });
  });
}
function updateTable() {
  document.querySelectorAll('#mHead [data-dim]').forEach(th => {
    const s = th.dataset.dim === sortCol;
    th.classList.toggle('sorted', s);
    if (s) th.setAttribute('aria-sort', sortDir > 0 ? 'ascending' : 'descending'); else th.removeAttribute('aria-sort');
    th.querySelector('.arr').textContent = s ? (sortDir > 0 ? '▲' : '▼') : '';
  });
  const sorted = [...rows];
  if (sortCol) sorted.sort((a, b) => (a.p.scores[sortCol] - b.p.scores[sortCol]) * sortDir);
  const body = document.getElementById('mBody');
  sorted.forEach(r => {
    r.tr.hidden = !DIMS.every(d => r.p.scores[d] >= minStar);
    r.dr.hidden = r.tr.hidden || !r.open;
    body.append(r.tr, r.dr); // moves the existing rows
  });
}
function toggleDet(i, btn) {
  const r = rows[i]; r.open = !r.open; r.dr.hidden = !r.open;
  btn.setAttribute('aria-expanded', r.open);
}
buildTable(); updateTable();
```
```css
.matrix { width: 100%; border-collapse: collapse; font-size: 13px; }
.matrix th {
  padding: 10px 12px; text-align: left; font-size: 11px; font-family: var(--mono); letter-spacing: .04em;
  color: var(--muted); text-transform: uppercase; border-bottom: 1px solid var(--border);
  white-space: nowrap; transition: color .15s;
}
.matrix button { font: inherit; letter-spacing: inherit; text-transform: inherit; color: inherit; background: none; border: 0; padding: 0; cursor: pointer; }
.matrix button:focus-visible { outline: 2px solid var(--accent); outline-offset: 3px; }
.sr-only { position: absolute; width: 1px; height: 1px; overflow: hidden; clip-path: inset(50%); white-space: nowrap; }
.matrix th:hover, .matrix th.sorted { color: var(--accent); }
.matrix td { padding: 10px 12px; border-bottom: 1px solid var(--border); vertical-align: middle; }
.matrix tr:last-child td { border-bottom: none; }
.matrix .prod-name { display: flex; align-items: center; gap: 8px; font-weight: 600; cursor: pointer; white-space: nowrap; }
.prod-dot { width: 8px; height: 8px; border-radius: 50%; flex-shrink: 0; }
.prod-expand { font-size: 10px; color: var(--muted); transition: transform .2s; }
.prod-name[aria-expanded="true"] .prod-expand { transform: rotate(90deg); }
@media (prefers-reduced-motion: reduce) { .prod-expand { transition: none; } }
.detail-row td { padding: 0; background: var(--surface2); }
.detail-inner { padding: 16px; font-size: 13px; color: var(--muted); }
.filter-row { display: flex; align-items: center; gap: 12px; flex-wrap: wrap; margin-bottom: 16px; font-size: 12px; color: var(--muted); }
.filter-btn { padding: 4px 12px; border-radius: 99px; font-size: 12px; border: 1px solid var(--border); background: transparent; color: var(--muted); cursor: pointer; font-family: var(--sans); }
.filter-btn.active { background: var(--accent-light); border-color: var(--accent); color: var(--accent); }
```

## 8. Tabs

Pill tabs, scoped so several tab groups on one page don't collide. For PDF output, either render all panels stacked (`.tab-panel { display: block }` under `@media print`) or pick one panel and drop the tab bar.

```html
<div class="tabs">
  <button class="tab-btn active" onclick="showTab('t1',this)">Scenario A</button>
  <button class="tab-btn" onclick="showTab('t2',this)">Scenario B</button>
</div>
<div class="tab-panel active" id="t1">…</div>
<div class="tab-panel" id="t2">…</div>
```
```css
.tabs { display: flex; gap: 4px; margin-bottom: 20px; flex-wrap: wrap; }
.tab-btn { padding: 6px 16px; border-radius: 99px; font-size: 12px; font-family: var(--sans); border: 1px solid var(--border); background: transparent; color: var(--muted); cursor: pointer; transition: all .2s; }
.tab-btn:hover { background: var(--surface2); }
.tab-btn.active { background: var(--accent); color: #fff; border-color: var(--accent); }
.tab-panel { display: none; }
.tab-panel.active { display: block; }
@media print { .tabs { display: none; } .tab-panel { display: block; } }
```
```js
function showTab(id, btn) {
  const scope = btn.closest('.widget-body') || btn.closest('.page') || document;
  scope.querySelectorAll('.tab-panel').forEach(p => p.classList.remove('active'));
  scope.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));
  document.getElementById(id).classList.add('active'); btn.classList.add('active');
}
```

Optional widget frame for interactive blocks (tabs, charts, sliders): `.widget-frame { background: var(--surface); border: 1px solid var(--border); border-radius: 14px; overflow: hidden; margin: 24px 0; } .widget-header { background: var(--surface2); padding: 10px 16px; border-bottom: 1px solid var(--border); font-family: var(--mono); font-size: 11px; color: var(--muted); } .widget-body { padding: 24px; }`. Skip the macOS traffic-light dots in reports — they read as template chrome.

## 9. Chart.js standard config

Use Chart.js only for data with numerical axes (bar, line, radar, doughnut, scatter). Structural ideas (flows, relationships, positioning) are SVG — see §13. Rules: bar Y-axis starts at 0; near-zero bars keep a visible minimum; annotate only the critical points; gridlines light and horizontal only; legend uses small circles; chart title is a conclusion, not a variable name.

```html
<figure class="chart">
  <div class="section-label exhibit">Exhibit 2</div>
  <figcaption class="chart-title">Margins compressed for a third straight quarter</figcaption>
  <div class="chart-box"><canvas id="c1"></canvas></div>
  <div class="chart-source">Source: Company filings, analyst calculations</div>
</figure>
```
```css
.chart { margin: 1.5rem 0; break-inside: avoid; }
.chart-title { font-size: .95rem; font-weight: 600; color: var(--text); margin-bottom: .5rem; line-height: 1.3; }
.chart-box { position: relative; height: 320px; width: 100%; }
.chart-source { font-size: .72rem; color: var(--muted); margin-top: .4rem; }
@media print { .chart-box { height: 260px; } }
```
```js
// Resolve tokens once so Chart.js gets real colours (canvas can't read var()).
const css = getComputedStyle(document.documentElement);
const T = k => css.getPropertyValue(k).trim();
const FONT = { family: T('--sans') || 'sans-serif', size: 11 };
const GRID = { color: T('--border'), drawBorder: false };
const TICK = { color: T('--muted'), font: FONT };
const SERIES = ['--s1','--s2','--s3','--s4','--s5'].map(T);
const alpha = (hex, a) => hex.startsWith('#') && hex.length === 7
  ? `rgba(${parseInt(hex.slice(1,3),16)},${parseInt(hex.slice(3,5),16)},${parseInt(hex.slice(5,7),16)},${a})` : hex;

Chart.defaults.font = FONT;
Chart.defaults.color = T('--muted');
Chart.defaults.animation = false;                 // required for headless PDF capture
Chart.defaults.devicePixelRatio = 2;              // crisp in print

const BASE_OPTIONS = {
  responsive: true, maintainAspectRatio: false,
  scales: {
    x: { grid: { display: false }, ticks: TICK, border: { color: T('--border') } },
    y: { grid: GRID, ticks: TICK, beginAtZero: true, border: { display: false } }
  },
  plugins: {
    legend: { position: 'bottom', labels: { usePointStyle: true, pointStyle: 'circle', boxWidth: 6, padding: 16 } },
    tooltip: { backgroundColor: T('--text'), titleFont: { size: 12 }, bodyFont: { size: 11 }, padding: 10, cornerRadius: 6 }
  }
};

// Bar + line combo (most common)
new Chart(document.getElementById('c1'), {
  type: 'bar',
  data: {
    labels: ['2020','2021','2022','2023','2024'],
    datasets: [
      { label: 'Revenue', data: [100,120,90,110,140], backgroundColor: alpha(SERIES[0], .85),
        borderColor: SERIES[0], borderWidth: 0, borderRadius: 2, maxBarThickness: 48, order: 2 },
      { label: 'Net profit', data: [20,25,15,22,30], type: 'line', borderColor: SERIES[1],
        backgroundColor: alpha(SERIES[1], .08), borderWidth: 2, pointRadius: 3,
        pointBackgroundColor: SERIES[1], tension: .3, fill: true, order: 1 }
    ]
  },
  options: BASE_OPTIONS
});
```

Variants:

```js
// Horizontal ranked bar: sort data descending first
{ type: 'bar', options: { ...BASE_OPTIONS, indexAxis: 'y',
  scales: { x: { grid: GRID, ticks: TICK, beginAtZero: true }, y: { grid: { display: false }, ticks: { ...TICK, color: T('--text') } } } } }

// Dual axis: add yAxisID: 'y1' to the second dataset
scales: { ...BASE_OPTIONS.scales,
  y1: { position: 'right', grid: { display: false }, ticks: { ...TICK, callback: v => v + '%' } } }

// Radar: replace scales.x/y with scales.r
scales: { r: { beginAtZero: true, max: 5, ticks: { stepSize: 1, backdropColor: 'transparent', font: { size: 10 } },
  grid: { color: T('--border') }, angleLines: { color: T('--border') }, pointLabels: { color: T('--muted'), font: { size: 12 } } } }

// Emphasis: one series in --accent, the rest in --muted/--border tints
backgroundColor: labels.map((_, i) => i === highlightIdx ? SERIES[0] : alpha(T('--muted'), .35))

// Waterfall / bridge: floating bars via [low, high] pairs
data: [[0,1000],[1000,1200],[1120,1200],[1120,1270],[1220,1270],[0,1420]],
backgroundColor: ['#888', T('--positive'), T('--negative'), T('--positive'), T('--negative'), SERIES[0]].map(c => alpha(c, .9))

// Reference line (average / target) without a plugin: add a line dataset of constant values
{ label: 'Target', data: labels.map(() => 120), type: 'line', borderColor: T('--muted'), borderDash: [4,4], borderWidth: 1, pointRadius: 0 }

// Lazy render inside tabs: create the chart on first reveal
let chart2; function renderChart2() { if (chart2) return; chart2 = new Chart(document.getElementById('c2'), {...}); }
```

Value formatting: `ticks.callback: v => '$' + (v/1000).toFixed(0) + 'K'` on the axis; `tooltip.callbacks.label` for hover. Number formatting must match the table beside the chart.

## 10. Comparison grid

Two-column A-vs-B or Baseline-vs-Proposed. `.hl` marks the preferred option.

```html
<div class="cmp-grid">
  <div class="cmp-card">
    <div class="cmp-card-tag">Baseline</div>
    <div class="cmp-card-title">Option A</div>
    <div class="cmp-row">Detail row</div>
    <div class="cmp-row">Detail row</div>
    <span class="badge badge-warn">Trade-off</span>
  </div>
  <div class="cmp-card hl">
    <div class="cmp-card-tag">Proposed</div>
    <div class="cmp-card-title">Option B</div>
    <div class="cmp-row">Detail row</div>
    <div class="cmp-row">Detail row</div>
    <span class="badge badge-positive">Recommended</span>
  </div>
</div>
```
```css
.cmp-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; margin-top: 16px; }
.cmp-card { border: 1px solid var(--border); border-radius: var(--radius); padding: 16px; background: var(--surface); break-inside: avoid; }
.cmp-card.hl { border-color: var(--positive); border-width: 1.5px; }
.cmp-card-tag { font-size: 10px; font-family: var(--mono); letter-spacing: .06em; text-transform: uppercase; color: var(--muted); margin-bottom: 6px; }
.cmp-card-title { font-size: 14px; font-weight: 700; margin-bottom: 10px; }
.cmp-row { font-size: 12px; color: var(--muted); padding: 5px 0; border-bottom: 1px solid var(--surface2); }
.cmp-row:last-of-type { border-bottom: none; }
.cmp-card .badge { margin-top: 8px; }
```

Verdict variant ("which should I choose"): same card with `.cmp-card-tag` reading "Top pick" / "Alternative" in `var(--positive)` for the pick and a 2–3 sentence `.cmp-desc { font-size: 12px; color: var(--muted); line-height: 1.5; }`.

## 11. Risk grid

Bull vs bear, opportunity vs risk, strengths vs weaknesses.

```html
<div class="risk-grid">
  <div class="risk-card" style="border-color:var(--positive)">
    <h4><span style="color:var(--positive)">✦</span> Bull case</h4>
    <div class="risk-item"><strong>Factor</strong> · Description</div>
    <div class="risk-item"><strong>Factor</strong> · Description</div>
  </div>
  <div class="risk-card" style="border-color:var(--negative)">
    <h4><span style="color:var(--negative)">✦</span> Risk factors</h4>
    <div class="risk-item"><strong>Factor</strong> · Description</div>
    <div class="risk-item"><strong>Factor</strong> · Description</div>
  </div>
</div>
```
```css
.risk-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 16px; margin: 16px 0; }
.risk-card { padding: 16px; border-radius: var(--radius); border: 1px solid var(--border); border-top-width: 3px; background: var(--surface); break-inside: avoid; }
.risk-card h4 { font-size: 13px; font-weight: 700; margin-bottom: 8px; display: flex; align-items: center; gap: 6px; }
.risk-item { font-size: 12px; color: var(--muted); padding: 4px 0; line-height: 1.5; border-bottom: 1px solid var(--surface2); }
.risk-item:last-child { border-bottom: none; }
```

## 12. Timeline

Vertical timeline; `.major` marks milestones.

```html
<div class="timeline">
  <div class="tl-item major">
    <div class="tl-year">2017.06</div>
    <div class="tl-text"><strong>Major event</strong> — what happened and why it matters</div>
  </div>
  <div class="tl-item">
    <div class="tl-year">2018.10</div>
    <div class="tl-text">Minor event</div>
  </div>
</div>
```
```css
.timeline { position: relative; padding-left: 28px; margin-top: 16px; }
.timeline::before { content: ''; position: absolute; left: 8px; top: 8px; bottom: 8px; width: 2px; background: var(--border); }
.tl-item { position: relative; padding-bottom: 20px; break-inside: avoid; }
.tl-item::before { content: ''; position: absolute; left: -24px; top: 6px; width: 12px; height: 12px; border-radius: 50%; background: var(--muted); border: 2px solid var(--bg); }
.tl-item.major::before { background: var(--accent); }
.tl-year { font-family: var(--mono); font-size: 11px; color: var(--muted); font-weight: 600; margin-bottom: 2px; }
.tl-text { font-size: 13px; line-height: 1.5; }
.tl-text strong { color: var(--accent); }
```

## 13. SVG diagram patterns

Custom SVG for structure: relationships, flows, comparisons, positioning. Rules:

1. Always `viewBox` (never fixed width/height); standard `viewBox="0 0 680 H"`, keep width 680.
2. `svg { width: 100%; height: auto; display: block; }`
3. Reference tokens via `fill="var(--accent)"` / `style="fill:var(--muted)"` — inline SVG inherits page custom properties (works in Chrome, so fine for headless PDF).
4. Label sizes 10–13px, `text-anchor="middle"`, `font-family` inherits from `var(--sans)`.
5. `stroke-dasharray="6 3"` for grouping containers; solid 0.8–1.2 strokes for nodes; 2.5 for emphasised links.
6. Colour roles: `--accent-light/--accent` = subject, `--positive-light/--positive` = improvement, `--warn-light/--warn` = caveat, `--surface2/--border` = neutral.

| Use SVG | Use Chart.js |
|---|---|
| Relationships between entities | Time series |
| Architecture / system diagrams | Bar/column comparisons |
| Process flows | Radar |
| Venn / overlap concepts | Pie/doughnut composition |
| Positioning maps | Scatter |
| Custom conceptual illustrations | Anything with numerical axes |

### Pattern 1 — Structural comparison (left vs right)

```html
<svg viewBox="0 0 680 210" style="font-family:var(--sans)">
  <text x="170" y="26" text-anchor="middle" style="font-size:12px;fill:var(--muted);font-weight:600">Approach A</text>
  <rect x="60" y="42" width="220" height="40" rx="7" fill="var(--surface2)" stroke="var(--border)" stroke-width=".8"/>
  <text x="170" y="67" text-anchor="middle" style="font-size:13px;fill:var(--text)">Layer 1</text>
  <line x1="170" y1="82" x2="170" y2="98" stroke="var(--muted)" stroke-width="1.2"/>
  <rect x="60" y="100" width="220" height="40" rx="7" fill="var(--surface2)" stroke="var(--border)" stroke-width=".8"/>
  <text x="170" y="125" text-anchor="middle" style="font-size:13px;fill:var(--text)">Layer 2</text>
  <rect x="68" y="160" width="204" height="28" rx="6" fill="var(--warn-light)" stroke="var(--warn)" stroke-width=".8"/>
  <text x="170" y="178" text-anchor="middle" style="font-size:11px;fill:var(--warn);font-weight:600">⚠ Limitation</text>

  <line x1="340" y1="20" x2="340" y2="200" stroke="var(--border)" stroke-width=".8" stroke-dasharray="5 4"/>

  <text x="510" y="26" text-anchor="middle" style="font-size:12px;fill:var(--muted);font-weight:600">Approach B</text>
  <rect x="400" y="42" width="220" height="40" rx="7" fill="var(--accent-light)" stroke="var(--accent)" stroke-width=".8"/>
  <text x="510" y="67" text-anchor="middle" style="font-size:13px;fill:var(--text)">Layer 1</text>
  <rect x="408" y="160" width="204" height="28" rx="6" fill="var(--positive-light)" stroke="var(--positive)" stroke-width=".8"/>
  <text x="510" y="178" text-anchor="middle" style="font-size:11px;fill:var(--positive);font-weight:600">✓ Improvement</text>
</svg>
```

### Pattern 2 — Hub and spoke

```html
<svg viewBox="0 0 680 340" style="font-family:var(--sans)">
  <circle cx="340" cy="170" r="52" fill="var(--accent-light)" stroke="var(--accent)" stroke-width="1.5"/>
  <text x="340" y="162" text-anchor="middle" style="font-size:12px;font-weight:700;fill:var(--accent)">Central</text>
  <text x="340" y="180" text-anchor="middle" style="font-size:10px;fill:var(--accent)">Entity</text>

  <circle cx="140" cy="80" r="40" fill="var(--positive-light)" stroke="var(--positive)" stroke-width="1"/>
  <text x="140" y="76" text-anchor="middle" style="font-size:11px;font-weight:700;fill:var(--positive)">Node A</text>
  <text x="140" y="92" text-anchor="middle" style="font-size:9px;fill:var(--muted)">Detail</text>
  <line x1="178" y1="96" x2="292" y2="154" stroke="var(--border)" stroke-width="1.2"/>

  <circle cx="540" cy="80" r="40" fill="var(--warn-light)" stroke="var(--warn)" stroke-width="1"/>
  <text x="540" y="76" text-anchor="middle" style="font-size:11px;font-weight:700;fill:var(--warn)">Node B</text>
  <line x1="502" y1="96" x2="388" y2="154" stroke="var(--border)" stroke-width="1.2"/>
  <!-- add nodes at (140,260), (340,300), (540,260) as needed -->

  <!-- pill badge on a connection -->
  <rect x="218" y="110" width="90" height="22" rx="11" fill="var(--accent)" opacity=".9"/>
  <text x="263" y="125" text-anchor="middle" style="font-size:10px;fill:#fff;font-weight:600">Key stat</text>
</svg>
```

### Pattern 3 — Horizontal flow (process steps)

```html
<svg viewBox="0 0 680 100" style="font-family:var(--sans)">
  <rect x="20" y="20" width="120" height="40" rx="6" fill="var(--accent-light)" stroke="var(--accent)"/>
  <text x="80" y="45" text-anchor="middle" style="font-size:12px;font-weight:600;fill:var(--accent)">Step 1</text>
  <text x="80" y="78" text-anchor="middle" style="font-size:10px;fill:var(--muted)">Annotation</text>
  <text x="165" y="44" text-anchor="middle" style="font-size:16px;fill:var(--muted)">→</text>
  <rect x="185" y="20" width="120" height="40" rx="6" fill="var(--warn-light)" stroke="var(--warn)"/>
  <text x="245" y="45" text-anchor="middle" style="font-size:12px;font-weight:600;fill:var(--warn)">Step 2</text>
  <text x="330" y="44" text-anchor="middle" style="font-size:16px;fill:var(--muted)">→</text>
  <rect x="350" y="20" width="120" height="40" rx="6" fill="var(--positive-light)" stroke="var(--positive)"/>
  <text x="410" y="45" text-anchor="middle" style="font-size:12px;font-weight:600;fill:var(--positive)">Step 3</text>
  <text x="495" y="44" text-anchor="middle" style="font-size:16px;fill:var(--muted)">→</text>
  <rect x="515" y="20" width="140" height="40" rx="6" fill="var(--surface)" stroke="var(--border)"/>
  <text x="585" y="45" text-anchor="middle" style="font-size:12px;font-weight:600;fill:var(--text)">Output</text>
</svg>
```

### Pattern 4 — Block diagram (grouped layers)

```html
<svg viewBox="0 0 680 280" style="font-family:var(--sans)">
  <!-- dashed container = group -->
  <rect x="30" y="36" width="180" height="200" rx="12" fill="var(--accent-light)" stroke="var(--accent)" stroke-width="1" stroke-dasharray="6 3" opacity=".5"/>
  <text x="120" y="58" text-anchor="middle" style="font-size:12px;font-weight:700;fill:var(--accent)">Group A</text>
  <rect x="50" y="72" width="140" height="32" rx="5" fill="var(--surface)" stroke="var(--border)" stroke-width=".7"/>
  <text x="120" y="92" text-anchor="middle" style="font-size:12px;fill:var(--text)">Sub-component 1</text>
  <rect x="50" y="116" width="140" height="32" rx="5" fill="var(--surface)" stroke="var(--border)" stroke-width=".7"/>
  <text x="120" y="136" text-anchor="middle" style="font-size:12px;fill:var(--text)">Sub-component 2</text>

  <line x1="212" y1="136" x2="268" y2="136" stroke="var(--warn)" stroke-width="2.5"/>
  <text x="240" y="124" text-anchor="middle" style="font-size:10px;fill:var(--warn);font-weight:600">Connection</text>

  <rect x="270" y="36" width="180" height="200" rx="12" fill="var(--positive-light)" stroke="var(--positive)" stroke-width="1" stroke-dasharray="6 3" opacity=".5"/>
  <!-- Group B internals: same structure -->
</svg>
```

### Pattern 5 — Triangle / triad

```html
<svg viewBox="0 0 680 300" style="font-family:var(--sans)">
  <polygon points="340,32 120,260 560,260" fill="none" stroke="var(--border)" stroke-width="1.2" stroke-dasharray="6 3"/>
  <polygon points="340,80 200,230 480,230" fill="var(--accent-light)" opacity=".4" stroke="var(--accent)" stroke-width="1"/>
  <circle cx="340" cy="32" r="28" fill="var(--positive-light)" stroke="var(--positive)" stroke-width="1.5"/>
  <text x="340" y="37" text-anchor="middle" style="font-size:11px;font-weight:700;fill:var(--positive)">Factor A</text>
  <circle cx="120" cy="260" r="28" fill="var(--accent-light)" stroke="var(--accent)" stroke-width="1.5"/>
  <text x="120" y="265" text-anchor="middle" style="font-size:11px;font-weight:700;fill:var(--accent)">Factor B</text>
  <circle cx="560" cy="260" r="28" fill="var(--warn-light)" stroke="var(--warn)" stroke-width="1.5"/>
  <text x="560" y="265" text-anchor="middle" style="font-size:11px;font-weight:700;fill:var(--warn)">Factor C</text>
  <text x="340" y="170" text-anchor="middle" style="font-size:13px;font-weight:700;fill:var(--accent)">Subject</text>
  <text x="218" y="138" text-anchor="middle" style="font-size:10px;fill:var(--muted)" transform="rotate(-50 218 138)">Edge label AB</text>
</svg>
```

## Print / PDF notes

- `@page { size: A4; margin: 18mm 16mm; }` and `body { max-width: none; padding: 0; }` under `@media print`; the `.page` width becomes the printable area.
- Every card, chart, table row, callout and timeline item above carries `break-inside: avoid`; add `h2, h3 { break-after: avoid; }`.
- `-webkit-print-color-adjust: exact; print-color-adjust: exact;` on `body` so tints and badge fills survive.
- Chart.js: `animation: false`, fixed `.chart-box` height, render before capture (`await` fonts + one rAF). Charts on canvas can't read `var()` — resolve tokens via `getComputedStyle` as in §9.
- Responsive collapse for screen only: `@media (max-width: 600px) { .cmp-grid, .metric-grid, .risk-grid, .kpi-grid { grid-template-columns: 1fr; } }`.
