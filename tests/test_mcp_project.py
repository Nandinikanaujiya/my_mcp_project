import asyncio
import importlib.util
import os
import sys
import tempfile
import unittest
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

ROOT_DIR = Path(__file__).resolve().parent.parent


def _load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, str(path))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class TestAgenticTerminalTools(unittest.TestCase):
    def setUp(self):
        self.tmpdir = tempfile.TemporaryDirectory()
        self.prev_root = os.environ.get("AGENTIC_TERMINAL_ROOT")
        os.environ["AGENTIC_TERMINAL_ROOT"] = self.tmpdir.name
        from agentic_terminal import tools
        self.tools = tools

    def tearDown(self):
        if self.prev_root is None:
            os.environ.pop("AGENTIC_TERMINAL_ROOT", None)
        else:
            os.environ["AGENTIC_TERMINAL_ROOT"] = self.prev_root
        self.tmpdir.cleanup()

    def test_file_lifecycle_and_search(self):
        write_msg = self.tools.write_file("nested/dir/hello.txt", "alpha\nbeta mcp\ngamma\n")
        self.assertIn("written successfully", write_msg)

        content = self.tools.read_file("nested/dir/hello.txt")
        self.assertIn("beta mcp", content)

        matches = self.tools.grep("mcp", "nested/dir/hello.txt")
        self.assertEqual(matches, "2: beta mcp")

        globbed = self.tools.glob_files("**/*.txt")
        self.assertIn("hello.txt", globbed)

        del_msg = self.tools.delete_folder("nested")
        self.assertIn("deleted successfully", del_msg)

    def test_workspace_confinement_and_root_protection(self):
        outside = self.tools.read_file("../outside_secret.txt")
        self.assertIn("Access denied", outside)

        refused_root = self.tools.delete_folder(self.tmpdir.name)
        self.assertIn("Refused", refused_root)

    def test_python_code_and_timeout(self):
        out = self.tools.python_code("print(6 * 7)")
        self.assertEqual(out.strip(), "42")

        timed_out = self.tools.python_code("import time; time.sleep(3)", timeout=1)
        self.assertIn("timed out", timed_out)


class TestMCPServersAndGateway(unittest.TestCase):
    def test_ch1_stdio_end_to_end(self):
        server_script = str(ROOT_DIR / "CH-1_createMCP" / "1_first_mcp_server.py")
        params = StdioServerParameters(
            command=sys.executable,
            args=[server_script],
            env=os.environ.copy(),
        )

        async def _run():
            async with stdio_client(params) as (read, write):
                async with ClientSession(read, write) as session:
                    await session.initialize()
                    tools = await session.list_tools()
                    names = [t.name for t in tools.tools]
                    self.assertIn("fetch", names)
                    self.assertIn("process", names)

                    res = await session.call_tool("process", arguments={"path": "/tmp/demo.csv"})
                    text = "".join(c.text for c in res.content if hasattr(c, "text"))
                    self.assertIn("Processing: /tmp/demo.csv", text)

        asyncio.run(_run())

    def test_ch5_and_ch6_gateways_compose_terminal_tools(self):
        ch5 = _load_module("ch5_gateway", ROOT_DIR / "CH-5_MCP_Gateway" / "gateway.py")
        ch6 = _load_module("ch6_gateway", ROOT_DIR / "CH-6_MCP_Docker" / "gateway.py")

        async def _check():
            tools_5 = [t.name for t in await ch5.mcp.list_tools()]
            self.assertIn("gateway_status", tools_5)
            self.assertTrue(any("bash" in name for name in tools_5))

            status = await ch5.gateway_status()
            self.assertEqual(status["status"], "healthy")
            self.assertGreaterEqual(status["tool_count"], 10)

            tools_6 = [t.name for t in await ch6.mcp.list_tools()]
            self.assertIn("gateway_info", tools_6)
            self.assertTrue(any("python_code" in name for name in tools_6))

        asyncio.run(_check())


if __name__ == "__main__":
    unittest.main()
