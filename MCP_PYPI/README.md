# agentic_terminal

An MCP (Model Context Protocol) package built with **FastMCP** that equips AI agents with safe terminal, Python execution, and filesystem inspection tools.

## Tools

| Tool | Description |
|---|---|
| `bash(command, timeout=30)` | Execute shell commands with bounded timeout and safe output decoding |
| `python_code(code, timeout=30)` | Run inline Python code via `sys.executable` |
| `python_file(file, timeout=30)` | Execute a Python script file |
| `glob_files(pattern)` | Match files recursively (`**`) |
| `grep(pattern, file)` | Search lines in a file with line numbers |
| `read_file(file)` | Read UTF-8 text files |
| `write_file(file, content)` | Write files (auto-creating parent directories) |
| `create_folder(path)` | Create directories recursively |
| `delete_folder(path)` | Delete a file or folder safely |

## Workspace Confinement

Set `AGENTIC_TERMINAL_ROOT=/path/to/workspace` to confine file and command operations to a specific directory and block path traversal (`../`).

## Installation & Quick Check

```bash
cd MCP_PYPI
pip install -e .
python test.py
```
