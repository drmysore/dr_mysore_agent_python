from __future__ import annotations

from dataclasses import asdict
from pathlib import Path

from .config import AppConfig
from .provider import run_provider
from .session import SessionRecord, new_session
from .study import build_workspace_study


SYSTEM_PROMPT = """You are dr_mysore_agent, a conservative research and codebase assistant.

Rules:
- Default to repository understanding, experiment reproducibility, benchmarking hygiene, and codebase inspection.
- Do not assume shell access or write access.
- Prefer precise summaries, risks, and next steps over hype.
- Stay inside the provided workspace context.
"""


def run_prompt(workspace_root: Path, config: AppConfig, user_prompt: str) -> SessionRecord:
    session = new_session(
        prompt=user_prompt,
        workspace_root=workspace_root,
        permission_mode=config.permission_mode,
        provider=config.provider,
        model=config.model,
    )
    study = build_workspace_study(workspace_root, config)
    assembled_prompt = (
        f"User request:\n{user_prompt}\n\n"
        f"Workspace study summary:\n{study.summary}\n\n"
        "Workspace files:\n"
        + "\n\n".join(study.file_summaries)
    )
    response = run_provider(config.provider, assembled_prompt, SYSTEM_PROMPT, config.model)
    session.response = response.text
    session.notes.extend(
        [
            f"provider={response.provider}",
            f"model={response.model}",
            f"permission_mode={config.permission_mode}",
        ]
    )
    session.metadata = {
        "study_file_count": len(study.file_summaries),
        "config": asdict(config),
    }
    return session
