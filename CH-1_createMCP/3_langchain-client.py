"""Chapter 1: LangChain MultiServerMCPClient connecting via stdio."""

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


mcp_server_script = os.path.join(os.path.dirname(os.path.abspath(__file__)), "1_first_mcp_server.py")


async def main() -> None:
    client = MultiServerMCPClient(
        {
            "data_fetch_mcp_stdio": {
                "transport": "stdio",
                "command": _resolve_python(),
                "args": [mcp_server_script],
            }
        }
    )

    tools = await client.get_tools()
    print("Tools available:", [tool.name for tool in tools])

    process_tool = next((t for t in tools if t.name == "process"), None)
    if process_tool:
        output = await process_tool.ainvoke({"path": "/data/langchain-input.csv"})
        print("Sample invocation:", output)


if __name__ == "__main__":
    asyncio.run(main())
