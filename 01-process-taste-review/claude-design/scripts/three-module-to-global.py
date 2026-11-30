#!/usr/bin/env python3
"""Convert three.module.js (single-file builds, r150–r160) into a classic script
that sets window.THREE, so a deck works from file:// without ES modules.

Usage: python3 three-module-to-global.py vendor/three.module.js vendor/three.global.js
Get the source: curl -sL -o three.module.js https://unpkg.com/three@0.160.0/build/three.module.js
(r161+ split into three.core.js + imports; pin r160 for this converter.)
"""
import re, sys

src_path, out_path = sys.argv[1], sys.argv[2]
src = open(src_path).read()
blocks = list(re.finditer(r"\nexport\s*\{([^}]*)\};?\s*$", src))
if len(blocks) != 1 or re.search(r"^(import|export) ", src[: blocks[0].start()], re.M) or "import.meta" in src:
    sys.exit("unexpected module shape: expected one trailing export {...} and no imports")
pairs = []
for name in (n.strip() for n in blocks[0].group(1).split(",")):
    if not name:
        continue
    local, _, exported = name.partition(" as ")
    pairs.append(f"{(exported or local).strip()}: {local.strip()}")
body = src[: blocks[0].start()]
open(out_path, "w").write(
    "/* three.js converted to a classic script (window.THREE) for file:// use */\n"
    "window.THREE = (function () {\n" + body + "\nreturn { " + ", ".join(pairs) + " };\n})();\n"
)
print(f"{len(pairs)} exports -> {out_path}  (check: node --check {out_path})")
