# /// script
# requires-python = ">=3.10"
# dependencies = ["mcp==1.29.0"]
# ///
"""Discover Konfirmu tools and call the public service-limits tool."""
import asyncio
import json

from mcp import ClientSession
from mcp.client.streamable_http import streamable_http_client

ENDPOINT = "https://mcp.2-29-155-209.sslip.io/mcp"
TOOL = "konfirmu_limites"


async def first_call() -> dict:
    async with streamable_http_client(ENDPOINT, terminate_on_close=False) as (rx, tx, _):
        async with ClientSession(rx, tx) as session:
            server = await session.initialize()
            page = await session.list_tools()
            names = [tool.name for tool in page.tools]
            while page.nextCursor:
                page = await session.list_tools(cursor=page.nextCursor)
                names.extend(tool.name for tool in page.tools)
            if TOOL not in names:
                raise RuntimeError(f"The server did not advertise {TOOL}")
            result = await session.call_tool(TOOL, arguments={})
            if result.isError or not result.content:
                raise RuntimeError("The service-limits call failed or returned empty content")
            content = result.content[0]
            if content.type != "text":
                raise RuntimeError("Unexpected service-limits format")
            limits = json.loads(content.text)
            if limits.get("ok") is not True:
                raise RuntimeError("The service did not confirm success")
            return {
                "server": server.serverInfo.name,
                "protocol": server.protocolVersion,
                "tools": names,
                "service_limits": limits,
            }


if __name__ == "__main__":
    outcome = asyncio.run(asyncio.wait_for(first_call(), timeout=30))
    print(json.dumps(outcome, ensure_ascii=False, indent=2))
