"""Self-contained test suite for standalone PolyOffice Second Brain MCP."""
from __future__ import annotations

import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

try:
    import tomllib
except ImportError:  # pragma: no cover
    tomllib = None  # type: ignore[assignment]

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from polyoffice.second_brain import SecondBrain, should_bypass_brain, should_skip_brain_save


def _mcp_exchange(cmd: list[str], env: dict[str, str], cwd: Path, messages: list[dict]) -> dict[int, dict]:
    payload = ("\n".join(json.dumps(m) for m in messages) + "\n").encode("utf-8")
    kwargs: dict = {}
    if os.name == "nt":
        kwargs["creationflags"] = getattr(subprocess, "CREATE_NO_WINDOW", 0x08000000)
    proc = subprocess.run(cmd, input=payload, capture_output=True, timeout=15, env=env, cwd=str(cwd), **kwargs)
    if proc.returncode != 0:
        raise AssertionError(f"MCP exit {proc.returncode}: {proc.stderr.decode('utf-8', errors='replace')}")
    out = {}
    for line in proc.stdout.decode("utf-8", errors="replace").splitlines():
        line = line.strip()
        if not line:
            continue
        obj = json.loads(line)
        if isinstance(obj, dict) and "id" in obj:
            out[int(obj["id"])] = obj
    return out


class TestSecondBrainStandalone(unittest.TestCase):
    def test_core_capture_scope_isolation_and_secret_rejection(self):
        with tempfile.TemporaryDirectory() as td:
            brain = SecondBrain(Path(td) / "second_brain")
            try:
                # Global preference + project-specific decisions
                cap_g = brain.auto_capture_from_turn(
                    "Genel olarak koyu tema ve kısa maddeli cevapları tercih ediyorum.",
                    "",
                )
                self.assertGreaterEqual(cap_g.get("captured", 0) + cap_g.get("updated", 0), 1)

                brain.create_note(
                    title="Alpha DB Kararı",
                    content="Bu projede PostgreSQL kullanıyoruz.",
                    scope="project",
                    project="AlphaProj",
                    para="projects",
                )
                brain.create_note(
                    title="Beta DB Kararı",
                    content="Bu projede DuckDB kullanıyoruz.",
                    scope="project",
                    project="BetaProj",
                    para="projects",
                )

                # Scope isolation: Alpha never sees Beta's decision
                ctx_a, _ = brain.retrieve_context("veritabanı kararı", project="AlphaProj")
                self.assertIn("PostgreSQL", ctx_a)
                self.assertNotIn("DuckDB", ctx_a)

                # Credential guard blocks API keys
                with self.assertRaises(ValueError):
                    brain.create_note(
                        title="Secret",
                        content="API key is sk-proj-abcdefghijklmnopqrstuvwxyz123456",
                        scope="global",
                    )

                self.assertTrue(should_bypass_brain("2. beyni kullanma buna sıfırdan cevap ver"))
                self.assertTrue(should_skip_brain_save("bunu kaydetme sadece bir kerelik"))
            finally:
                brain.close()

    def test_installer_codex_antigravity_cross_sync_and_uninstall(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            fake_home = root / "home"
            (fake_home / ".codex").mkdir(parents=True)
            (fake_home / ".gemini" / "config").mkdir(parents=True)

            codex_cfg = fake_home / ".codex" / "config.toml"
            codex_agents = fake_home / ".codex" / "AGENTS.md"
            agy_cfg = fake_home / ".gemini" / "config" / "mcp_config.json"
            agy_rules = fake_home / ".gemini" / "GEMINI.md"

            codex_cfg.write_text('model = "gpt-5"\n\n[mcp_servers.other]\ncommand = "echo"\nargs = []\n', encoding="utf-8")
            codex_agents.write_text("# Custom Codex Rule\n", encoding="utf-8")
            agy_cfg.write_text(json.dumps({"mcpServers": {"keep-me": {"command": "echo", "args": []}}}), encoding="utf-8")
            agy_rules.write_text("# Custom AGY Rule\n", encoding="utf-8")

            install_dir = root / "installed"
            installer = REPO_ROOT / "install.py"
            kwargs: dict = {}
            if os.name == "nt":
                kwargs["creationflags"] = getattr(subprocess, "CREATE_NO_WINDOW", 0x08000000)

            for _ in range(2):  # Idempotent reinstall check
                res = subprocess.run(
                    [
                        sys.executable,
                        str(installer),
                        "--target",
                        "all",
                        "--home-dir",
                        str(fake_home),
                        "--install-dir",
                        str(install_dir),
                        "--json",
                    ],
                    capture_output=True,
                    text=True,
                    timeout=30,
                    **kwargs,
                )
                self.assertEqual(res.returncode, 0, f"{res.stderr}\n{res.stdout}")
                info = json.loads(res.stdout)
                self.assertTrue(info["ok"])
                self.assertTrue(info["verified"]["codex"]["ok"])
                self.assertTrue(info["verified"]["antigravity"]["ok"])

            # Cross-tool sync: Codex captures -> Antigravity reads immediately
            agy_data = json.loads(agy_cfg.read_text(encoding="utf-8"))
            self.assertIn("keep-me", agy_data["mcpServers"])
            agy_srv = agy_data["mcpServers"]["polyoffice-second-brain"]

            if tomllib is not None:
                toml_data = tomllib.loads(codex_cfg.read_text(encoding="utf-8"))
                self.assertIn("other", toml_data["mcp_servers"])
                codex_srv = toml_data["mcp_servers"]["polyoffice_brain"]

                work_dir = root / "DemoWorkspace"
                work_dir.mkdir()
                cap_resp = _mcp_exchange(
                    [codex_srv["command"], *codex_srv["args"]],
                    {**os.environ, **codex_srv["env"]},
                    work_dir,
                    [
                        {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2024-11-05"}},
                        {
                            "jsonrpc": "2.0",
                            "id": 2,
                            "method": "tools/call",
                            "params": {
                                "name": "brain_capture",
                                "arguments": {
                                    "scope": "global",
                                    "user_message": "Koyu minimalist tasarım ve temiz mimari tercih ediyorum.",
                                },
                            },
                        },
                    ],
                )
                cap_json = json.loads(cap_resp[2]["result"]["content"][0]["text"])
                self.assertGreaterEqual(int(cap_json.get("captured", 0)) + int(cap_json.get("updated", 0)), 1)

                agy_resp = _mcp_exchange(
                    [agy_srv["command"], *agy_srv["args"]],
                    {**os.environ, **agy_srv["env"]},
                    work_dir,
                    [
                        {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2024-11-05"}},
                        {
                            "jsonrpc": "2.0",
                            "id": 2,
                            "method": "tools/call",
                            "params": {"name": "brain_search", "arguments": {"query": "minimalist"}},
                        },
                    ],
                )
                self.assertIn("minimalist", agy_resp[2]["result"]["content"][0]["text"].lower())

            # Clean uninstall preserves existing configs and saved notes
            un = subprocess.run(
                [sys.executable, str(installer), "--uninstall", "--target", "all", "--home-dir", str(fake_home), "--json"],
                capture_output=True,
                text=True,
                timeout=15,
                **kwargs,
            )
            self.assertEqual(un.returncode, 0, un.stderr)
            self.assertIn("keep-me", json.loads(agy_cfg.read_text(encoding="utf-8"))["mcpServers"])
            self.assertNotIn("polyoffice-second-brain", json.loads(agy_cfg.read_text(encoding="utf-8"))["mcpServers"])
            self.assertIn("Custom Codex Rule", codex_agents.read_text(encoding="utf-8"))
            self.assertIn("Custom AGY Rule", agy_rules.read_text(encoding="utf-8"))
            self.assertGreaterEqual(len(list(Path(info["vault"]["vault_dir"]).rglob("*.md"))), 1)


if __name__ == "__main__":
    unittest.main()
