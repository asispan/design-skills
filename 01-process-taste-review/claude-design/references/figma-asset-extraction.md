# Pulling design assets out of a Figma file

Use the hosted Figma connector (`connectors__figma__*` via tool_search → tool_describe → tool_call). If it returns CONNECTION_REQUIRED, call `manage_connections(action=connect, connectors=["figma"])` and retry.

1. **Map the file**: `GET_FILE_JSON(file_key, depth=2)` — file key is the segment after `/design/`. Output is large (spills to disk); parse it in execute_code: `data['nodes']` is a list of pages, each with `children` carrying `id,type,name,bounds`. Print page → top-level frames/sections with sizes to pick what to render.
2. **Drill into sections** with `GET_FILE_NODES(ids=..., depth=1)`; child frame names are often the real state labels ("Overdue · MITC signed", "Only PayLater — not whitelisted for BBPS") — reuse them as captions instead of inventing copy.
3. **Render**: `RENDER_IMAGES_OF_FILE_NODES(ids="a:b,c:d", scale=…)` batched (~20 ids/call; one scale per call): phone frames at scale 2, 16:9 slides at 0.6, huge sections at ~0.35. Returns S3 URLs.
4. **Download in parallel** (ThreadPoolExecutor + `curl -sL --retry 3`), check size >1 KB and retry missing ones (S3 occasionally returns nothing first try), then `cwebp -q 86` and delete the PNG (~5× smaller). Name files by meaning (`final-dues.webp`, `profile-only-paylater.webp`), not node ids.
5. Vision-check a few renders (cover, a section, an exploration board) to learn the brand palette and what the file actually contains before writing the story.

6. **Component-level renders.** When a slide shows a module (status cards, partner shelves, an explore section), don't render the whole 360×800+ phone. Use `GET_FILE_JSON(ids=<frame>, depth=1)` to find the named sub-frame (e.g. "Partner Section", a card container) and render that at scale 2–3. It stays crisp at slide size and doesn't need a phone shell. For thin elements inside a full-phone render, such as a status strip at the top of home, `ffmpeg -vf crop=iw:ih*0.105:0:ih*0.088` works. Vision-check one stacked sheet of the crops for clipping.
7. **Copy comes from TEXT nodes, not vision.** Call `GET_FILE_JSON(ids=...)` without depth, walk the tree for `type=='TEXT'`, and dedupe in order. That gives exact headlines, amounts and CTAs per card for captions and urgency labels. Images loaded with vision_analyze get stripped from context after the turn, so write down anything you read from an image straight away.

Notes
- A Figma URL's `node-id=8342-84800` is node id `8342:84800`. Running web_extract on figma.com URLs only returns Figma's marketing page, so ignore that and use the connector.
- Sections render with their grey section fill and tiny phones; for slides prefer the child frames.
- A design file is not a case study: it has screens, not problem/impact copy. Use its artifacts as evidence and leave narrative/metrics as flagged placeholders.
