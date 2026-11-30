"""Build report.html (FT house style) from rows.json + content.json. Run: python3 build_ft.py"""
import json, os, re
from html import escape as e
from theme_ft import css
CSS = css("Recession-resilient industries \\2014 Indian listed plays")
import charts as ch

D = os.path.dirname(os.path.abspath(__file__))
rows = json.load(open(D + '/rows.json'))
content = json.load(open(D + '/content.json'))
rat, cav = content['rationale'], content['caveats']
inds = list(dict.fromkeys(r['industry'] for r in rows))
CC = {"Pawnbroking / Gold Loans", "Distressed Debt & Collections",
      "Repossessed-Asset Auction", "Insolvency & Bankruptcy Advisory"}
GROUPS = [
    ('Vice', ['Alcohol / Liquor', 'Tobacco', 'Gambling & Gaming'], ch.INK),
    ('Healthcare', ['Hospitals & Diagnostics', 'Pharmaceuticals'], ch.TEAL),
    ('Everyday consumption', ['Food & Staples FMCG', 'Value Retail & Groceries', 'Quick Service Restaurants', 'Pets & Kids'], '#4FA3A9'),
    ('Infrastructure, utilities & IT', ['Civil Engineering & Infrastructure', 'Utilities & Energy', 'IT Services'], ch.NEUTRAL),
    ('Low-cost services', ['Private Security & Guarding', 'Pest Control & Facility Services', 'Auto Spare Parts Aftermarket', 'Thrift / Refurbished Resale'], '#D9CFC4'),
    ('Counter-cyclical', sorted(CC), ch.GOLD),
]
GAPS = [('Self-storage / storage lockers',
         'No listed pure play and no REIT/SM-REIT holding self-storage. Leaders (SafeStorage, Self Storage India, BoxMySpace) are private. Grade-A warehousing names are not a substitute.'),
        ('Funeral / crematorium services',
         'Zero listed exposure on NSE, BSE or the SME boards. All operators (Anthyesti, Last Journey, Sukhant) are private.'),
        ('Apparel & general thrift retail',
         'No listed play. Indian re-commerce is listed only as refurbished electronics; second-hand clothing remains informal.'),
        ('Payday / subprime consumer lending',
         'No listed equivalent to the US payday lenders that boomed post-2008; RBI conduct rules and rate caps constrain the model.'),
        ('Pest control (standalone)',
         'Market leader Rentokil PCI is an unlisted JV. Listed exposure only via integrated facility-management bundlers.')]

count = {i: sum(1 for r in rows if r['industry'] == i) for i in inds}
n_proxy = sum(1 for r in rows if r['note'] and 'prox' in r['note'].lower())
n_sme = sum(1 for r in rows if r['note'] and re.search(r'SME|Emerge', r['note'], re.I))
n_cc = sum(count[i] for i in CC)
h = []
A = h.append

# ---------------- cover ----------------
A('<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Recession-resilient industries — Indian listed plays</title>'
  '<style>%s</style></head><body>' % CSS)
A('<div class="kicker"><span>Research note &middot; Indian equities</span><span>18 September 2026</span></div>')
A('<h1>Recession-resilient industries, and where they trade in India</h1>')
A('<p class="standfirst">Twenty industries named by operators who ran businesses through the 2008 crash, '
  'mapped to %d companies listed on the NSE and BSE &mdash; with the reasoning for each, and its limits.</p>' % len(rows))
A('<div class="finding"><span class="lead">Most of this list is defensive, not counter-cyclical.</span> '
  'Sixteen of the twenty sectors simply fall less than the market. Only four earn more <em>because</em> conditions worsen &mdash; '
  'gold loans, distressed-debt recovery, repossessed-asset auctions and insolvency advisory &mdash; and between them they account for '
  'just %d of the %d listed names. That distinction matters more than any sector label.</div>' % (n_cc, len(rows)))
A('<div class="figures">')
for n, l in [(len(inds), 'industries with at least one listed Indian company'), (len(rows), 'companies, every code verified against the exchange masters'),
             (n_cc, 'listed names that are genuinely counter-cyclical'), (len(GAPS), 'industries from the thread with no listed play at all')]:
    A('<div><div class="n">%s</div><div class="l">%s</div></div>' % (n, l))
A('</div>')

A('<p class="source-box"><strong>Where the industry list comes from.</strong> A r/Entrepreneur discussion, '
  '&ldquo;2008 Crash. What business booms in economy downturn?&rdquo;, in which business owners described what happened to their own firms. '
  'The industries are theirs. The Indian listed companies, exchange codes and the judgement of what actually transfers to India are this note&rsquo;s contribution.</p>')
# chart: pure plays vs proxies vs SME, per group
rows2 = []
for g, ii, _ in GROUPS:
    cos = [r for r in rows if r['industry'] in ii]
    sme = sum(1 for r in cos if r['note'] and re.search(r'SME|Emerge', r['note'], re.I))
    prox = sum(1 for r in cos if r['note'] and 'prox' in r['note'].lower() and not re.search(r'SME|Emerge', r['note'], re.I))
    rows2.append((g, [len(cos) - sme - prox, prox, sme]))
A('<figure><div class="figtitle">How directly the listed names express the theme</div>'
  '<div class="figsub">Companies per resilience group, by how directly they express the theme</div>')
A(ch.legend([('Pure play, main board', ch.TEAL), ('Proxy or partial exposure', ch.GOLD), ('SME board (thin liquidity)', ch.NEUTRAL)]))
A(ch.stacked_rows(rows2, [ch.TEAL, ch.GOLD, ch.NEUTRAL], row_h=16, label_w=205))
A('<figcaption>%d of %d names are proxies (the theme is one line of a larger business) and %d trade on the SME boards. '
  'Both are concentrated in the smaller, more interesting groups.</figcaption></figure>' % (n_proxy, len(rows), n_sme))
A('<div class="contents"><span>1</span> The listed universe &nbsp;&middot;&nbsp; <span>2</span> Every company and exchange code '
  '&nbsp;&middot;&nbsp; <span>3</span> Industry by industry: the 2008 evidence and the India read &nbsp;&middot;&nbsp; '
  '<span>4</span> Industries with no listed play &nbsp;&middot;&nbsp; <span>5</span> Six caveats before acting on this</div>')
A('<div class="byline">Prepared for the reader. Exchange codes verified on the date of preparation against the NSE equity &amp; SME masters '
  'and the BSE active-scrip list; companies that are proxies rather than pure plays are labelled as such throughout. Not investment advice.</div>')

# ---------------- 1. universe ----------------
A('<section class="page"><h2>1. The listed universe</h2>')
A('<p class="deck">Grouping the twenty industries by <em>why</em> they held up in 2008 shows where the Indian market actually offers exposure.</p>')
segs = [(g, sum(count[i] for i in ii), c) for g, ii, c in GROUPS]
A('<figure><div class="figtitle">Six ways to be recession-resilient, and how many listed names each offers</div>'
  '<div class="figsub">Companies by resilience mechanism, share of the %d-name universe</div>' % len(rows))
A(ch.segmented_bar(segs))
A('<figcaption>Vice, healthcare and everyday consumption are demand-inelastic. Infrastructure and utilities lean on state spending and regulated '
  'returns; IT services on dollar revenue. Low-cost services grow as customers trade down. Only the counter-cyclical group grows because of distress itself.</figcaption></figure>')
A('<p>The Indian market rewards the <em>defensive</em> half of the thesis generously and the <em>counter-cyclical</em> half hardly at all. '
  'Forty-seven of the %d companies sit in vice, healthcare and everyday consumption, where India adds structural support of its own: state excise revenue that protects '
  'liquor volumes, rising out-of-pocket health spending, a staples market still shifting to branded goods. The counter-cyclical group is different. Gold-loan NBFCs are its only '
  'deep, liquid expression; distressed-debt recovery, repossessed-asset auctions and insolvency advisory each resolve to two listed names, several of them proxies or '
  'SME-board listings. An investor who wants the part of this list that <em>benefits</em> from a downturn has fewer than ten Indian stocks to choose from.</p>' % len(rows))

# chart 1: listed depth by industry
items = sorted(((i, count[i]) for i in inds), key=lambda x: -x[1])
bars = [(i, c, ch.GOLD if i in CC else ch.TEAL, 'counter-cyclical' if i in CC else '') for i, c in items]
A('<figure><div class="figtitle">Listed depth is thinnest exactly where the counter-cyclical logic is strongest</div>'
  '<div class="figsub">Number of NSE/BSE-listed companies per industry</div>')
A(ch.ranked_bars(bars, row_h=13.5, label_w=205))
A('<figcaption>Source: NSE equity and Emerge SME masters, BSE active-scrip list, September 2026. '
  'Gold bars mark industries whose revenue rises in a downturn rather than merely holding up.</figcaption></figure>')

A('</section>')

# ---------------- 2. master table ----------------
A('<section class="page"><h2>2. Every company and exchange code</h2>')
A('<p class="deck">All %d companies across %d industries. A dash means the company is not listed on that exchange.</p>' % (len(rows), len(inds)))
A('<table><thead><tr><th style="width:31%">Company</th><th style="width:12%">NSE</th><th style="width:8%">BSE</th>'
  '<th style="width:15%">ISIN</th><th>Notes</th></tr></thead>')
for ind in inds:
    cos = [r for r in rows if r['industry'] == ind]
    tag = '<span class="cc">Counter-cyclical</span>' if ind in CC else ''
    A('<tbody class="grp"><tr class="group"><td colspan="5">%s<span class="n">%d listed</span>%s</td></tr>' % (e(ind), len(cos), tag))
    for r in cos:
        A('<tr><td class="hd">%s</td><td class="code">%s</td><td class="code">%s</td><td class="code dim">%s</td><td class="note">%s</td></tr>'
          % (e(r['company']), e(r['nse']) if r['nse'] else '<span class="dim">&mdash;</span>',
             e(r['bse']) if r['bse'] else '<span class="dim">&mdash;</span>', e(r['isin'] or ''), e(r['note'] or '')))
    A('</tbody>')
A('</table>')
A('<p class="tblnote">SME-board listings are flagged in the notes and carry materially thinner liquidity. The accompanying workbook '
  '<strong>India_Recession_Proof_Sectors.xlsx</strong> holds the same list with a per-industry summary sheet.</p>')
A('</section>')

# ---------------- 3. reasoning ----------------
A('<section class="page"><h2>3. Industry by industry</h2>')
A('<p class="deck">For each industry: what the 2008 operators actually observed, then whether that logic survives contact with India.</p>')
A('<div class="cols">')
for ind in inds:
    ev, india = rat[ind]
    cos = [r for r in rows if r['industry'] == ind]
    tag = '<span class="cc">Counter-cyclical</span>' if ind in CC else ''
    A('<div class="indblock"><h3>%s%s</h3>' % (e(ind), tag))
    A('<p><span class="runin">2008</span>%s</p>' % e(ev))
    A('<p><span class="runin">India</span>%s</p>' % e(india))
    names = ' &middot; '.join('<b>%s</b> <span class="code">%s</span>' % (e(c['company']), e(c['nse'] or ('BSE ' + c['bse']))) for c in cos)
    A('<div class="listed">%s</div></div>' % names)
A('</div></section>')

# ---------------- 4 + 5 ----------------
A('<section class="page"><h2>4. Industries with no listed play</h2>')
A('<p class="deck">Named in the thread, but not expressible through an Indian listed equity. Private-market or operating opportunities rather than portfolio ideas.</p>')
A('<table><thead><tr><th style="width:30%">Industry</th><th>Status in India</th></tr></thead><tbody>')
for a, b in GAPS:
    A('<tr><td class="hd">%s</td><td class="note" style="font-size:8.5pt">%s</td></tr>' % (e(a), e(b)))
A('</tbody></table>')
A('<h2 style="margin-top:26px">5. Six caveats before acting on this</h2>')
A('<p class="deck">This is a demand-durability screen. It is not a valuation view, and it says nothing about entry price.</p>')
for t, b in cav:
    A('<div class="cav"><b>%s.</b> %s</div>' % (e(t), e(b)))
A('<div class="passage"><strong>Method.</strong> Industries were taken from the source thread, not generated. Each candidate company was checked against the NSE '
  'equity master, the NSE Emerge SME master and the BSE active-scrip list, matched on ISIN where available; all %d entries resolved to at least one live '
  'exchange code. Two names in circulation were found stale and corrected: LTIMindtree now trades as <strong>LTM</strong>, and Gujarat Gas is now '
  '<strong>Gujarat Energy (GUJENERGY)</strong> following the GSPC-group amalgamation. <span style="color:var(--faint)">Prepared for the reader, 18 September 2026. Not investment advice.</span></div>' % len(rows))
A('</section></body></html>')

html = ''.join(h)
open(D + '/report.html', 'w').write(html)
print('html chars:', len(html), '| rows:', len(rows), '| industries:', len(inds), '| cc names:', n_cc, '| proxies:', n_proxy, '| sme:', n_sme)