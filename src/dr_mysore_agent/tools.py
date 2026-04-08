from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import fnmatch


TEXT_EXTENSIONS = {
    ".md",
    ".txt",
    ".py",
    ".tf",
    ".json",
    ".yaml",
    ".yml",
    ".toml",
    ".ini",
    ".cfg",
    ".sql",
}


@dataclass(frozen=True)
class ToolSpec:
    name: str
    description: str


TOOLS = [
    ToolSpec("read_file", "Read UTF-8 text files within the workspace."),
    ToolSpec("glob_search", "Find files by glob pattern within the workspace."),
    ToolSpec("grep_search", "Search text inside workspace files using substring matching."),
]


def list_tools() -> list[ToolSpec]:
    return TOOLS[:]


def discover_candidate_files(workspace_root: Path, max_files: int) -> list[Path]:
    preferred = [
        "README.md",
        "pyproject.toml",
        "requirements.txt",
        "Cargo.toml",
        "package.json",
        "main.py",
        "app.py",
    ]
    chosen: list[Path] = []
    for relative in preferred:
        path = workspace_root / relative
        if path.exists() and path.is_file():
            chosen.append(path)
    if len(chosen) >= max_files:
        return chosen[:max_files]

    for path in workspace_root.rglob("*"):
        if len(chosen) >= max_files:
            break
        if not path.is_file():
            continue
        if any(part.startswith(".") and part not in {".dr_mysore_agent"} for part in path.parts):
            continue
        if path in chosen:
            continue
        if path.suffix.lower() not in TEXT_EXTENSIONS:
            continue
        chosen.append(path)
    return chosen[:max_files]


def read_text_file(path: Path, max_bytes: int) -> str:
    data = path.read_bytes()[:max_bytes]
    return data.decode("utf-8", errors="replace")


def glob_search(workspace_root: Path, pattern: str, max_results: int = 100) -> list[str]:
    results: list[str] = []
    for path in workspace_root.rglob("*"):
        if path.is_file() and fnmatch.fnmatch(path.name, pattern):
            results.append(str(path.relative_to(workspace_root)))
        if len(results) >= max_results:
            break
    return results


def grep_search(workspace_root: Path, needle: str, max_results: int = 100) -> list[str]:
    results: list[str] = []
    for path in discover_candidate_files(workspace_root, max_results * 2):
        try:
            content = read_text_file(path, 20000)
        except OSError:
            continue
        for line_number, line in enumerate(content.splitlines(), start=1):
            if needle.lower() in line.lower():
                results.append(f"{path.relative_to(workspace_root)}:{line_number}: {line.strip()}")
                if len(results) >= max_results:
                    return results
    return results
