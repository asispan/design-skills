# Bulk image import — working recipe

Companion to the "Bulk assets" section of SKILL.md. Use when a file needs tens to hundreds of images, with or without captions.

## 1. Decide the tile first

Fix a tile size before generating anything, and make it uniform so the grid stays tidy. A workable elevation-tile spec:

- 264 px wide, image area 260 x 260, caption band below.
- Caption wraps to at most 3 lines of ~34 characters at 11 px.
- Index prefix in the layer name: `f"{i:04d} · {source} — {caption[:42]}"`.

The 264/260 ratio matters: an SVG tile whose width equals the picture width letterboxes cleanly with `preserveAspectRatio="xMidYMid meet"` on a light background rect.

## 2. Normalise before embedding

Base64 in an SVG costs ~33 % over the raw bytes, so a few hundred originals becomes hundreds of megabytes of payload. Downscale once, up front, to what the tile can actually show (a 260 px tile never needs more than ~1200 px), and re-encode to JPEG:

```python
limit = 1200 if museum else 850
subprocess.run(["sips","-Z",str(limit),src,"-s","format","jpeg","-s","formatOptions","72","--out",out])
```

`-Z` resizes the longest side; for images already under the limit just re-encode without `-Z`.

## 3. Tile SVG

```python
def make_svg(path, caption, idx, src):
    b64 = base64.b64encode(open(path,"rb").read()).decode()
    lines = wrap(caption, 34)[:3]
    h = 260 + 14 + len(lines)*15 + 6
    tspans = "".join(f'<tspan x="2" y="{274+i*15}">{html.escape(l)}</tspan>' for i,l in enumerate(lines))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
            f'width="264" height="{h}" viewBox="0 0 264 {h}">'
            f'<rect width="264" height="{h}" fill="#ffffff"/>'
            f'<rect width="264" height="260" fill="#f3f1ed"/>'
            f'<image x="0" y="0" width="264" height="260" preserveAspectRatio="xMidYMid meet" '
            f'xlink:href="data:image/jpeg;base64,{b64}"/>'
            f'<text font-family="Inter" font-size="11" fill="#3b3b3b">{tspans}</text></svg>')
```

Use only attributes — no CSS blocks — and a font family the target file already contains.

## 4. Uploader: MCP in, bytes out, state on disk

Run this with `~/.hermes/hermes-agent/venv/bin/python3`. It is resumable and time-budgeted so it can be re-run in bounded foreground passes.

```python
async with httpx2.AsyncClient(headers={"Authorization": f"Bearer {TOK}"}, timeout=httpx2.Timeout(120, read=900)) as hc:
    async with streamable_http_client(URL, http_client=hc) as streams:
        async with ClientSession(streams[0], streams[1]) as s:
            await s.initialize()
            while todo and time.time() - t0 < BUDGET:
                res = await s.call_tool("upload_assets", {"fileKey": KEY, "sessionId": SID,
                                           "currentPageId": PAGE, "count": n, "scaleMode": "FIT"})
                urls = [u["submitUrl"] for u in json.loads(re.search(r"\{.*\}", text, re.S).group(0))["uploads"]]
                files = {"file": (safe_name(it["name"]) + ".svg", open(it["svg"], "rb"), "image/svg+xml")}
                r = await hc.post(url, files=files)
```

Notes that cost time if missed:

- Parse the tool result text with `re.search(r"\{.*\}", text, re.S)` — the MCP wraps the JSON in prose.
- `safe_name` must strip non-ASCII (`·`, `—`): the multipart filename goes into an HTTP header, and an unparseable one makes Figma fall back to `image N`.
- Persist `index -> placedOnNodeId` after every batch; on restart skip those indices.
- A `"success":true` body carries `sizeBytes`, `contentType` and `placedOnNodeId`. Treat a missing `success` as a failure and leave that index in the todo set.

## 5. Trim and lay out in one `use_figma` call

Imports are unordered top-level nodes, so arrange them by name rather than by creation order:

```js
const keep = [ /* indices, ascending */ ];
const keepSet = new Set(keep);
for (const c of [...page.children]) {
  if (c.name.indexOf('MyBoard — ') === 0) { c.remove(); continue; }   // idempotent rebuild
  const m = /^(\d{4}) - /.exec(c.name);
  if (!m) continue;
  if (keepSet.has(+m[1])) kept.push({i: +m[1], n: c}); else c.remove();
}
kept.sort((a,b) => a.i - b.i);
kept.forEach((k, idx) => { cont.appendChild(k.n);
  k.n.x = (idx % COLS) * PITCHX;
  k.n.y = HEAD + Math.floor(idx / COLS) * PITCHY; });
```

Use a fixed row pitch a little larger than the tallest tile so a ragged caption depth does not overlap the next row. Return the kept ids and the first/last tile geometry, and assert the count equals the keep list — that check catches a dropped import before the user does.

## 6. QA loop

Do not finish on a successful import. Take `get_screenshot` of the assembled frame (or of one tile to prove captions render), then run it through a vision critique asking specifically about overlap, clipping and legibility. Fix the generator and re-import — the tile names are stable, so a full regenerate-and-replace is one upload plus one trim call.

For very large frames the screenshot comes back scaled (a 10 000 px gallery returns ~145 px wide). Screenshot an individual tile, or a single row's worth of nodes, instead of the whole assembly.
