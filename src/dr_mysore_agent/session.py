from __future__ import annotations

import json
from dataclasses import asdict, dataclass, field
from datetime import UTC, datetime
from pathlib import Path
from typing import Any
from uuid import uuid4

from .config import sessions_dir


def utc_now() -> str:
    return datetime.now(UTC).replace(microsecond=0).isoformat()


@dataclass
class SessionRecord:
    session_id: str
    created_at: str
    prompt: str
    workspace_root: str
    permission_mode: str
    provider: str
    model: str
    notes: list[str] = field(default_factory=list)
    response: str | None = None
    metadata: dict[str, Any] = field(default_factory=dict)


def new_session(prompt: str, workspace_root: Path, permission_mode: str, provider: str, model: str) -> SessionRecord:
    return SessionRecord(
        session_id=uuid4().hex[:12],
        created_at=utc_now(),
        prompt=prompt,
        workspace_root=str(workspace_root.resolve()),
        permission_mode=permission_mode,
        provider=provider,
        model=model,
    )


def write_session(workspace_root: Path, session: SessionRecord) -> Path:
    target_dir = sessions_dir(workspace_root)
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / f"{session.session_id}.json"
    target.write_text(json.dumps(asdict(session), indent=2), encoding="utf-8")
    return target


def list_sessions(workspace_root: Path) -> list[Path]:
    target_dir = sessions_dir(workspace_root)
    if not target_dir.exists():
        return []
    return sorted(target_dir.glob("*.json"), key=lambda path: path.stat().st_mtime, reverse=True)
