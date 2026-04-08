from __future__ import annotations

import argparse
import json
import platform
from pathlib import Path

from .config import AppConfig, load_config, save_config
from .runtime import run_prompt
from .session import list_sessions, write_session
from .tools import list_tools
from . import __version__


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="dr-mysore-agent")
    parser.add_argument("--workspace", default=".", help="Workspace root for config and study context.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    subparsers.add_parser("doctor", help="Run local environment checks.")
    init_parser = subparsers.add_parser("init", help="Create local config with safe defaults.")
    init_parser.add_argument("--provider", default="dry-run")
    init_parser.add_argument("--model", default="local-study")

    prompt_parser = subparsers.add_parser("prompt", help="Run a one-shot prompt.")
    prompt_parser.add_argument("text")
    prompt_parser.add_argument("--provider")
    prompt_parser.add_argument("--model")
    prompt_parser.add_argument("--permission-mode", choices=["read-only", "workspace-write"])

    subparsers.add_parser("tools", help="List built-in tools.")
    subparsers.add_parser("sessions", help="List saved sessions.")
    subparsers.add_parser("config", help="Print active config.")
    subparsers.add_parser("version", help="Print version.")
    return parser


def cmd_doctor(workspace_root: Path) -> int:
    config_exists = (workspace_root / ".dr_mysore_agent" / "settings.json").exists()
    print("dr_mysore_agent doctor")
    print(f"- workspace: {workspace_root.resolve()}")
    print(f"- python: {platform.python_version()}")
    print(f"- config: {'present' if config_exists else 'missing'}")
    print("- shell tools: disabled by design")
    print("- default posture: read-only unless explicitly changed")
    return 0


def cmd_init(workspace_root: Path, provider: str, model: str) -> int:
    config = AppConfig(
        workspace_root=str(workspace_root.resolve()),
        permission_mode="read-only",
        provider=provider,
        model=model,
    )
    path = save_config(config)
    print(path)
    return 0


def cmd_prompt(workspace_root: Path, args: argparse.Namespace) -> int:
    config = load_config(workspace_root)
    if args.provider:
        config.provider = args.provider
    if args.model:
        config.model = args.model
    if args.permission_mode:
        config.permission_mode = args.permission_mode
    session = run_prompt(workspace_root, config, args.text)
    session_path = write_session(workspace_root, session)
    print(session.response or "")
    print(f"\n[session saved] {session_path}")
    return 0


def cmd_tools() -> int:
    for tool in list_tools():
        print(f"{tool.name}: {tool.description}")
    return 0


def cmd_sessions(workspace_root: Path) -> int:
    for path in list_sessions(workspace_root):
        print(path.name)
    return 0


def cmd_config(workspace_root: Path) -> int:
    config = load_config(workspace_root)
    print(json.dumps(config.__dict__, indent=2))
    return 0


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    workspace_root = Path(args.workspace).resolve()

    if args.command == "doctor":
        return cmd_doctor(workspace_root)
    if args.command == "init":
        return cmd_init(workspace_root, args.provider, args.model)
    if args.command == "prompt":
        return cmd_prompt(workspace_root, args)
    if args.command == "tools":
        return cmd_tools()
    if args.command == "sessions":
        return cmd_sessions(workspace_root)
    if args.command == "config":
        return cmd_config(workspace_root)
    if args.command == "version":
        print(__version__)
        return 0
    parser.error(f"unsupported command: {args.command}")
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
