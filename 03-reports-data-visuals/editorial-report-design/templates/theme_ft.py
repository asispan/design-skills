"""Financial Times house style — A4 print CSS. Fonts: Source Serif 4 (display+body), IBM Plex Sans (data)."""

CSS = r"""
@page { size: A4; margin: 18mm 17mm 20mm 17mm; background: #FFF1E5; }  /* full-bleed paper: literal hex, var() does not resolve in @page */
@page { @bottom-left  { content: "__FOOTER__";
                        font-family: "IBM Plex Sans"; font-size: 7.5pt; color: #8C8279; }
        @bottom-right { content: counter(page); font-family: "IBM Plex Sans"; font-size: 7.5pt; color: #8C8279; } }
@page :first { @bottom-left { content: none; } }

:root {
  --paper: #FFF1E5; --ink: #33302E; --head: #1A1A1A; --sub: #66605A; --faint: #8C8279;
  --rule: #D7B89C; --rule-soft: #EBD9C8; --red: #A6190D; --teal: #0D7680; --gold: #C98A00;
  --serif: "Source Serif 4", Georgia, serif; --sans: "IBM Plex Sans", "Helvetica Neue", Arial, sans-serif;
}
* { box-sizing: border-box; }
html { -webkit-print-color-adjust: exact; print-color-adjust: exact; }
body { background: transparent; }
body { font-family: var(--serif); font-size: 10pt; line-height: 1.55; color: var(--ink); margin: 0;
       -webkit-font-smoothing: antialiased; text-rendering: optimizeLegibility; font-kerning: normal; }
p { margin: 0 0 0.85em; text-wrap: pretty; }
strong { font-weight: 600; }

/* ---- cover ---- */
.kicker { font-family: var(--sans); font-size: 8.5pt; color: var(--sub); display: flex; justify-content: space-between;
          border-bottom: 1px solid var(--ink); padding-bottom: 6px; margin-bottom: 26px; }
h1 { font-size: 34pt; line-height: 1.08; font-weight: 600; letter-spacing: -0.02em; color: var(--head);
     margin: 0 0 14px; max-width: 150mm; }
.standfirst { font-size: 13.5pt; line-height: 1.4; color: var(--sub); margin: 0 0 20px; max-width: 150mm; }
.finding { border-top: 1px solid var(--ink); border-bottom: 1px solid var(--rule); padding: 12px 0 10px; margin: 0 0 22px;
           font-size: 11pt; line-height: 1.5; }
.finding .lead { font-weight: 600; color: var(--head); }
.byline { font-family: var(--sans); font-size: 7.5pt; color: var(--faint); line-height: 1.45; margin-top: 10px; }
.figures { display: flex; margin: 0 0 16px; }
.figures div { flex: 1; padding: 6px 12px 6px 0; border-right: 1px solid var(--rule); margin-right: 12px; }
.figures div:last-child { border-right: none; margin-right: 0; }
.figures .n { font-family: var(--serif); font-size: 22pt; font-weight: 600; color: var(--head); line-height: 1; letter-spacing: -0.015em; }
.figures .l { font-family: var(--sans); font-size: 8pt; color: var(--sub); margin-top: 4px; line-height: 1.35; }
.source-box { font-size: 9.5pt; color: var(--ink); margin: 0 0 10px; }
.contents { font-family: var(--sans); font-size: 8.5pt; color: var(--sub); }
.contents span { color: var(--ink); }

/* ---- figures / charts ---- */
figure { margin: 4px 0 14px; page-break-inside: avoid; }
figcaption { font-family: var(--sans); font-size: 8pt; color: var(--faint); margin-top: 6px; line-height: 1.4; }
.figtitle { font-family: var(--sans); font-size: 9.5pt; font-weight: 600; color: var(--head); margin: 0 0 2px; }
.figsub { font-family: var(--sans); font-size: 8pt; color: var(--sub); margin: 0 0 8px; }
svg text { font-family: "IBM Plex Sans", Arial, sans-serif; }
.legend { font-family: var(--sans); font-size: 8pt; color: var(--sub); display: flex; gap: 14px; margin: 0 0 6px; }
.legend i { display: inline-block; width: 10px; height: 10px; vertical-align: -1px; margin-right: 5px; }

/* ---- sections ---- */
section.page { page-break-before: always; }
h2 { font-size: 20pt; font-weight: 600; letter-spacing: -0.015em; line-height: 1.15; color: var(--head);
     margin: 0 0 6px; padding-top: 4px; border-top: 1px solid var(--ink); }
h2 + .deck { font-size: 10.5pt; color: var(--sub); margin: 0 0 14px; max-width: 140mm; }
h3 { font-family: var(--serif); font-size: 12pt; font-weight: 600; letter-spacing: -0.005em; line-height: 1.25;
     color: var(--head); margin: 0 0 4px; }
.cc { font-family: var(--sans); font-size: 7.5pt; font-weight: 600; color: var(--gold); margin-left: 6px;
      letter-spacing: 0.01em; white-space: nowrap; vertical-align: 1px; }
.runin { font-family: var(--sans); font-size: 8pt; font-weight: 600; color: var(--sub); margin-right: 4px; }
.listed { font-family: var(--sans); font-size: 8pt; color: var(--sub); line-height: 1.5; margin-top: 4px; }
.listed b { font-weight: 500; color: var(--ink); }
.listed .code { color: var(--faint); }
.indblock { break-inside: avoid; margin-bottom: 14px; padding-bottom: 12px; border-bottom: 1px solid var(--rule-soft); }
.indblock p { font-size: 9.5pt; line-height: 1.5; margin: 0 0 5px; }
.cols { columns: 2; column-gap: 9mm; column-rule: 1px solid var(--rule-soft); }
.cols .indblock:last-child { border-bottom: none; }

/* ---- tables ---- */
table { width: 100%; border-collapse: collapse; margin: 6px 0 14px; font-family: var(--sans); font-size: 8.5pt; }
thead { display: table-header-group; }
th { text-align: left; font-weight: 600; font-size: 8pt; color: var(--head); padding: 5px 8px 6px;
     border-bottom: 1.5px solid var(--ink); vertical-align: bottom; }
td { padding: 3.5px 8px; border-bottom: 1px solid var(--rule-soft); vertical-align: top; }
tr { page-break-inside: avoid; }
tbody.grp { page-break-inside: avoid; }
tr.group td { font-family: var(--serif); font-size: 10pt; font-weight: 600; color: var(--head);
              padding: 10px 8px 4px; border-bottom: 1px solid var(--rule); }
tr.group td .n { font-family: var(--sans); font-weight: 400; font-size: 8pt; color: var(--faint); margin-left: 6px; }
tr.group td .cc { margin-left: 8px; }
td.code { font-variant-numeric: tabular-nums; white-space: nowrap; color: var(--ink); }
td.note { color: var(--sub); font-size: 8pt; }
td.dim { color: var(--faint); }
td.hd { font-weight: 500; color: var(--head); }
.tblnote { font-family: var(--sans); font-size: 8pt; color: var(--faint); margin: -6px 0 14px; }

/* ---- caveats / passages ---- */
.cav { break-inside: avoid; margin-bottom: 10px; }
.cav b { font-weight: 600; color: var(--head); }
.passage { border-top: 1px solid var(--ink); border-bottom: 1px solid var(--rule); padding: 10px 0 8px; margin: 18px 0 10px; font-size: 9.5pt; }
.note { font-family: var(--sans); font-size: 8pt; color: var(--faint); border-top: 1px solid var(--rule-soft); padding-top: 8px; margin-top: 18px; }
.avoid { page-break-inside: avoid; }
"""


def css(footer: str) -> str:
    """Return the theme with the running footer text set (escape \" in footer)."""
    return CSS.replace("__FOOTER__", footer.replace('"', '\\"'))