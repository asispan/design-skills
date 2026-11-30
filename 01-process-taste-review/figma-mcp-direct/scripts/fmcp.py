"""Minimal direct client for the Figma remote MCP (uses Hermes' stored OAuth token).
usage: fmcp.py list [tool] | fmcp.py res [uri] | fmcp.py call <tool> <json-args-file> [save_image_path]
Run with ~/.hermes/hermes-agent/venv/bin/python3 (mcp 2.x + httpx2)."""
import asyncio, json, os, sys, base64
import httpx2
from mcp import ClientSession
from mcp.client.streamable_http import streamable_http_client

URL = os.environ.get('FIGMA_MCP_URL', 'https://mcp.figma.com/mcp')
TOK = json.load(open(os.path.expanduser('~/.hermes/mcp-tokens/figma.json')))['access_token']

async def run(s):
    if sys.argv[1] == 'list':
        for t in (await s.list_tools()).tools:
            print('##', t.name, '::', (t.description or '')[:200].replace('\n', ' '))
            if len(sys.argv) > 2 and t.name == sys.argv[2]:
                print(t.description); print(json.dumps(t.input_schema, indent=1))
        return
    if sys.argv[1] == 'res':
        if len(sys.argv) < 3:
            for r in (await s.list_resources()).resources: print(r.uri, '::', r.name)
            return
        rr = await s.read_resource(sys.argv[2])
        for c in rr.contents: print(getattr(c, 'text', ''))
        return
    args = json.load(open(sys.argv[3]))
    res = await s.call_tool(sys.argv[2], args)
    for c in res.content:
        if getattr(c, 'text', None) is not None: print(c.text)
        else:
            print('[content]', c.type, getattr(c, 'mime_type', ''))
            if getattr(c, 'data', None) and len(sys.argv) > 4:
                open(sys.argv[4], 'wb').write(base64.b64decode(c.data)); print('saved', sys.argv[4])
    if res.is_error: print('IS_ERROR')

async def main():
    hdr = {} if '127.0.0.1' in URL else {'Authorization': f'Bearer {TOK}'}
    async with httpx2.AsyncClient(headers=hdr, timeout=httpx2.Timeout(120, read=600)) as hc:
        async with streamable_http_client(URL, http_client=hc) as streams:
            async with ClientSession(streams[0], streams[1]) as s:
                await s.initialize()
                await run(s)

asyncio.run(main())
