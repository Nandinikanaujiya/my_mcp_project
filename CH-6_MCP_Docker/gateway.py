"""Chapter 6: Containerized, workspace-sandboxed FastMCP Gateway."""

import os
from datetime import datetime, timezone

from fastmcp import FastMCP
from starlette.responses import JSONResponse

from agentic_terminal.tools import mcp as terminal_mcp

mcp = FastMCP("mcp-docker-gateway")
mcp.mount(terminal_mcp, namespace="terminal")


@mcp.custom_route("/health", methods=["GET"])
async def health_check(_request):
    return JSONResponse({"status": "ok", "service": "mcp-docker-gateway"})


@mcp.tool()
async def gateway_info() -> dict:
    """Return sandboxed Docker MCP Gateway status and workspace root."""
    tools = await mcp.list_tools()
    return {
        "gateway": "mcp-docker-gateway",
        "status": "healthy",
        "workspace_root": os.getenv("AGENTIC_TERMINAL_ROOT", os.getcwd()),
        "tool_count": len(tools),
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }


if __name__ == "__main__":
    host = os.getenv("MCP_HOST", "0.0.0.0")
    port = int(os.getenv("MCP_PORT", "8050"))
    mcp.run(transport="streamable-http", host=host, port=port)
