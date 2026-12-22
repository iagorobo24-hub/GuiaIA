"""The public demo must be runnable without installation or a real world."""
import contextlib
import io
import json
import runpy
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]


class OfflineDemoTests(unittest.TestCase):
    def test_build_free_demo_is_deterministic_and_does_not_execute(self):
        fixture = ROOT / "examples" / "synthetic_world.json"
        original = fixture.read_bytes()
        with tempfile.TemporaryDirectory() as workdir:
            command = [sys.executable, "-I", "-B", str(ROOT / "examples" / "offline_demo.py")]
            runs = [subprocess.run(command, cwd=workdir, capture_output=True, text=True,
                                   timeout=20, check=True) for _ in range(2)]
        self.assertEqual(runs[0].stdout, runs[1].stdout)
        result = json.loads(runs[0].stdout)
        self.assertEqual(result["demo_scope"], "synthetic_fixture_only")
        self.assertEqual(result["classification"], "PASS SIMULADO")
        self.assertEqual(result["performance"]["mspt_avg"], 61.5)
        self.assertFalse(result["performance"]["metrics_live"])
        self.assertEqual(result["diagnosis"]["production_changes"], 0)
        self.assertEqual(result["gather_proposal"]["quantity"], 3)
        self.assertFalse(result["gather_proposal"]["executed"])
        self.assertTrue(result["unsupported_command_denied"])
        self.assertFalse(result["action_performed"])
        self.assertEqual(fixture.read_bytes(), original)

    def test_demo_cannot_open_a_network_socket(self):
        output = io.StringIO()
        original_sys_path = list(sys.path)
        try:
            with patch("socket.socket", side_effect=AssertionError("network denied")), \
                    patch("socket.create_connection", side_effect=AssertionError("network denied")), \
                    contextlib.redirect_stdout(output):
                runpy.run_path(str(ROOT / "examples" / "offline_demo.py"), run_name="__main__")
        finally:
            sys.path[:] = original_sys_path
        self.assertFalse(json.loads(output.getvalue())["action_performed"])
