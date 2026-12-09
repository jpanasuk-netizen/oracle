"""Smoke tests for the HermesVault second-brain adapter."""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS = Path(r"C:\Users\jpana\Documents\HermesVault\KARPATHY-FLOW\scripts")
sys.path.insert(0, str(SCRIPTS))

from brain_common import build_link_index, extract_wikilinks, resolve_link, title_from_text  # noqa: E402


class AdapterTests(unittest.TestCase):
    def test_frontmatter_and_wikilinks(self):
        text = "---\ntitle: Test Page\ntype: concept\ntags: [alpha, beta]\n---\n\n# Heading\n[[Other Page]]\n"
        self.assertEqual(title_from_text(text, "fallback.md"), "Test Page")
        self.assertEqual(extract_wikilinks(text), ["Other Page"])

    def test_link_resolution(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            target = root / "wiki" / "Thing.md"
            source = root / "wiki" / "Source.md"
            target.parent.mkdir()
            target.write_text("# Thing\n", encoding="utf-8")
            source.write_text("[[Thing]]\n", encoding="utf-8")
            exact, names = build_link_index([target, source], root)
            resolved, status = resolve_link("Thing", source, root, exact, names)
            self.assertEqual((resolved, status), ("wiki/Thing.md", "exact"))

    def test_scripts_run_against_a_fixture(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "raw").mkdir()
            (root / "wiki").mkdir()
            (root / "ctx").mkdir()
            (root / "mem").mkdir()
            (root / "output").mkdir()
            (root / "identity").mkdir()
            (root / "raw" / "source.md").write_text("# Source\n", encoding="utf-8")
            for script, args in [
                ("vault_health.py", ["--json"]),
                ("build_brain_index.py", ["--check"]),
                ("graph_manifest.py", ["--stdout"]),
                ("privacy_scan.py", ["--stdout"]),
                ("brain_query.py", ["Source", "--limit", "5"]),
            ]:
                result = subprocess.run(
                    [
                        sys.executable,
                        str(SCRIPTS / script),
                        "--vault",
                        str(root),
                        *args,
                    ],
                    cwd=root,
                    capture_output=True,
                    text=True,
                    check=False,
                )
                self.assertEqual(result.returncode, 0, result.stderr)
                json.loads(result.stdout)


if __name__ == "__main__":
    unittest.main()
