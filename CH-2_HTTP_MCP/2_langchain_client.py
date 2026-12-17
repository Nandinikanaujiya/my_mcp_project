"""Chapter 2: LangChain client connecting to both stdio and Streamable HTTP MCP servers."""

import asyncio
import os
import sys

from langchain_mcp_adapters.client import MultiServerMCPClient


def _resolve_python() -> str:
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    for candidate in (
        os.path.join(root, ".venv", "Scripts", "python.exe"),
        os.path.join(root, ".venv", "bin", "python"),
    ):
        if os.path.isfile(candidate):
            return candidate
    return sys.executable


mcp_server_script = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "CH-1_createMCP",
    "1_first_mcp_server.py",
)
http_url = os.getenv("MCP_HTTP_URL", "http://127.0.0.1:8050/mcp")


async def main() -> None:
    client = MultiServerMCPClient(
        {
            "data_fetch_mcp_stdio": {
                "transport": "stdio",
                "command": _resolve_python(),
                "args": [mcp_server_script],
            },
            "data_fetch_mcp_http": {
                "transport": "streamable-http",
                "url": http_url,
            },
        }
    )

    try:
        tools = await client.get_tools()
    except Exception as exc:
        print(f"Could not connect to HTTP MCP server at {http_url} ({exc}).")
        print("Start it first with: python CH-2_HTTP_MCP/1_http_mcp.py")
        return

    print("Tools Available:", [tool.name for tool in tools])


if __name__ == "__main__":
    asyncio.run(main())
