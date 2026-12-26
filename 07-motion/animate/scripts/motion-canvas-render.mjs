#!/usr/bin/env node
// Headless Motion Canvas render: drive the editor's own Render button.
// Motion Canvas 3.x has no render CLI; the editor IS the renderer.
//
// Usage (inside a Motion Canvas project, with `npx vite --port 9000` running):
//   npm i playwright-core
//   node motion-canvas-render.mjs [http://localhost:9000/] [--wait 120]
// Output: frames (or an MP4 if the FFmpeg exporter is selected in Video Settings)
// land in ./output/<project>/. Verified 16 Dec 2026, Motion Canvas 3.17.2: 85 PNGs for a 1.4 s scene at 60 fps.
import { readdirSync, existsSync } from 'node:fs';
import { resolve } from 'node:path';
import { pathToFileURL } from 'node:url';
import { createRequire } from 'node:module';

// Resolve playwright-core from the project (cwd), not from this skill folder.
const { chromium } = createRequire(pathToFileURL(resolve(process.cwd(), 'noop.js')))('playwright-core');

const url = process.argv[2]?.startsWith('http') ? process.argv[2] : 'http://localhost:9000/';
const waitIdx = process.argv.indexOf('--wait');
const maxWait = waitIdx > 0 ? Number(process.argv[waitIdx + 1]) : 120;
const count = () => (existsSync('output') ? readdirSync('output', { recursive: true }).length : 0);

const b = await chromium.launch({ executablePath: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome' });
const p = await (await b.newContext({ viewport: { width: 1400, height: 900 } })).newPage();
p.on('pageerror', (e) => console.error('pageerror', e.message));
await p.goto(url, { waitUntil: 'networkidle', timeout: 60000 });
await p.getByRole('button', { name: /^render$/i }).first().click();

// Done when the output folder stops growing for 3 s.
let last = -1, stable = 0;
for (let s = 0; s < maxWait && stable < 3; s++) {
  await p.waitForTimeout(1000);
  const n = count();
  stable = n === last && n > 0 ? stable + 1 : 0;
  last = n;
}
console.log(`${last} files in ./output`);
await b.close();
process.exit(0);
