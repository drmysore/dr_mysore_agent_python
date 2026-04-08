from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from .config import AppConfig
from .tools import discover_candidate_files, read_text_file


@dataclass
class WorkspaceStudy:
    summary: str
    file_summaries: list[str]


def build_workspace_study(workspace_root: Path, config: AppConfig) -> WorkspaceStudy:
    files = discover_candidate_files(workspace_root, config.max_files)
    file_summaries: list[str] = []
    for path in files:
        try:
            text = read_text_file(path, config.max_file_bytes)
        except OSError as error:
            file_summaries.append(f"- {path.relative_to(workspace_root)}: unreadable ({error})")
            continue
        preview = "\n".join(text.splitlines()[:12]).strip()
        file_summaries.append(
            f"- {path.relative_to(workspace_root)}\n```text\n{preview}\n```"
        )
    summary = (
        "This workspace study is generated locally without executing shell commands. "
        "It prioritizes top-level project files and text sources so the agent can reason "
        "about repository shape, purpose, and likely entry points safely."
    )
    return WorkspaceStudy(summary=summary, file_summaries=file_summaries)
