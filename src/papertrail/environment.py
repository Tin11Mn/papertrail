from __future__ import annotations

from pathlib import Path
from .config import ReproConfig


def generate_dockerfile(repo: Path, config: ReproConfig) -> Path:
    commands = "\n".join(f"RUN {command}" for command in config.install)
    path = repo / "Dockerfile.papertrail"
    path.write_text(f"FROM python:3.11-slim\nWORKDIR /workspace\nCOPY . .\n{commands}\nCMD [\"bash\"]\n", encoding="utf-8")
    return path


def environment_plan(repo: Path, config: ReproConfig) -> list[str]:
    if config.runtime == "docker":
        return [f"docker build -f Dockerfile.papertrail -t papertrail/{config.project_name} ."]
    return config.install
