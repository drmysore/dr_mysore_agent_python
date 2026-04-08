from __future__ import annotations

import json
from dataclasses import asdict, dataclass
from pathlib import Path

from .permissions import PermissionMode


CONFIG_DIR_NAME = ".dr_mysore_agent"
CONFIG_FILE_NAME = "settings.json"
SESSION_DIR_NAME = "sessions"


@dataclass
class AppConfig:
    workspace_root: str
    permission_mode: str = PermissionMode.READ_ONLY.value
    provider: str = "dry-run"
    model: str = "local-study"
    max_files: int = 25
    max_file_bytes: int = 12000

    @property
    def permission_enum(self) -> PermissionMode:
        return PermissionMode(self.permission_mode)


def config_dir(workspace_root: Path) -> Path:
    return workspace_root / CONFIG_DIR_NAME


def config_path(workspace_root: Path) -> Path:
    return config_dir(workspace_root) / CONFIG_FILE_NAME


def sessions_dir(workspace_root: Path) -> Path:
    return config_dir(workspace_root) / SESSION_DIR_NAME


def load_config(workspace_root: Path) -> AppConfig:
    path = config_path(workspace_root)
    if not path.exists():
        return AppConfig(workspace_root=str(workspace_root.resolve()))
    data = json.loads(path.read_text(encoding="utf-8"))
    return AppConfig(**data)


def save_config(config: AppConfig) -> Path:
    workspace_root = Path(config.workspace_root)
    path = config_path(workspace_root)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(asdict(config), indent=2), encoding="utf-8")
    return path
