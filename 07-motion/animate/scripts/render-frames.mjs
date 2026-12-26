#!/usr/bin/env node
// Render a page whose animation is a pure function of time into numbered PNG frames.
//
// Usage:
//   npm i playwright-core
//   node render-frames.mjs page.html --out frames --fps 30 --dur 4 --w 1080 --h 1080 [--scale 2] [--root DIR] [--chrome PATH]
//
// Contract the page must satisfy:
//   window.__frame = (t) => { ... }   // t in seconds, sets the entire scene
//   window.__ready = true             // set after document.fonts.ready and the first draw
//
// A local page is served from localhost, limited to --root (default: the page's folder), so
// scripts it loads can't read other files on the machine. Use --root if it needs ../assets.
//
// --chrome defaults to the machine's installed Google Chrome, because playwright-core ships
// no browsers. Pass --chrome bundled to use a downloaded Playwright Chromium instead.
import { randomUUID } from 'node:crypto';
import { mkdirSync, readFileSync, readdirSync, realpathSync, rmSync } from 'node:fs';
import { createServer } from 'node:http';
import { dirname, extname, relative, resolve, sep } from 'node:path';
import { pathToFileURL } from 'node:url';
import { createRequire } from 'node:module';

// playwright-core is resolved from the project you're rendering in, not from this skill's
// folder, so the skill script can run against any checkout that has it installed.
let chromium;
try {
  chromium = (await import('playwright-core')).chromium;
} catch {
  try {
    chromium = createRequire(pathToFileURL(resolve(process.cwd(), 'noop.js')))('playwright-core').chromium;
  } catch {
    console.error('playwright-core not found. Run `npm i playwright-core` in the project you render from.');
    process.exit(1);
  }
}

const args = process.argv.slice(2);
const page = args[0];
const opt = { out: 'frames', fps: 30, dur: 4, w: 1080, h: 1080, scale: 2, chrome: '', root: '' };
for (let i = 1; i < args.length; i += 2) {
  const k = args[i].replace(/^--/, '');
  opt[k] = isNaN(Number(args[i + 1])) ? args[i + 1] : Number(args[i + 1]);
}
if (!page) {
  console.error('usage: node render-frames.mjs page.html --out frames --fps 30 --dur 4');
  process.exit(1);
}

for (const k of ['fps', 'dur', 'w', 'h', 'scale']) {
  if (!Number.isFinite(opt[k]) || opt[k] <= 0) {
    console.error(`--${k} must be a positive number`);
    process.exit(1);
  }
}
const total = Math.round(opt.dur * opt.fps);
if (total < 1) {
  console.error('--dur times --fps gives no frames');
  process.exit(1);
}

const outDir = resolve(String(opt.out));
mkdirSync(outDir, { recursive: true });
// Drop frames from an earlier render, or ffmpeg would append a longer one's tail.
for (const f of readdirSync(outDir)) if (/^f_\d{4,}\.png$/.test(f)) rmSync(resolve(outDir, f));

const TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.mjs': 'text/javascript', '.css': 'text/css',
  '.json': 'application/json', '.svg': 'image/svg+xml', '.png': 'image/png', '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg',
  '.webp': 'image/webp', '.gif': 'image/gif', '.woff2': 'font/woff2', '.woff': 'font/woff', '.ttf': 'font/ttf',
  '.otf': 'font/otf', '.wasm': 'application/wasm' };
const token = randomUUID(); // per-run cookie, so other users on this machine can't read the served folder
let url = page, server;
if (!/^https?:/.test(page)) {
  const file = realpathSync(resolve(page));
  const root = realpathSync(opt.root ? resolve(String(opt.root)) : dirname(file));
  if (!file.startsWith(root + sep)) {
    console.error('the page must be inside --root');
    process.exit(1);
  }
  server = createServer((req, res) => {
    try {
      if (req.headers.cookie !== `render=${token}`) throw new Error('no token');
      const path = decodeURIComponent(new URL(req.url, 'http://localhost').pathname);
      const target = realpathSync(resolve(root, '.' + path)); // follows symlinks before the check
      if (!target.startsWith(root + sep)) throw new Error('outside root');
      const body = readFileSync(target);
      res.writeHead(200, { 'content-type': TYPES[extname(target).toLowerCase()] ?? 'application/octet-stream' });
      res.end(body);
    } catch {
      res.writeHead(404).end();
    }
  });
  await new Promise((ok) => server.listen(0, '127.0.0.1', ok));
  const path = relative(root, file).split(sep).map(encodeURIComponent).join('/');
  url = `http://127.0.0.1:${server.address().port}/${path}`;
}

const launchOpts = { args: ['--force-color-profile=srgb'] };
launchOpts.executablePath =
  opt.chrome || '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
if (opt.chrome === 'bundled') delete launchOpts.executablePath;

const browser = await chromium.launch(launchOpts);
const ctx = await browser.newContext({
  viewport: { width: opt.w, height: opt.h },
  deviceScaleFactor: opt.scale,
});
if (server) await ctx.addCookies([{ name: 'render', value: token, domain: '127.0.0.1', path: '/', httpOnly: true, sameSite: 'Strict' }]);
const p = await ctx.newPage();
await p.goto(url, { waitUntil: 'load' });
await p.waitForFunction('window.__ready === true', null, { timeout: 20000 });

const started = Date.now();
for (let f = 0; f < total; f++) {
  const t = f / opt.fps;
  // Discard the return value: anime.js / Motion / GSAP controls are thenables, and
  // page.evaluate would await them until the animation "completes" (never, when paused).
  await p.evaluate((tt) => { window.__frame(tt); }, t);
  await p.screenshot({ path: `${outDir}/f_${String(f).padStart(4, '0')}.png` });
  if (f % 30 === 0) {
    process.stdout.write(`frame ${f}/${total} ${((Date.now() - started) / 1000).toFixed(1)}s\n`);
  }
}
const secs = (Date.now() - started) / 1000;
await browser.close();
server?.close();
console.log(
  `${total} frames in ${secs.toFixed(1)}s (${((secs / total) * 1000).toFixed(0)} ms/frame) -> ${outDir}`
);
