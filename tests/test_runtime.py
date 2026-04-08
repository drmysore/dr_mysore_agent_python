import shutil
import unittest
from pathlib import Path

from dr_mysore_agent.config import AppConfig
from dr_mysore_agent.runtime import run_prompt


class RuntimeTests(unittest.TestCase):
    def test_run_prompt_uses_dry_run_provider(self) -> None:
        tmp_path = Path(self._testMethodName).resolve()
        tmp_path.mkdir(exist_ok=True)
        self.addCleanup(lambda: shutil.rmtree(tmp_path, ignore_errors=True))
        (tmp_path / "README.md").write_text("# Demo\n", encoding="utf-8")
        config = AppConfig(workspace_root=str(tmp_path))
        session = run_prompt(tmp_path, config, "summarize this workspace")
        self.assertIsNotNone(session.response)
        self.assertIn("dry-run provider", session.response or "")
