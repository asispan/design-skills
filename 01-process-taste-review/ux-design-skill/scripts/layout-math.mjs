// Layout math helpers. Copy the function you need; run `node layout-math.mjs` to self-test.
import { fileURLToPath } from "node:url";

// Nested corners: inner radius, and the gap you actually see on the 45° diagonal.
export const innerRadius = (outer, pad) => Math.max(0, outer - pad);
export const cornerGap = (outer, inner, pad) =>
  pad * Math.SQRT2 - (outer - inner) * (Math.SQRT2 - 1);

// Segmented ring with round caps. `gap` is the visible gap, all in px.
// A round cap adds stroke/2 past each end, so the drawn arc must be shorter by `stroke`.
export function ringSegments({ n, r, stroke, gap }) {
  const slot = (2 * Math.PI * r) / n;
  const len = slot - gap - stroke;
  if (len <= 0) throw new Error("segments too short: use fewer, a thinner stroke or butt caps");
  return Array.from({ length: n }, (_, i) => {
    const mid = ((i + 0.5) * slot) / r - Math.PI / 2;
    return { start: mid - len / 2 / r, end: mid + len / 2 / r };
  });
}

// Overnight ranges: position hours on a 24h axis that starts at `cut` (12 = noon).
export function spanOnAxis(startH, endH, cut = 12) {
  const at = (h) => (((h - cut) % 24) + 24) % 24;
  const left = at(startH);
  const width = (((endH - startH) % 24) + 24) % 24;
  return { left: left / 24, width: width / 24, broken: left + width > 24 };
}

// Portrait crop: move, scale and level a photo so both eyes land on shared points.
// Eyes in source px; result maps source -> avatar px as CSS matrix(a,b,c,d,e,f), origin 0 0.
export function alignEyes([lx, ly], [rx, ry], size, { eyeY = 0.43, eyeGap = 0.31 } = {}) {
  const dx = rx - lx, dy = ry - ly;
  const s = (size * eyeGap) / Math.hypot(dx, dy);
  const t = -Math.atan2(dy, dx);
  const a = s * Math.cos(t), b = s * Math.sin(t);
  const mx = (lx + rx) / 2, my = (ly + ry) / 2;
  return [a, b, -b, a, size / 2 - (a * mx - b * my), size * eyeY - (b * mx + a * my)];
}

// QR quiet zone: padding in px around a code drawn `codePx` wide with `modules` per side.
export const qrQuietZone = (codePx, modules) => (codePx / modules) * 4;

// Monotone cubic (Fritsch-Carlson) sampler: never leaves the range of neighbouring points.
// Needs 2+ finite points, equal-length arrays and strictly increasing x.
export function monotone(xs, ys) {
  const n = xs.length, d = [], m = [];
  if (n < 2 || ys.length !== n) throw new Error("monotone: need 2+ points and equal-length arrays");
  if (![...xs, ...ys].every(Number.isFinite) || xs.some((x, i) => i && x <= xs[i - 1]))
    throw new Error("monotone: values must be finite and x strictly increasing");
  for (let i = 0; i < n - 1; i++) d.push((ys[i + 1] - ys[i]) / (xs[i + 1] - xs[i]));
  m[0] = d[0]; m[n - 1] = d[n - 2];
  for (let i = 1; i < n - 1; i++) m[i] = d[i - 1] * d[i] <= 0 ? 0 : (d[i - 1] + d[i]) / 2;
  for (let i = 0; i < n - 1; i++) {
    if (d[i] === 0) { m[i] = m[i + 1] = 0; continue; }
    const h = Math.hypot(m[i] / d[i], m[i + 1] / d[i]);
    if (h > 3) { m[i] *= 3 / h; m[i + 1] *= 3 / h; }
  }
  return (x) => {
    let i = 0; while (i < n - 2 && x > xs[i + 1]) i++;
    const h = xs[i + 1] - xs[i], t = (x - xs[i]) / h, t2 = t * t, t3 = t2 * t;
    return (2*t3-3*t2+1)*ys[i] + (t3-2*t2+t)*h*m[i] + (-2*t3+3*t2)*ys[i+1] + (t3-t2)*h*m[i+1];
  };
}

if (process.argv[1] === fileURLToPath(import.meta.url)) {
  const near = (a, b, e = 0.05) => { if (!(Math.abs(a - b) <= e)) throw new Error(`${a} != ${b}`); };
  near(cornerGap(48, innerRadius(48, 12), 12), 12);
  near(cornerGap(48, 48, 12), 16.97);
  const o = { n: 12, r: 100, stroke: 16, gap: 6 }, seg = ringSegments(o);
  near((seg[1].start - seg[0].end) * o.r - o.stroke, 6);
  const night = spanOnAxis(22, 6), cut0 = spanOnAxis(22, 6, 0);
  if (night.broken || !cut0.broken) throw new Error("axis cut");
  near(night.width * 24, 8);
  const [a, b, c, d, e, f] = alignEyes([120, 210], [190, 180], 80);
  const p = (x, y) => [a * x + c * y + e, b * x + d * y + f];
  near(p(120, 210)[0], 27.6); near(p(190, 180)[0], 52.4);
  near(p(120, 210)[1], 34.4); near(p(190, 180)[1], 34.4);
  near(qrQuietZone(250, 25), 40);
  const xs = [9, 10, 11, 12, 13, 14, 15], ys = [8, 12, 28, 28, 12, 16, 20], g = monotone(xs, ys);
  let hi = 0; for (let x = 9; x <= 15; x += 0.01) hi = Math.max(hi, g(x));
  near(hi, 28, 1e-6);
  xs.forEach((x, i) => near(g(x), ys[i], 1e-9));
  for (const bad of [[[1], [2]], [[1, 1], [2, 3]], [[1, 2], [3]]]) {
    let threw = false; try { monotone(...bad); } catch { threw = true; }
    if (!threw) throw new Error("monotone accepted bad input");
  }
  console.log("ok: radius, ring, overnight axis, eyes, QR, monotone");
}
