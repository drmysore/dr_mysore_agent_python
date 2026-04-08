from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum


class PermissionMode(StrEnum):
    READ_ONLY = "read-only"
    WORKSPACE_WRITE = "workspace-write"


@dataclass(frozen=True)
class PermissionDecision:
    allowed: bool
    reason: str


def can_write(mode: PermissionMode) -> PermissionDecision:
    if mode == PermissionMode.WORKSPACE_WRITE:
        return PermissionDecision(True, "workspace writes enabled")
    return PermissionDecision(False, "write denied: active mode is read-only")


def can_shell() -> PermissionDecision:
    return PermissionDecision(False, "shell execution is intentionally disabled in this app")
