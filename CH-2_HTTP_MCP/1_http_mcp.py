"""Chapter 2: Streamable HTTP MCP server with a /health check endpoint."""

import os
from datetime import datetime, timezone

from fastmcp import FastMCP
from starlette.responses import JSONResponse

mcp = FastMCP("http-mcp-server")


@mcp.custom_route("/health", methods=["GET"])
async def health_check(_request):
    return JSONResponse({"status": "ok", "service": "http-mcp-server"})


@mcp.tool()
def search(query: str) -> str:
    """Search knowledge snippets for a query over HTTP MCP transport."""
    cleaned = query.strip()
    if not cleaned:
        raise ValueError("query must not be empty")
    return f"HTTP MCP search result for: {cleaned}"


@mcp.tool()
def server_info() -> dict:
    """Return runtime metadata for the Streamable HTTP MCP server."""
    return {
        "name": "http-mcp-server",
        "transport": "streamable-http",
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }


if __name__ == "__main__":
    host = os.getenv("MCP_HOST", "0.0.0.0")
    port = int(os.getenv("MCP_PORT", "8050"))
    mcp.run(transport="streamable-http", host=host, port=port)
