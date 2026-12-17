"""Chapter 4: LangChain client connecting to the local agentic_terminal MCP package."""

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


async def main() -> None:
    client = MultiServerMCPClient(
        {
            "agentic_terminal": {
                "transport": "stdio",
                "command": _resolve_python(),
                "args": ["-m", "agentic_terminal.main"],
            }
        }
    )

    tools = await client.get_tools()
    print("Available tools:", [tool.name for tool in tools])

    py_tool = next((tool for tool in tools if tool.name == "python_code"), None)
    if py_tool is None:
        print("python_code tool not found!")
        return

    result = await py_tool.ainvoke({"code": "print('Hello from agentic_terminal MCP!')"})
    print("\nTool Result:\n", result)


if __name__ == "__main__":
    asyncio.run(main())
