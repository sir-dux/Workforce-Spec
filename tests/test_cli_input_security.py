"""Security-focused input handling tests for CERBERUS CLI."""

from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]


class CliInputSecurityTests(unittest.TestCase):
    def run_cli(self, *args: str) -> subprocess.CompletedProcess[str]:
        env = os.environ.copy()
        env.pop("GIT_DIR", None)
        env.pop("GIT_WORK_TREE", None)
        return subprocess.run(
            [sys.executable, "-m", "cerberus", *args],
            cwd=REPO,
            capture_output=True,
            text=True,
            env=env,
        )

    def test_missing_input_file_fails_cleanly(self) -> None:
        result = self.run_cli("validate-record", "--schema", "schemas/af-pipeline-record.schema.json", "--input", "nope.json")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Input file not found", (result.stderr or "") + (result.stdout or ""))

    def test_oversized_input_file_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "big.json"
            p.write_bytes(b"{" + b"a" * (2 * 1024 * 1024 + 10) + b"}")
            result = self.run_cli("validate-record", "--schema", "schemas/af-pipeline-record.schema.json", "--input", str(p))
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("exceeds", (result.stderr or "") + (result.stdout or ""))

    def test_directory_input_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            result = self.run_cli("validate-record", "--schema", "schemas/af-pipeline-record.schema.json", "--input", tmp)
        self.assertNotEqual(result.returncode, 0)

    def test_malformed_json_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "bad.json"
            p.write_text("{", encoding="utf-8")
            result = self.run_cli("validate-record", "--schema", "schemas/af-pipeline-record.schema.json", "--input", str(p))
        self.assertNotEqual(result.returncode, 0)


if __name__ == "__main__":
    unittest.main()
