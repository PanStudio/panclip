"""Every manifest names the version this checkout builds, and every tool it serves."""

import json
import re
from pathlib import Path

import pytest

from panclip import __version__
from panclip.config import Settings
from panclip.mcp_server import build_server

ROOT = Path(__file__).resolve().parents[2]
pytestmark = pytest.mark.skipif(
    not (ROOT / "server.json").exists(), reason="needs a repository checkout"
)


def read(path: str) -> dict:
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


def test_manifests_pin_this_version():
    server = read("server.json")
    assert server["version"] == __version__
    assert server["packages"][0]["version"] == __version__
    assert read("pancode/plugin.json")["version"] == __version__
    assert read(".codex-plugin/plugin.json")["version"] == __version__
    for path in ("pancode/mcp.json", "pancode/.mcp.json"):
        args = read(path)["mcpServers"]["panclip"]["args"]
        assert args == ["--from", f"panclip=={__version__}", "panclip"]


def test_readme_carries_the_registry_ownership_marker():
    marker = f"<!-- mcp-name: {read('server.json')['name']} -->"
    assert marker in (ROOT / "README.md").read_text(encoding="utf-8")


def test_readme_links_work_on_pypi():
    text = (ROOT / "README.md").read_text(encoding="utf-8")
    targets = re.findall(r"\]\(([^)\s]+)|<img[^>]*src=\"([^\"]+)", text)
    links = [markdown or image for markdown, image in targets]
    assert [link for link in links if not link.startswith(("https://", "#"))] == []


async def test_plugin_classes_every_tool(tmp_path):
    app = build_server(Settings.load(["--data-dir", str(tmp_path)]))
    tools = {tool.name for tool in await app.list_tools()}
    classes = read("pancode/mcp.json")["mcpServers"]["panclip"]["toolActionClasses"]
    assert set(classes) == tools
