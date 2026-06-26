# my_mcp_project

`my_mcp_project` is an educational project designed to demonstrate how to build, test, package, and deploy servers and clients using the **Model Context Protocol (MCP)**. 

MCP is an open standard that enables AI models to connect securely and bidirectionally with data sources, local filesystems, and execution environments.

---

## 📂 Project Structure

* **`CH-1_createMCP/`**: Exposes a basic local MCP server over standard input/output (stdio) transport. Includes raw Python clients and LangChain clients.
* **`CH-2_HTTP_MCP/`**: Starts an MCP server using Server-Sent Events (SSE) / HTTP (`streamable-http`) on port `8050` and connects clients over the network.
* **`CH-3_3rdParty_MCPs/`**: Integrates third-party MCP servers (like `duckduckgo-mcp-server` using `uvx`) and directly calls API clients (like Tavily Search).
* **`CH-4_PyPI_MCP/`**: Uses `uvx` to download and run the locally packaged `agentic_terminal` toolset.
* **`CH-5_MCP_Gateway/`**: Implements a simple gateway server.
* **`CH-6_MCP_Docker/`**: Packages the gateway server inside a sandboxed Docker container, exposing it on port `8050`.
* **`MCP_PYPI/`**: Source folder for the custom `agentic_terminal` package (terminal execution, filesystem manipulations) built using `setuptools`.

---

## ⚙️ How to Run

Before running the scripts, make sure you activate the virtual environment and install the dependencies:
```bash
pip install -r requirements.txt
```

### 1. Chapter 1 (stdio Transport)
To run the python client, which starts the stdio server automatically as a background process:
```bash
python CH-1_createMCP/2_python_client.py
```

### 2. Chapter 2 (HTTP/SSE Transport)
1. **Start the HTTP server** in one terminal:
   ```bash
   python CH-2_HTTP_MCP/1_http_mcp.py
   ```
2. **Run the client** in another terminal to fetch tools from both stdio and HTTP endpoints:
   ```bash
   python CH-2_HTTP_MCP/2_langchain_client.py
   ```

### 3. Chapter 3 (Third-Party Integrations)
To run the client that dynamically launches the community `duckduckgo-mcp-server` and runs search queries:
```bash
python CH-3_3rdParty_MCPs/community_mcp.py
```

### 4. FastMCP Dev Web Inspector
To interactively test, debug, and monitor your MCP server inside your browser:
```bash
fastmcp dev inspector CH-1_createMCP/1_first_mcp_server.py
```
Open the generated link (e.g., `http://localhost:6274/?MCP_PROXY_AUTH_TOKEN=...`) in your web browser.

---

## 🛠️ Custom Package (`agentic_terminal`)
The folder `MCP_PYPI` contains a package that exposes system tool integrations to LLMs:
* **`bash`**: Executes shell commands.
* **`python_code` / `python_file`**: Interprets Python code.
* **`read_file` / `write_file` / `delete_folder`**: Performs filesystem actions.

To install it locally in editable mode:
```bash
cd MCP_PYPI
pip install -e .
```
Verify the installation by running the test script:
```bash
python test.py
```
