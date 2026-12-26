#!/usr/bin/env node
// Headless Motion Canvas render: drive the editor's own Render button.
// Motion Canvas 3.x has no render CLI; the editor IS the renderer.
//
// Usage (inside a Motion Canvas project, with `npx vite --port 9000` running):
//   npm i playwright-core
//   node motion-canvas-render.mjs [http://localhost:9000/] [--wait 120] [--chrome PATH]
// Output: frames (or an MP4 if the FFmpeg exporter is selected in Video Settings)
// land in ./output/<project>/. Verified 16 Dec 2026, Motion Canvas 3.17.2: 85 PNGs for a 1.4 s scene at 60 fps.
import { readdirSync, existsSync, statSync } from 'node:fs';
import { resolve } from 'node:path';
import { pathToFileURL } from 'node:url';
import { createRequire } from 'node:module';

// Resolve playwright-core from the project (cwd), not from this skill folder.
const { chromium } = createRequire(pathToFileURL(resolve(process.cwd(), 'noop.js')))('playwright-core');

const url = process.argv[2]?.startsWith('http') ? process.argv[2] : 'http://localhost:9000/';
const waitIdx = process.argv.indexOf('--wait');
const maxWait = waitIdx > 0 ? Number(process.argv[waitIdx + 1]) : 120;
const chromeIdx = process.argv.indexOf('--chrome');
const chrome = chromeIdx > 0 ? process.argv[chromeIdx + 1] : '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
if (!Number.isFinite(maxWait) || maxWait <= 0) {
  console.error('--wait must be a positive number of seconds');
  process.exit(1);
}
// Only files written by this run count; ./output may hold earlier renders.
const written = (since) => (existsSync('output') ? readdirSync('output', { recursive: true }) : [])
  .map((f) => statSync(resolve('output', f))).filter((s) => s.isFile() && s.mtimeMs >= since).length;

const b = await chromium.launch({ executablePath: chrome });
const p = await (await b.newContext({ viewport: { width: 1400, height: 900 } })).newPage();
p.on('pageerror', (e) => console.error('pageerror', e.message));
await p.goto(url, { waitUntil: 'networkidle', timeout: 60000 });
const button = (name) => p.getByRole('button', { name }).first();
const started = Date.now();
await button(/^render$/i).click();

// The editor swaps Render for Abort while it works, and back when it is done.
let error = '';
try {
  await button(/^abort$/i).waitFor({ timeout: 10000 });
  await button(/^render$/i).waitFor({ timeout: maxWait * 1000 });
} catch {
  error = `render did not start or finish within ${maxWait} s`;
}
const n = written(started);
if (!error && n === 0) error = 'render finished but wrote no files';
await b.close();
if (error) {
  console.error(`FAILED: ${error} (${n} files written)`);
  process.exit(1);
}
console.log(`${n} files written to ./output`);
