from langchain_mcp_adapters.client import MultiServerMCPClient
import asyncio

import os
#path to the mcp server script
mcp_server_script = os.path.join((os.path.dirname(os.path.abspath(__file__))), "1_first_mcp_server.py")

#path to the virtual environment python executable
venv_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), ".venv")
        


async def main():

    client = MultiServerMCPClient(
        {
            "data_fetch_mcp_stdio": {
                "transport": "stdio",
                "command": os.path.join(venv_path, "Scripts", "python.exe"),
                "args": [ str(mcp_server_script) ],
                
            }
        }
    )

    tools = await client.get_tools()

    print("Tools available:")
    print(tools)


if __name__ == "__main__":
    asyncio.run(main())