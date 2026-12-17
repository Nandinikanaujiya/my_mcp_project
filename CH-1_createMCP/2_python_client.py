"""Chapter 1: Raw Python MCP client connecting to the Chapter 1 stdio server."""

import asyncio
import os
import sys

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


def _resolve_python() -> str:
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    candidates = [
        os.path.join(root, ".venv", "Scripts", "python.exe"),
        os.path.join(root, ".venv", "bin", "python"),
    ]
    for candidate in candidates:
        if os.path.isfile(candidate):
            return candidate
    return sys.executable


mcp_server_script = os.path.join(os.path.dirname(os.path.abspath(__file__)), "1_first_mcp_server.py")

server_params = StdioServerParameters(
    command=_resolve_python(),
    args=[mcp_server_script],
    env=os.environ.copy(),
)


async def main() -> None:
    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()

            tools = await session.list_tools()
            print("Tools available:", [t.name for t in tools.tools])

            fetch_result = await session.call_tool("fetch", arguments={"resource": "overview"})
            print("Result from fetch tool:", [c.text for c in fetch_result.content if hasattr(c, "text")])

            process_result = await session.call_tool("process", arguments={"path": "/data/sample.csv"})
            print("Result from process tool:", [c.text for c in process_result.content if hasattr(c, "text")])


if __name__ == "__main__":
    asyncio.run(main())
