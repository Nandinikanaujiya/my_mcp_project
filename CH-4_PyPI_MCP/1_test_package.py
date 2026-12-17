"""Chapter 4: Verifies the locally packaged agentic_terminal MCP server."""

import argparse
import asyncio

from agentic_terminal.tools import mcp


async def _inspect() -> None:
    tools = await mcp.list_tools()
    print("Registered agentic_terminal tools:", [t.name for t in tools])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Test or run agentic_terminal MCP server")
    parser.add_argument("--serve", action="store_true", help="Run the stdio MCP server")
    args = parser.parse_args()
    if args.serve:
        mcp.run(transport="stdio")
    else:
        asyncio.run(_inspect())
