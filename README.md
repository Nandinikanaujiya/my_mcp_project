# my_mcp_project

A hands-on, production-hardened **Model Context Protocol (MCP)** engineering suite built with **FastMCP**, **MCP Python SDK**, **LangChain MCP Adapters**, and **Docker** — demonstrating stdio servers, Streamable HTTP transport, third-party tool integrations, custom PyPI packaging (`agentic_terminal`), composable MCP Gateways, and containerized sandbox execution.

**Interactive Showcase:** https://nandinikanaujiya.github.io/my_mcp_project/

---

## Project Structure

| Module | Purpose |
|---|---|
| `CH-1_createMCP/` | Local `stdio` MCP server (`fetch`, `process`) with raw MCP `ClientSession` and LangChain clients |
| `CH-2_HTTP_MCP/` | Streamable HTTP MCP server on port `8050` with `/health` check and multi-server LangChain client |
| `CH-3_3rdParty_MCPs/` | Third-party MCP integration (`duckduckgo-mcp-server` via `uvx`) and Tavily Search API client |
| `CH-4_PyPI_MCP/` | Inspects and invokes the locally packaged `agentic_terminal` MCP server |
| `CH-5_MCP_Gateway/` | Composable **FastMCP Gateway** mounting `agentic_terminal` under `terminal_*` with `/health` & `gateway_status` |
| `CH-6_MCP_Docker/` | Non-root, workspace-sandboxed Dockerized MCP Gateway (`Dockerfile` + `docker-compose.yml`) |
| `MCP_PYPI/` | Installable `agentic_terminal` package with timeout-bounded execution and `AGENTIC_TERMINAL_ROOT` path confinement |
| `tests/` | Automated unit and end-to-end stdio/gateway MCP integration tests |

---

## Quick Start

### 1. Install Dependencies & Local Package

```bash
pip install -r requirements.txt
pip install -e ./MCP_PYPI
```

### 2. Run Automated Tests

```bash
python -m unittest discover -s tests -v
```

### 3. Chapter Walkthroughs

- **Chapter 1 (stdio MCP)**
  ```bash
  python CH-1_createMCP/2_python_client.py
  python CH-1_createMCP/3_langchain-client.py
  ```
- **Chapter 2 (Streamable HTTP MCP)**
  ```bash
  # Terminal 1
  python CH-2_HTTP_MCP/1_http_mcp.py
  # Terminal 2
  python CH-2_HTTP_MCP/2_langchain_client.py
  ```
- **Chapter 4 (`agentic_terminal` Package)**
  ```bash
  python CH-4_PyPI_MCP/1_test_package.py
  python CH-4_PyPI_MCP/2_client.py
  ```
- **Chapter 5 (Composable MCP Gateway)**
  ```bash
  python CH-5_MCP_Gateway/gateway.py
  # Health probe: GET http://127.0.0.1:8050/health
  ```
- **Chapter 6 (Docker Sandboxed Gateway)**
  ```bash
  cd CH-6_MCP_Docker
  docker compose up --build
  ```

---

## Security & Reliability Features in `agentic_terminal`

- **Workspace Path Confinement (`AGENTIC_TERMINAL_ROOT`)**: Prevents path traversal (`../`) outside the configured workspace root.
- **Root Deletion Protection**: Explicitly refuses deleting filesystem or workspace roots.
- **Bounded Subprocess Execution**: Configurable timeout (`30s` default) and UTF-8 safe decoding (`errors="replace"`).
