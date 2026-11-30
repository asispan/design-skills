"""Inline-SVG chart primitives for HTML -> headless-Chrome PDF reports.

Copy this file next to your report generator and import from it. Every function returns an
SVG string sized to the printed text column: viewBox coordinates with width="100%", which
scales correctly inside a ~180mm content column.

Conventions that keep charts legible in print:
  * axis labels 9px, segment labels 8.4px, value labels 9.5px bold
  * grey gridlines (#e6ecf2), no chart border, no shadows, no gradients
  * any chart with more than one line gets an explicit legend
  * series colours are the only saturated element on the page

See SKILL.md "Charts" for the reconciliation rule that governs stacked/waterfall charts.

This is a starting point, not a library. Render each chart once against both a large and a
small data range before shipping the report -- a chart that only looks right at one scale is
the defect most likely to survive a prose review.
"""

NAVY, ORANGE, GREEN, RED, GREY = "#0e2f4a", "#b4531f", "#0a7a4a", "#a32035", "#8494a4"
FONT = "-apple-system,Helvetica,Arial,sans-serif"


def inr(n, rupee=True):
    """Indian lakh/crore digit grouping: 5887223 -> '58,87,223'."""
    n = int(round(n))
    s = str(abs(n))
    if len(s) > 3:
        head, tail = s[:-3], s[-3:]
        parts = []
        while len(head) > 2:
            parts.insert(0, head[-2:])
            head = head[:-2]
        if head:
            parts.insert(0, head)
        s = ",".join(parts) + "," + tail
    return ("-" if n < 0 else "") + ("\u20b9" if rupee else "") + s


def lakh(n, dp=1):
    return f"{n / 1e5:,.{dp}f}L"


def _open(w, h):
    return (f'<svg viewBox="0 0 {w} {h}" width="100%" '
            f'xmlns="http://www.w3.org/2000/svg" font-family="{FONT}">')


def _legend(keys, x_end, y, size=9.0):
    """Right-aligned key row. keys = [(label, colour), ...]"""
    segw = [13 + 6.0 * len(lb) + 18 for lb, _ in keys]
    x = x_end - sum(segw) + 18
    out = []
    for (lb, c), sw in zip(keys, segw):
        out.append(f'<rect x="{x:.1f}" y="{y - 8}" width="9" height="9" fill="{c}"/>')
        out.append(f'<text x="{x + 13:.1f}" y="{y:.1f}" font-size="{size}" '
                   f'fill="#3d4b59">{lb}</text>')
        x += sw
    return out


def line_chart(series, ymin, ymax, ylab="", w=655, h=225, xlab="Yr"):
    """series = [(name, colour, [v0, v1, ... vn]), ...]  -- all the same length.

    Draws gridlines, polylines, point markers, end-point value labels and a legend.
    Callers are responsible for the legend being present when len(series) > 1.
    """
    n = len(series[0][2]) - 1
    L, R, T, B = 58, 640, 26, 182
    X = lambda i: L + i * (R - L) / n
    Y = lambda v: B - (v - ymin) / (ymax - ymin) * (B - T)
    s = [_open(w, h)]
    step = (ymax - ymin) / 5.0
    for k in range(6):
        v = ymin + k * step
        y = Y(v)
        s.append(f'<line x1="{L}" y1="{y:.1f}" x2="{R}" y2="{y:.1f}" '
                 f'stroke="#e6ecf2" stroke-width="1"/>')
        s.append(f'<text x="{L - 7}" y="{y + 3.2:.1f}" font-size="9" fill="{GREY}" '
                 f'text-anchor="end">{lakh(v, 0)}</text>')
    for i in range(n + 1):
        s.append(f'<text x="{X(i):.1f}" y="{B + 15}" font-size="9" fill="{GREY}" '
                 f'text-anchor="middle">{xlab} {i}</text>')
    for name, col, vals in series:
        pts = " ".join(f"{X(i):.1f},{Y(v):.1f}" for i, v in enumerate(vals))
        s.append(f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="2.6" '
                 f'stroke-linejoin="round"/>')
        for i, v in enumerate(vals):
            s.append(f'<circle cx="{X(i):.1f}" cy="{Y(v):.1f}" r="2.6" fill="#fff" '
                     f'stroke="{col}" stroke-width="1.6"/>')
    # end labels, nudged apart so two close series do not collide
    last = {cl: vals[-1] for _, cl, vals in series}
    for k, (y, col) in enumerate(sorted((Y(v), cl) for cl, v in last.items())):
        dy = -7 if k == 0 else 13
        s.append(f'<text x="{X(n) - 4:.1f}" y="{y + dy:.1f}" font-size="9.5" '
                 f'font-weight="700" fill="{col}" text-anchor="end">{lakh(last[col])}</text>')
    if ylab:
        s.append(f'<text x="{L}" y="{T - 14}" font-size="9" fill="{GREY}">{ylab}</text>')
    if len(series) > 1:
        s += _legend([(nm, cl) for nm, cl, _ in series], R, T - 14)
    s.append('</svg>')
    return "\n".join(s)


def grouped_bars(groups, names, colors, w=655, h=215):
    """groups = [(xlabel, [v1, v2, ...]), ...] ; one bar per position in the value list."""
    L, R, T, B = 58, 640, 24, 172
    ns = len(groups[0][1])
    vmax = max(max(v) for _, v in groups) * 1.06
    gw = (R - L) / len(groups)
    bw = gw * 0.78 / ns
    Y = lambda v: B - v / vmax * (B - T)
    s = [_open(w, h)]
    for k in range(6):
        v = vmax * k / 5.0
        y = Y(v)
        s.append(f'<line x1="{L}" y1="{y:.1f}" x2="{R}" y2="{y:.1f}" '
                 f'stroke="#e6ecf2" stroke-width="1"/>')
        s.append(f'<text x="{L - 7}" y="{y + 3.2:.1f}" font-size="9" fill="{GREY}" '
                 f'text-anchor="end">{lakh(v, 0)}</text>')
    for gi, (lab, vals) in enumerate(groups):
        gx = L + gi * gw + (gw - bw * ns) / 2
        for vi, v in enumerate(vals):
            x = gx + vi * bw
            s.append(f'<rect x="{x:.1f}" y="{Y(v):.1f}" width="{bw - 1.5:.1f}" '
                     f'height="{B - Y(v):.1f}" fill="{colors[vi]}"/>')
        s.append(f'<text x="{gx + bw * ns / 2:.1f}" y="{B + 15}" font-size="9" fill="{GREY}" '
                 f'text-anchor="middle">{lab}</text>')
    s += _legend(list(zip(names, colors)), R, T - 12)
    s.append('</svg>')
    return "\n".join(s)


def stacked_bars(rows, rowlabels, labels, colors, w=655, rowh=30, maxv=None):
    """rows = [[v1, v2, ...], ...] -- segments of one bar each.

    The row totals must reconcile to the gross figure quoted in the prose; see SKILL.md.
    """
    maxv = maxv or max(sum(r) for r in rows)
    L, R = 96, 640
    h = len(rows) * rowh + 34
    s = [_open(w, h)]
    for ri, row in enumerate(rows):
        y = 8 + ri * rowh
        x = L
        for vi, v in enumerate(row):
            wd = v / maxv * (R - L)
            s.append(f'<rect x="{x:.1f}" y="{y}" width="{max(0, wd):.1f}" height="15" '
                     f'fill="{colors[vi]}"/>')
            if wd > 26:  # shorter than this, the label is illegible -- leave it out
                s.append(f'<text x="{x + wd / 2:.1f}" y="{y + 11}" font-size="8.4" fill="#fff" '
                         f'text-anchor="middle">{v / 1e5:.1f}L</text>')
            x += wd
        s.append(f'<text x="{L - 6}" y="{y + 11.5}" font-size="9" fill="#12181f" '
                 f'text-anchor="end" font-weight="600">{rowlabels[ri]}</text>')
    s += _legend(list(zip(labels, colors)), R, h - 10, size=8.6)
    s.append('</svg>')
    return "\n".join(s)


def ranked_bars(rows, w=655, rowh=26, note_x=556):
    """Log-scale horizontal bars for comparing magnitudes across orders of magnitude.

    rows = [(label, value, display, note), ...]    e.g. ticket-size thresholds.
    Bar length is log10-scaled, so the axis compares orders of magnitude, not rupees -- say
    so in the caption. note_x is a fixed column: it is what stops the longest bar's value
    label from running off the page.
    """
    import math
    h = len(rows) * rowh + 26
    L, R = 128, 468
    s = [_open(w, h)]
    hi = math.log10(max(r[1] for r in rows))
    for i, (lab, val, disp, note) in enumerate(rows):
        y = 6 + i * rowh
        bw = (math.log10(max(val, 1)) / hi) * (R - L) if hi else 0
        col = NAVY if i == len(rows) - 1 else GREY
        s.append(f'<rect x="{L}" y="{y + 2}" width="{bw:.1f}" height="13" fill="{col}" rx="1.5"/>')
        s.append(f'<text x="{L - 8}" y="{y + 12}" font-size="9" fill="#12181f" '
                 f'text-anchor="end">{lab}</text>')
        s.append(f'<text x="{L + bw + 7:.1f}" y="{y + 12}" font-size="9" font-weight="700" '
                 f'fill="{col}">{disp}</text>')
        s.append(f'<text x="{note_x}" y="{y + 12}" font-size="8.2" fill="{GREY}">{note}</text>')
    s.append(f'<text x="{L - 8}" y="{h - 4}" font-size="8" fill="{GREY}" '
             f'text-anchor="end">log scale</text>')
    s.append('</svg>')
    return "\n".join(s)
