// use_figma body: dump a frame's layout + typography relative to the frame. Set FRAME_NAME first.
const FRAME_NAME = 'CHANGE ME';
const root = figma.currentPage.findOne(n => n.name === FRAME_NAME && n.type === 'FRAME');
const r2 = v => Math.round(v * 100) / 100;
const col = f => { const s = f && f.find && f.find(x => x.type === 'SOLID' && x.visible !== false); if (!s) return null; const h = n => Math.round(n * 255).toString(16).padStart(2, '0'); return '#' + h(s.color.r) + h(s.color.g) + h(s.color.b); };
const out = [];
function walk(n, depth) {
  const t = n.absoluteTransform, rx = root.absoluteTransform;
  const e = {id: n.id, name: n.name, type: n.type, d: depth, x: r2(t[0][2] - rx[0][2]), y: r2(t[1][2] - rx[1][2]), w: r2(n.width), h: r2(n.height), rot: r2(n.rotation || 0)};
  if ('fills' in n && n.fills !== figma.mixed) e.fill = col(n.fills);
  if ('cornerRadius' in n && n.cornerRadius !== figma.mixed && n.cornerRadius) e.r = n.cornerRadius;
  if (n.type === 'TEXT') {
    e.chars = n.characters; e.align = n.textAlignHorizontal;
    e.segs = n.getStyledTextSegments(['fontName','fontSize','fills','lineHeight','letterSpacing','textCase']).map(s => ({t: s.characters, f: s.fontName.family + '|' + s.fontName.style, sz: s.fontSize, c: col(s.fills), lh: s.lineHeight.unit === 'PIXELS' ? s.lineHeight.value : s.lineHeight.unit, ls: s.letterSpacing.unit === 'PIXELS' ? s.letterSpacing.value : 0, tc: s.textCase}));
  }
  if (n.type === 'VECTOR') e.vfill = col(n.fills);
  out.push(e);
  if ('children' in n && n.type !== 'VECTOR') for (const c of n.children) walk(c, depth + 1);
}
walk(root, 0);
return {nodes: out};
