import shutil
import unittest
from pathlib import Path

from dr_mysore_agent.tools import discover_candidate_files, glob_search, grep_search


class ToolTests(unittest.TestCase):
    def make_tmp(self) -> Path:
        tmp_path = Path(self._testMethodName).resolve()
        tmp_path.mkdir(exist_ok=True)
        self.addCleanup(lambda: shutil.rmtree(tmp_path, ignore_errors=True))
        return tmp_path

    def test_discover_candidate_files_finds_text_files(self) -> None:
        tmp_path = self.make_tmp()
        (tmp_path / "README.md").write_text("hello", encoding="utf-8")
        (tmp_path / "script.py").write_text("print('x')", encoding="utf-8")
        files = discover_candidate_files(tmp_path, 10)
        names = {path.name for path in files}
        self.assertIn("README.md", names)
        self.assertIn("script.py", names)

    def test_glob_and_grep_search(self) -> None:
        tmp_path = self.make_tmp()
        (tmp_path / "alpha.py").write_text("benchmark_latency = 1\n", encoding="utf-8")
        self.assertIn("alpha.py", glob_search(tmp_path, "*.py"))
        matches = grep_search(tmp_path, "benchmark")
        self.assertTrue(any("alpha.py:1:" in match for match in matches))
