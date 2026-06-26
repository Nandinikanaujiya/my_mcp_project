import subprocess
import os
import shutil
import glob

from fastmcp import FastMCP

# Create MCP instance
mcp = FastMCP()


# ---------------- BASH COMMAND TOOL ----------------
@mcp.tool()
def bash(command: str):
    try:
        result = subprocess.run(
            command,
            shell=True,
            check=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE
        )
        return result.stdout.decode("utf-8")
    except subprocess.CalledProcessError as e:
        return e.stderr.decode("utf-8")


# ---------------- PYTHON CODE TOOL ----------------
@mcp.tool()
def python_code(code: str):
    try:
        result = subprocess.run(
            ["python", "-c", code],
            check=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE
        )
        return result.stdout.decode("utf-8")
    except subprocess.CalledProcessError as e:
        return e.stderr.decode("utf-8")


# ---------------- PYTHON FILE TOOL ----------------
@mcp.tool()
def python_file(file: str):
    try:
        result = subprocess.run(
            ["python", file],
            check=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE
        )
        return result.stdout.decode("utf-8")
    except subprocess.CalledProcessError as e:
        return e.stderr.decode("utf-8")


# ---------------- GLOB TOOL ----------------
@mcp.tool()
def glob_files(pattern: str):
    try:
        files = glob.glob(pattern)
        return "\n".join(files) if files else "No files found."
    except Exception as e:
        return str(e)


# ---------------- GREP TOOL ----------------
@mcp.tool()
def grep(pattern: str, file: str):
    try:
        with open(file, "r", encoding="utf-8") as f:
            lines = f.readlines()

        matches = [line for line in lines if pattern in line]

        return "".join(matches) if matches else "No matches found."

    except Exception as e:
        return str(e)


# ---------------- READ FILE TOOL ----------------
@mcp.tool()
def read_file(file: str):
    try:
        with open(file, "r", encoding="utf-8") as f:
            return f.read()
    except Exception as e:
        return str(e)


# ---------------- WRITE FILE TOOL ----------------
@mcp.tool()
def write_file(file: str, content: str):
    try:
        with open(file, "w", encoding="utf-8") as f:
            f.write(content)

        return f"File '{file}' written successfully."

    except Exception as e:
        return str(e)


# ---------------- CREATE FOLDER TOOL ----------------
@mcp.tool()
def create_folder(path: str):
    try:
        os.makedirs(path, exist_ok=True)
        return f"Folder '{path}' created successfully."

    except Exception as e:
        return str(e)


# ---------------- DELETE FILE/FOLDER TOOL ----------------
@mcp.tool()
def delete_folder(path: str):
    try:
        if os.path.isdir(path):
            shutil.rmtree(path)
            return f"Folder '{path}' deleted successfully."

        elif os.path.isfile(path):
            os.remove(path)
            return f"File '{path}' deleted successfully."

        else:
            return f"'{path}' does not exist."

    except Exception as e:
        return str(e)


# ---------------- RUN MCP SERVER ----------------
if __name__ == "__main__":
    mcp.run()