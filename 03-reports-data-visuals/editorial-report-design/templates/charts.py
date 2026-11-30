"""Inline-SVG chart primitives for the report. Pure functions: data in, SVG string out. Units are px inside a
viewBox; the <svg> is sized with width=100% so it scales to the column."""
from html import escape as e

TEAL, GOLD, NEUTRAL, INK, SUB, RULE = '#0D7680', '#C98A00', '#B3AAA2', '#33302E', '#66605A', '#D7B89C'


def ranked_bars(items, width=640, row_h=17, label_w=190, value_w=28, pad_top=4):
    """items: list of (label, value, colour, note). Horizontal ranked bars, label left, value right of bar."""
    n = len(items)
    h = pad_top + n * row_h + 4
    vmax = max(v for _, v, _, _ in items)
    bar_x0 = label_w + 8
    bar_w_max = width - bar_x0 - value_w - 6
    out = [f'<svg viewBox="0 0 {width} {h}" width="100%" style="display:block" xmlns="http://www.w3.org/2000/svg">']
    for i, (label, v, colour, note) in enumerate(items):
        y = pad_top + i * row_h
        cy = y + row_h / 2
        bw = max(2, bar_w_max * v / vmax)
        out.append(f'<text x="{label_w}" y="{cy + 3.5}" text-anchor="end" font-size="10" fill="{INK}">{e(label)}</text>')
        out.append(f'<rect x="{bar_x0}" y="{y + 3}" width="{bw:.1f}" height="{row_h - 6}" fill="{colour}"/>')
        out.append(f'<text x="{bar_x0 + bw + 5:.1f}" y="{cy + 3.5}" font-size="9.5" fill="{SUB}">{v}</text>')
        if note:
            out.append(f'<text x="{bar_x0 + bw + 22:.1f}" y="{cy + 3.5}" font-size="8.5" fill="{GOLD}" font-weight="600">{e(note)}</text>')
    # baseline
    out.append(f'<line x1="{bar_x0}" y1="{pad_top}" x2="{bar_x0}" y2="{h - 4}" stroke="{INK}" stroke-width="0.8"/>')
    out.append('</svg>')
    return ''.join(out)


def segmented_bar(segments, width=640, h=26, total_label=None):
    """segments: list of (label, value, colour). One 100% stacked bar with labels underneath."""
    total = sum(v for _, v, _ in segments)
    out = [f'<svg viewBox="0 0 {width} {h + 40}" width="100%" style="display:block" xmlns="http://www.w3.org/2000/svg">']
    x = 0.0
    for label, v, colour in segments:
        w = width * v / total
        out.append(f'<rect x="{x:.1f}" y="0" width="{w:.1f}" height="{h}" fill="{colour}"/>')
        if w > 40:
            fill = '#FFFFFF' if colour in (INK, TEAL, GOLD, '#4FA3A9') else INK
            out.append(f'<text x="{x + w / 2:.1f}" y="{h / 2 + 4}" text-anchor="middle" font-size="10" font-weight="600" fill="{fill}">{v}</text>')
        # label below, anchored at segment start (or centred if wide)
        last = (x + w) >= width - 0.5
        lx = x + (w / 2 if w > 90 else (w if last else 0))
        anchor = 'middle' if w > 90 else ('end' if last else 'start')
        tx = x + (w / 2 if w > 90 else (w - 1 if last else 1))
        out.append(f'<line x1="{tx:.1f}" y1="{h}" x2="{tx:.1f}" y2="{h + 8}" stroke="{RULE}" stroke-width="1"/>')
        out.append(f'<text x="{lx:.1f}" y="{h + 20}" text-anchor="{anchor}" font-size="9" fill="{SUB}">{e(label)}</text>')
        out.append(f'<text x="{lx:.1f}" y="{h + 32}" text-anchor="{anchor}" font-size="9" fill="{SUB}">{100 * v / total:.0f}%</text>')
        x += w
    out.append('</svg>')
    return ''.join(out)


def stacked_rows(rows, series_colours, width=640, row_h=16, label_w=190, pad_top=4):
    """rows: list of (label, [v1, v2, ...]). Horizontal stacked bars, one per row, absolute scale."""
    n = len(rows)
    h = pad_top + n * row_h + 4
    vmax = max(sum(vs) for _, vs in rows)
    bar_x0 = label_w + 8
    unit = (width - bar_x0 - 30) / vmax
    out = [f'<svg viewBox="0 0 {width} {h}" width="100%" style="display:block" xmlns="http://www.w3.org/2000/svg">']
    for i, (label, vs) in enumerate(rows):
        y = pad_top + i * row_h
        cy = y + row_h / 2
        out.append(f'<text x="{label_w}" y="{cy + 3.5}" text-anchor="end" font-size="10" fill="{INK}">{e(label)}</text>')
        x = bar_x0
        for v, c in zip(vs, series_colours):
            if v <= 0:
                continue
            w = unit * v
            out.append(f'<rect x="{x:.1f}" y="{y + 3}" width="{w - 1:.1f}" height="{row_h - 6}" fill="{c}"/>')
            x += w
        out.append(f'<text x="{x + 5:.1f}" y="{cy + 3.5}" font-size="9.5" fill="{SUB}">{sum(vs)}</text>')
    out.append(f'<line x1="{bar_x0}" y1="{pad_top}" x2="{bar_x0}" y2="{h - 4}" stroke="{INK}" stroke-width="0.8"/>')
    out.append('</svg>')
    return ''.join(out)


def legend(items):
    return '<div class="legend">' + ''.join(
        f'<span><i style="background:{c}"></i>{e(l)}</span>' for l, c in items) + '</div>'
