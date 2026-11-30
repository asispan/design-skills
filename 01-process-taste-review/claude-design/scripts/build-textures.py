#!/usr/bin/env python3
"""Inline every image a deck's 3D layer uses into js/textures.js as data URLs
(WebGL can't read local files over file://; data URLs are same-origin).

Scans index.html for data-scene-params JSON: any "screen" value -> phone texture,
any "images" list -> wall texture. Images are looked up as assets/figma/<name>.webp.
Usage (from the deck folder): python3 build-textures.py   — needs cwebp.
Rerun whenever a scene's images change. Copy this script into the deck folder.
"""
import base64, html, json, pathlib, re, subprocess, tempfile

ROOT = pathlib.Path.cwd()
FIG = ROOT / "assets" / "figma"
MAX_W = {"phone": 540, "wall": 1400}
want = {}


def walk(p):
    if isinstance(p, dict):
        for k, v in p.items():
            if k == "screen" and isinstance(v, str):
                want[v] = "phone"
            elif k == "images" and isinstance(v, list):
                for n in v:
                    want.setdefault(n, "wall")
            else:
                walk(v)
    elif isinstance(p, list):
        for v in p:
            walk(v)


page = (ROOT / "index.html").read_text()
for m in re.finditer(r"data-scene-params='([^']*)'", page):
    walk(json.loads(html.unescape(m.group(1))))

out, total = {}, 0
with tempfile.TemporaryDirectory() as tmp:
    for name, kind in sorted(want.items()):
        src = FIG / f"{name}.webp"
        if not src.exists():
            print("missing:", src.name)
            continue
        dst = pathlib.Path(tmp) / src.name
        subprocess.run(["cwebp", "-quiet", "-q", "80", "-resize", str(MAX_W[kind]), "0", str(src), "-o", str(dst)], check=True)
        b = dst.read_bytes(); total += len(b)
        out[name] = "data:image/webp;base64," + base64.b64encode(b).decode()
(ROOT / "js" / "textures.js").write_text("window.LP_TEX = " + json.dumps(out) + ";\n")
print(f"{len(out)} textures, {total // 1024} KB -> js/textures.js")
