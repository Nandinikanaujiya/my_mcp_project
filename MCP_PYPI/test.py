"""Verify agentic_terminal MCP tool registration and basic invocation."""

import asyncio

from agentic_terminal.tools import mcp, python_code


async def _check() -> None:
    tools = await mcp.list_tools()
    print("Registered tools:", [t.name for t in tools])
    out = python_code("print(2 + 2)")
    print("python_code('print(2 + 2)') ->", out.strip())


if __name__ == "__main__":
    asyncio.run(_check())
