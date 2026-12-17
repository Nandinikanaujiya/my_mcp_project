"""Chapter 1: Basic local MCP server over stdio transport."""

from datetime import datetime, timezone
from fastmcp import FastMCP

mcp = FastMCP("data-fetch-server")


@mcp.tool()
async def fetch(resource: str = "overview") -> dict:
    """Fetch structured sample data for a given resource name from the MCP server."""
    sample_records = {
        "overview": {
            "server": "data-fetch-server",
            "status": "healthy",
            "records_available": 3,
            "timestamp": datetime.now(timezone.utc).isoformat(),
        },
        "users": {"count": 42, "active": 38},
        "metrics": {"latency_ms": 12.4, "uptime_pct": 99.98},
    }
    return {
        "resource": resource,
        "data": sample_records.get(resource, {"message": f"Hello MCP! Requested '{resource}'."}),
    }


@mcp.tool()
def process(path: str) -> str:
    """Validate and process a dataset or file path."""
    cleaned = path.strip()
    if not cleaned:
        raise ValueError("path must not be empty")
    return f"Processing: {cleaned}"


if __name__ == "__main__":
    mcp.run(transport="stdio")
