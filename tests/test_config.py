import unittest
from pathlib import Path

from dr_mysore_agent.config import AppConfig, load_config, save_config


class ConfigTests(unittest.TestCase):
    def test_save_and_load_config(self) -> None:
        tmp_path = Path(self._testMethodName).resolve()
        tmp_path.mkdir(exist_ok=True)
        self.addCleanup(lambda: __import__("shutil").rmtree(tmp_path, ignore_errors=True))
        config = AppConfig(workspace_root=str(tmp_path), provider="dry-run", model="local-study")
        save_config(config)
        loaded = load_config(tmp_path)
        self.assertEqual(loaded.workspace_root, str(tmp_path))
        self.assertEqual(loaded.permission_mode, "read-only")
