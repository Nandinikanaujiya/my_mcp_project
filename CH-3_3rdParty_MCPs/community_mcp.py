from langchain_mcp_adapters.client import MultiServerMCPClient
import asyncio


async def main():

    client = MultiServerMCPClient(
        {
            "data_fetch_mcp_stdio": {
                "transport": "stdio",
                "command": "uvx",
                "args": ["duckduckgo-mcp-server"]
            }
        }
    )

    # Get all available tools
    tools = await client.get_tools()

    # Print tool names
    for tool in tools:
        print("Available tool:", tool.name)

    # Find the search tool
    search_tool = next(
        (tool for tool in tools if tool.name == "search"),
        None
    )

    if search_tool is None:
        print("Search tool not found!")
        return

    # Call the tool
    result = await search_tool.ainvoke({
        "query": "What is the capital of France?"
    })

    print("\nTool Result:\n")
    print(result)


if __name__ == "__main__":
    asyncio.run(main())