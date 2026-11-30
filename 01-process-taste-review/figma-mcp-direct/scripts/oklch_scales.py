#!/usr/bin/env python3
"""100-900 colour scales from brand colours, in OKLCH (even perceived-lightness steps).

usage: python3 oklch_scales.py families.json out.json
  families.json: [{"name": "Ultramarine", "base": "#2A3BD4", "role": "Action", "neutral_peak": null}, ...]
  neutral_peak: for near-greys (chroma < 0.03) the mid-scale chroma to reach (e.g. 0.024 warm sand,
  0.007 near-neutral) - without it, several warm neutrals produce identical grey scales.
out.json: per family {name, base, role, baseStep, oklch:[L,C,H], shades:[{step, hex, base, L}]}.

Rules baked in (why):
- The brand colour lands EXACTLY on the step nearest its lightness (marked base), so tokens stay true.
- Lightness ladder 100..900 = .965 .915 .845 .765 .675 .585 .495 .395 .275, re-spaced to pass through the base.
- Chroma tapers above L .9 (pale tints stay soft) and below L .42 (deep blues otherwise drift violet).
- Warm hues (40-100 deg) rotate up to +8 deg toward yellow on the light side; light ambers otherwise read peach.
- Out-of-gamut colours lose chroma by bisection, never hue.
"""
import json, math, sys

def _lin(c): return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
def _gam(c): return 12.92 * c if c <= 0.0031308 else 1.055 * c ** (1 / 2.4) - 0.055

def hex_to_oklch(h):
    r, g, b = (_lin(int(h[i:i + 2], 16) / 255) for i in (1, 3, 5))
    l = (0.4122214708 * r + 0.5363325363 * g + 0.0514459929 * b) ** (1 / 3)
    m = (0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b) ** (1 / 3)
    s = (0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b) ** (1 / 3)
    L = 0.2104542553 * l + 0.7936177850 * m - 0.0040720468 * s
    a = 1.9779984951 * l - 2.4285922050 * m + 0.4505937099 * s
    bb = 0.0259040371 * l + 0.7827717662 * m - 0.8086757660 * s
    return L, math.hypot(a, bb), math.degrees(math.atan2(bb, a)) % 360

def _rgb(L, C, H):
    a, b = C * math.cos(math.radians(H)), C * math.sin(math.radians(H))
    l = (L + 0.3963377774 * a + 0.2158037573 * b) ** 3
    m = (L - 0.1055613458 * a - 0.0638541728 * b) ** 3
    s = (L - 0.0894841775 * a - 1.2914855480 * b) ** 3
    return (4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * s,
            -1.2684380046 * l + 2.6097574011 * m - 0.3413193965 * s,
            -0.0041960863 * l - 0.7034186147 * m + 1.7076147010 * s)

def to_hex(L, C, H):
    ok = lambda c: all(-1e-6 <= x <= 1 + 1e-6 for x in _rgb(L, c, H))
    lo, hi = 0.0, C
    if not ok(hi):
        for _ in range(30):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if ok(mid) else (lo, mid)
        C = lo
    return "#" + "".join(f"{round(max(0, min(1, _gam(max(0, x)))) * 255):02X}" for x in _rgb(L, C, H))

STEPS = [100, 200, 300, 400, 500, 600, 700, 800, 900]
LADDER = [0.965, 0.915, 0.845, 0.765, 0.675, 0.585, 0.495, 0.395, 0.275]

def scale(f):
    base = f["base"].upper(); Lb, Cb, Hb = hex_to_oklch(base)
    k = min(range(9), key=lambda i: abs(LADDER[i] - Lb))
    if k == 0 and Lb > LADDER[1]:
        Ls = [Lb + (LADDER[-1] - Lb) * i / 8 for i in range(9)]
    elif k == 8:
        Ls = [LADDER[0] + (Lb - LADDER[0]) * i / 8 for i in range(9)]
    else:
        Ls = [LADDER[0] + (Lb - LADDER[0]) * i / k if i <= k else Lb + (LADDER[-1] - Lb) * (i - k) / (8 - k) for i in range(9)]
    shades = []
    for i, L in enumerate(Ls):
        if i == k:
            hx = base
        else:
            C = Cb * (1 - 0.3 * abs(i - k) / 8)
            if L > 0.9: C *= max(0.22, 1 - (L - 0.9) / 0.07 * 0.78)
            if L < 0.42: C *= max(0.55, L / 0.42)
            H = Hb + (8 * (k - i) / k if (i < k and 40 < Hb < 100) else 0)
            if Cb < 0.03 and f.get("neutral_peak"):
                C = Cb + (f["neutral_peak"] - Cb) * math.sin(math.pi * min(1, max(0, (0.97 - L) / 0.72)))
            hx = to_hex(L, C, H)
        shades.append({"step": STEPS[i], "hex": hx, "base": i == k, "L": round(L, 3)})
    return {**f, "base": base, "baseStep": STEPS[k], "oklch": [round(Lb, 3), round(Cb, 3), round(Hb, 1)], "shades": shades}

if __name__ == "__main__":
    out = [scale(f) for f in json.load(open(sys.argv[1]))]
    json.dump(out, open(sys.argv[2], "w"), indent=1)
    for f in out:
        print(f"{f['name']:12} base {f['base']} @ {f['baseStep']}  " + " ".join(s["hex"] for s in f["shades"]))
