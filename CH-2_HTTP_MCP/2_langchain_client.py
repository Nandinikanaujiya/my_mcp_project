from langchain_mcp_adapters.client import MultiServerMCPClient
import asyncio
import os

# path to the MCP server script
mcp_server_script = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "CH-1_createMCP",
    "1_first_mcp_server.py"
)

# path to the virtual environment
venv_path = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    ".venv"
)


async def main():

    # create an instance of the MultiServerMCPClient
    client = MultiServerMCPClient(

        {

            "data_fetch_mcp_stdio": {
                "transport": "stdio",

                "command": os.path.join(
                    venv_path,
                    "Scripts",
                    "python.exe"
                ),

                "args": [str(mcp_server_script)],
            },   # <-- IMPORTANT COMMA

            # MCP Server Config (HTTP)
            "data_fetch_mcp_http": {

                "transport": "streamable-http",

                "url": "http://127.0.0.1:8050/mcp",

            }
        }

    )

    tools = await client.get_tools()

    print("Tools Available:")
    print(tools)


if __name__ == "__main__":
    asyncio.run(main())