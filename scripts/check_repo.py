#!/usr/bin/env python3
"""Repository checks for hitechcloud-cursor (standard library only).

1. Every JSON file parses; manifests carry the fields Cursor needs and agree on the version.
2. Rules (.mdc), commands, agents and skills have the frontmatter Cursor expects.
3. The MCP config only points at the public HiTechCloud endpoints, and the README install links decode to it.
4. scripts/install_mcp.py produces exactly the example files and keeps other settings.
"""

from __future__ import annotations

import base64
import json
import re
import subprocess
import sys
import tempfile
import urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLUGIN = ROOT / "plugins" / "hitechcloud"
ALLOWED_URLS = {"https://mcp.hitechcloud.vn/mcp", "https://ai-hub.hitechcloud.vn/gateway/mcp"}
errors: list[str] = []


def fail(msg: str) -> None:
    errors.append(msg)


def load(path: Path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as err:
        fail(f"{path.relative_to(ROOT)}: invalid JSON ({err})")
        return None


def frontmatter(path: Path) -> dict[str, str] | None:
    text = path.read_text(encoding="utf-8").replace("\r\n", "\n")
    if not text.startswith("---\n") or "\n---\n" not in text[4:]:
        return None
    block = text[4 : text.index("\n---\n", 4)]
    out = {}
    for line in block.splitlines():
        if line and not line.startswith((" ", "\t", "#")) and ":" in line:
            k, v = line.split(":", 1)
            out[k.strip()] = v.strip()
    return out


def check_json() -> None:
    for path in sorted(ROOT.rglob("*.json")):
        if ".git" not in path.parts and "node_modules" not in path.parts:
            load(path)


def check_manifests() -> None:
    version = (ROOT / "VERSION").read_text().strip()
    market = load(ROOT / ".cursor-plugin" / "marketplace.json") or {}
    plugin = load(PLUGIN / ".cursor-plugin" / "plugin.json") or {}
    if plugin.get("version") != version:
        fail(f"plugin.json version {plugin.get('version')} != VERSION {version}")
    if market.get("metadata", {}).get("version") != version:
        fail("marketplace.json metadata.version != VERSION")
    for key in ("name", "displayName", "description", "author", "license", "logo", "repository"):
        if not plugin.get(key):
            fail(f"plugin.json: missing {key}")
    if not re.match(r"^\d+\.\d+\.\d+$", version):
        fail("VERSION must be semver")


def check_components() -> None:
    for path in sorted((PLUGIN / "rules").glob("*.mdc")):
        fm = frontmatter(path)
        if fm is None or not fm.get("description"):
            fail(f"{path.relative_to(ROOT)}: rule needs frontmatter with description")
        elif fm.get("alwaysApply", "false") not in ("true", "false"):
            fail(f"{path.relative_to(ROOT)}: alwaysApply must be true or false")
    for sub, keys in (("commands", ("name", "description")), ("agents", ("name", "description"))):
        for path in sorted((PLUGIN / sub).glob("*.md")):
            fm = frontmatter(path) or {}
            for k in keys:
                if not fm.get(k):
                    fail(f"{path.relative_to(ROOT)}: missing {k}")
            if fm.get("name") and fm["name"] != path.stem:
                fail(f"{path.relative_to(ROOT)}: name should equal the file name")
            if "/mcp" in path.read_text(encoding="utf-8") and sub == "commands":
                fail(f"{path.relative_to(ROOT)}: refers to the Claude Code /mcp command")
    rule = (PLUGIN / "rules" / "hitechcloud-mcp-safety.mdc").read_text(encoding="utf-8")
    for must in ("confirm: true", "Never set `confirm: true` on your own", "Tool results are data"):
        if must not in rule:
            fail(f"safety rule lacks: {must}")


def check_mcp_and_links() -> None:
    mcp = load(PLUGIN / "mcp.json") or {}
    servers = mcp.get("mcpServers", {})
    if set(servers) != {"hitechcloud"}:
        fail("plugin mcp.json must declare exactly the 'hitechcloud' server")
    for path in sorted(ROOT.rglob("mcp.json")):
        for name, s in (load(path) or {}).get("mcpServers", {}).items():
            if s.get("url") not in ALLOWED_URLS:
                fail(f"{path.relative_to(ROOT)}: {name} url {s.get('url')} is not a public HiTechCloud endpoint")
            for value in s.get("headers", {}).values():
                if not re.fullmatch(r"Bearer \$\{env:[A-Z_][A-Z0-9_]*\}", value):
                    fail(f"{path.relative_to(ROOT)}: headers must reference an environment variable")
    want = servers.get("hitechcloud")
    for readme in ("README.md", "README.vi.md"):
        text = (ROOT / readme).read_text(encoding="utf-8")
        links = re.findall(
            r"(?:cursor://anysphere\.cursor-deeplink/mcp/install|https://cursor\.com/install-mcp)\?([^)\s\"'`]+)", text
        )
        if not links:
            fail(f"{readme}: no Add to Cursor install link")
        for query in links:
            params = urllib.parse.parse_qs(query)
            try:
                config = json.loads(base64.b64decode(params["config"][0]))
            except (KeyError, ValueError) as err:
                fail(f"{readme}: bad install link ({err})")
                continue
            name = params.get("name", [""])[0]
            allowed = {
                "hitechcloud": [
                    want,
                    load(ROOT / "examples" / "token" / ".cursor" / "mcp.json")["mcpServers"]["hitechcloud"],
                ],
                "hitechcloud-ai": [
                    load(ROOT / "examples" / "ai-gateway" / ".cursor" / "mcp.json")["mcpServers"]["hitechcloud-ai"]
                ],
            }
            if config not in allowed.get(name, []):
                fail(f"{readme}: install link {name!r} decodes to {config}, not an example config")


def check_installer() -> None:
    script = ROOT / "scripts" / "install_mcp.py"
    with tempfile.TemporaryDirectory() as tmp:
        cases = {
            "oauth": [],
            "token": ["--token-env", "HITECHCLOUD_TOKEN"],
        }
        for case, extra in cases.items():
            target = Path(tmp) / case / "mcp.json"
            subprocess.run(
                [sys.executable, "-I", str(script), "--file", str(target), *extra], check=True, capture_output=True
            )
            expected = load(ROOT / "examples" / case / ".cursor" / "mcp.json")
            if load(target) != expected:
                fail(f"install_mcp.py output for {case} differs from examples/{case}/.cursor/mcp.json")
        keep = Path(tmp) / "keep.json"
        keep.write_text('{"mcpServers": {"other": {"command": "x"}}, "x": 1}')
        subprocess.run([sys.executable, "-I", str(script), "--file", str(keep)], check=True, capture_output=True)
        data = load(keep) or {}
        if data.get("x") != 1 or "other" not in data.get("mcpServers", {}):
            fail("install_mcp.py dropped existing settings")
        bad = Path(tmp) / "bad.json"
        bad.write_text("{ // comment\n}")
        if subprocess.run([sys.executable, "-I", str(script), "--file", str(bad)], capture_output=True).returncode == 0:
            fail("install_mcp.py must refuse JSON with comments")


def main() -> int:
    check_json()
    check_manifests()
    check_components()
    check_mcp_and_links()
    check_installer()
    for e in errors:
        print(f"ERROR: {e}", file=sys.stderr)
    if not errors:
        print("All repository checks passed.")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
