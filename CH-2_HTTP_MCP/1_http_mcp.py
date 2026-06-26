from fastmcp import FastMCP

mcp = FastMCP("ddg_mcp")

@mcp.tool()
def search(query: str):
    return f"Searching DuckDuckGo for: {query}"

if __name__ == "__main__":
    mcp.run(
        transport="streamable-http",
        host="0.0.0.0",
        port=8050
    )