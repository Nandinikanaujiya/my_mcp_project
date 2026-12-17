"""Chapter 5: Composable FastMCP Gateway aggregating sub-servers over Streamable HTTP."""

import argparse
import os
from datetime import datetime, timezone

from fastmcp import FastMCP
from starlette.responses import JSONResponse

from agentic_terminal.tools import mcp as terminal_mcp

mcp = FastMCP("mcp-gateway")
mcp.mount(terminal_mcp, namespace="terminal")


@mcp.custom_route("/health", methods=["GET"])
async def health_check(_request):
    return JSONResponse({"status": "ok", "service": "mcp-gateway"})


@mcp.tool()
async def gateway_status() -> dict:
    """Return gateway health, mounted namespaces, and registered tool count."""
    tools = await mcp.list_tools()
    return {
        "gateway": "mcp-gateway",
        "status": "healthy",
        "mounted_namespaces": ["terminal"],
        "tool_count": len(tools),
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run the composable FastMCP Gateway")
    parser.add_argument(
        "--transport",
        choices=["streamable-http", "stdio"],
        default=os.getenv("MCP_TRANSPORT", "streamable-http"),
    )
    parser.add_argument("--host", default=os.getenv("MCP_HOST", "0.0.0.0"))
    parser.add_argument("--port", type=int, default=int(os.getenv("MCP_PORT", "8050")))
    args = parser.parse_args()

    if args.transport == "stdio":
        mcp.run(transport="stdio")
    else:
        mcp.run(transport="streamable-http", host=args.host, port=args.port)
