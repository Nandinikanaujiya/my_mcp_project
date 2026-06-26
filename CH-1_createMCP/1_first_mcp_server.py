# from fastmcp import FastMCP

# mcp = FastMCP("data_fetch_server")

# @mcp.tool()
# async def fetch():
#     """use this tool to fetch data from a database"""
#     return {"data": "Hello, MCP!"}

# @mcp.tool()
# def process(path: str):
#     """use this tool to process the data"""
#     return {"data": "Data processed at path: " + path}

# if __name__ == "__main__":
#     # ✅ Add host and port explicitly
#     mcp.run(transport="sse", host="0.0.0.0", port=8000)

from fastmcp import FastMCP

mcp = FastMCP("FastMCP-b296")

@mcp.tool()
async def fetch():
    return {"data": "Hello MCP!"}

@mcp.tool()
def process(path: str):
    return f"Processing: {path}"

if __name__ == "__main__":
    mcp.run()