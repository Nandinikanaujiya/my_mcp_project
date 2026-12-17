"""Chapter 3: Connects to a third-party MCP server (duckduckgo-mcp-server) via uvx."""

import asyncio
import shutil

from langchain_mcp_adapters.client import MultiServerMCPClient


async def main() -> None:
    if not shutil.which("uvx"):
        raise RuntimeError("uvx is required to run community MCP servers. Install uv first.")

    client = MultiServerMCPClient(
        {
            "duckduckgo_mcp": {
                "transport": "stdio",
                "command": "uvx",
                "args": ["duckduckgo-mcp-server"],
            }
        }
    )

    tools = await client.get_tools()
    print("Available tools:", [tool.name for tool in tools])

    search_tool = next((tool for tool in tools if tool.name == "search"), None)
    if search_tool is None:
        print("Search tool not found!")
        return

    result = await search_tool.ainvoke({"query": "What is the capital of France?"})
    print("\nTool Result:\n", result)


if __name__ == "__main__":
    asyncio.run(main())
