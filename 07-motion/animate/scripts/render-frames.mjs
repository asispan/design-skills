#!/usr/bin/env node
// Render a page whose animation is a pure function of time into numbered PNG frames.
//
// Usage:
//   npm i playwright-core
//   node render-frames.mjs page.html --out frames --fps 30 --dur 4 --w 1080 --h 1080 [--scale 2] [--chrome PATH]
//
// Contract the page must satisfy:
//   window.__frame = (t) => { ... }   // t in seconds, sets the entire scene
//   window.__ready = true             // set after document.fonts.ready and the first draw
//
// --chrome defaults to the machine's installed Google Chrome, because playwright-core ships
// no browsers. Pass --chrome bundled to use a downloaded Playwright Chromium instead.
import { mkdirSync } from 'node:fs';
import { resolve } from 'node:path';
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
const opt = { out: 'frames', fps: 30, dur: 4, w: 1080, h: 1080, scale: 2, chrome: '' };
for (let i = 1; i < args.length; i += 2) {
  const k = args[i].replace(/^--/, '');
  opt[k] = isNaN(Number(args[i + 1])) ? args[i + 1] : Number(args[i + 1]);
}
if (!page) {
  console.error('usage: node render-frames.mjs page.html --out frames --fps 30 --dur 4');
  process.exit(1);
}

const outDir = resolve(opt.out);
mkdirSync(outDir, { recursive: true });
const url = /^https?:/.test(page) ? page : pathToFileURL(resolve(page)).href;
const total = Math.round(opt.dur * opt.fps);

const launchOpts = { args: ['--allow-file-access-from-files', '--force-color-profile=srgb'] };
launchOpts.executablePath =
  opt.chrome || '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
if (opt.chrome === 'bundled') delete launchOpts.executablePath;

const browser = await chromium.launch(launchOpts);
const ctx = await browser.newContext({
  viewport: { width: opt.w, height: opt.h },
  deviceScaleFactor: opt.scale,
});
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
console.log(
  `${total} frames in ${secs.toFixed(1)}s (${((secs / total) * 1000).toFixed(0)} ms/frame) -> ${outDir}`
);
