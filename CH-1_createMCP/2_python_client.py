import os
import asyncio

from mcp.client.stdio import stdio_client
from mcp import ClientSession, StdioServerParameters

#path to the mcp server script
mcp_server_script = os.path.join((os.path.dirname(os.path.abspath(__file__))), "1_first_mcp_server.py")
print(mcp_server_script)

# Path to MCP server script
mcp_server_script = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "1_first_mcp_server.py"
)

print(mcp_server_script)

# Path to virtual environment python executable
venv_python = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    ".venv",
    "Scripts",
    "python.exe"
)

# Create server parameters
server_params = StdioServerParameters(
    command=venv_python,
    args=[mcp_server_script],
    env={}
)

# Create client session
async def main():
    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:

            await session.initialize()

            # Fetch tools
            tools = await session.list_tools()
            print("Tools available:", tools)

            #use the process tool
            result = await session.call_tool("process", arguments={"path":"/path/to/path"})
            print("Result from process tool:", result)


if __name__ == "__main__":
 asyncio.run(main())