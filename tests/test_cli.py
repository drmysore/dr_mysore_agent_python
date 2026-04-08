import io
import shutil
import unittest
from contextlib import redirect_stdout
from pathlib import Path

from dr_mysore_agent.cli import cmd_doctor, cmd_init


class CliTests(unittest.TestCase):
    def make_tmp(self) -> Path:
        tmp_path = Path(self._testMethodName).resolve()
        tmp_path.mkdir(exist_ok=True)
        self.addCleanup(lambda: shutil.rmtree(tmp_path, ignore_errors=True))
        return tmp_path

    def test_doctor_runs(self) -> None:
        tmp_path = self.make_tmp()
        out = io.StringIO()
        with redirect_stdout(out):
            code = cmd_doctor(tmp_path)
        self.assertEqual(code, 0)
        self.assertIn("read-only", out.getvalue())

    def test_init_creates_config(self) -> None:
        tmp_path = self.make_tmp()
        code = cmd_init(tmp_path, "dry-run", "local-study")
        self.assertEqual(code, 0)
        self.assertTrue((tmp_path / ".dr_mysore_agent" / "settings.json").exists())
