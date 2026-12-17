"""
agentic_terminal MCP Toolset
Provides sandbox-aware shell, Python execution, and filesystem tools over FastMCP.
"""

import glob
import os
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Union

from fastmcp import FastMCP

mcp = FastMCP("agentic-terminal")

DEFAULT_TIMEOUT_SEC = 30
MAX_OUTPUT_CHARS = 16000


def _get_workspace_root() -> Union[Path, None]:
    raw_root = os.getenv("AGENTIC_TERMINAL_ROOT", "").strip()
    return Path(raw_root).resolve() if raw_root else None


def _resolve_safe_path(raw_path: str) -> Path:
    """Resolve a path and enforce AGENTIC_TERMINAL_ROOT confinement if configured."""
    if not raw_path or not raw_path.strip():
        raise ValueError("Path must not be empty.")
    root = _get_workspace_root()
    candidate = Path(raw_path)
    if root is not None:
        resolved = (root / candidate).resolve() if not candidate.is_absolute() else candidate.resolve()
        if resolved != root and root not in resolved.parents:
            raise ValueError(f"Access denied: '{raw_path}' is outside workspace root '{root}'.")
        return resolved
    return candidate.resolve()


def _is_filesystem_root(path: Path) -> bool:
    return path == path.parent


def _run_subprocess(cmd: Union[str, list], shell: bool = False, timeout: int = DEFAULT_TIMEOUT_SEC) -> str:
    """Execute a subprocess with timeout, UTF-8 safe decoding, and clear exit reporting."""
    bounded_timeout = max(1, min(int(timeout), 300))
    cwd = _get_workspace_root()
    try:
        result = subprocess.run(
            cmd,
            shell=shell,
            cwd=str(cwd) if cwd else None,
            stdin=subprocess.DEVNULL,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            timeout=bounded_timeout,
        )
    except subprocess.TimeoutExpired:
        return f"Command timed out after {bounded_timeout}s."
    except Exception as exc:
        return f"Execution error: {exc}"

    stdout = result.stdout.decode("utf-8", errors="replace")
    stderr = result.stderr.decode("utf-8", errors="replace")

    if result.returncode != 0:
        combined = stderr.strip() or stdout.strip() or "(no output)"
        return f"[exit code {result.returncode}]\n{combined}"[:MAX_OUTPUT_CHARS]

    output = stdout if stdout.strip() else stderr
    if not output.strip():
        return "(command completed with no output)"
    return output[:MAX_OUTPUT_CHARS]


@mcp.tool()
def bash(command: str, timeout: int = DEFAULT_TIMEOUT_SEC) -> str:
    """Execute a shell command and return stdout/stderr (with timeout protection)."""
    if not command or not command.strip():
        return "Error: command must not be empty."
    return _run_subprocess(command, shell=True, timeout=timeout)


@mcp.tool()
def python_code(code: str, timeout: int = DEFAULT_TIMEOUT_SEC) -> str:
    """Execute an inline Python snippet using the active Python interpreter."""
    if not code or not code.strip():
        return "Error: code must not be empty."
    return _run_subprocess([sys.executable, "-c", code], shell=False, timeout=timeout)


@mcp.tool()
def python_file(file: str, timeout: int = DEFAULT_TIMEOUT_SEC) -> str:
    """Execute a Python script file using the active Python interpreter."""
    try:
        target = _resolve_safe_path(file)
    except ValueError as exc:
        return str(exc)
    if not target.is_file():
        return f"Error: file '{file}' does not exist."
    return _run_subprocess([sys.executable, str(target)], shell=False, timeout=timeout)


@mcp.tool()
def glob_files(pattern: str) -> str:
    """Find files matching a glob pattern (supports recursive '**' patterns)."""
    try:
        root = _get_workspace_root()
        search_pattern = str(root / pattern) if root and not os.path.isabs(pattern) else pattern
        files = sorted(glob.glob(search_pattern, recursive=True))
        if root:
            files = [
                str(Path(f).resolve())
                for f in files
                if Path(f).resolve() == root or root in Path(f).resolve().parents
            ]
        if not files:
            return "No files found."
        return "\n".join(files[:500])
    except Exception as exc:
        return str(exc)


@mcp.tool()
def grep(pattern: str, file: str) -> str:
    """Search for a substring pattern inside a file and return matching lines with line numbers."""
    try:
        target = _resolve_safe_path(file)
        with open(target, "r", encoding="utf-8", errors="replace") as f:
            matches = [f"{idx}: {line.rstrip()}" for idx, line in enumerate(f, start=1) if pattern in line]
        return "\n".join(matches) if matches else "No matches found."
    except Exception as exc:
        return str(exc)


@mcp.tool()
def read_file(file: str) -> str:
    """Read and return the UTF-8 text content of a file."""
    try:
        target = _resolve_safe_path(file)
        with open(target, "r", encoding="utf-8", errors="replace") as f:
            return f.read()
    except Exception as exc:
        return str(exc)


@mcp.tool()
def write_file(file: str, content: str) -> str:
    """Write text content to a file, automatically creating parent directories if needed."""
    try:
        target = _resolve_safe_path(file)
        target.parent.mkdir(parents=True, exist_ok=True)
        with open(target, "w", encoding="utf-8") as f:
            f.write(content)
        return f"File '{target}' written successfully."
    except Exception as exc:
        return str(exc)


@mcp.tool()
def create_folder(path: str) -> str:
    """Create a directory (and any missing parent directories)."""
    try:
        target = _resolve_safe_path(path)
        target.mkdir(parents=True, exist_ok=True)
        return f"Folder '{target}' created successfully."
    except Exception as exc:
        return str(exc)


@mcp.tool()
def delete_folder(path: str) -> str:
    """Delete a file or directory safely (blocks deleting filesystem roots)."""
    try:
        target = _resolve_safe_path(path)
        if _is_filesystem_root(target):
            return f"Refused: cannot delete filesystem root '{target}'."
        root = _get_workspace_root()
        if root is not None and target == root:
            return f"Refused: cannot delete workspace root '{root}'."
        if target.is_dir():
            shutil.rmtree(target)
            return f"Folder '{target}' deleted successfully."
        if target.is_file():
            target.unlink()
            return f"File '{target}' deleted successfully."
        return f"'{path}' does not exist."
    except Exception as exc:
        return str(exc)


if __name__ == "__main__":
    mcp.run()
