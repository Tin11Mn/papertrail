from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import yaml


@dataclass
class ReproConfig:
    project_name: str = "paper-project"
    workspace: Path = Path("workspace")
    report_dir: Path = Path("reports")
    runtime: str = "docker"
    install: list[str] = field(default_factory=list)
    run: list[str] = field(default_factory=list)
    expected_artifacts: list[str] = field(default_factory=list)
    timeout_seconds: int = 1800
    memory: str = "16g"
    paper: dict[str, Any] = field(default_factory=dict)

    @classmethod
    def load(cls, path: str | Path) -> "ReproConfig":
        raw: dict[str, Any] = yaml.safe_load(Path(path).read_text(encoding="utf-8")) or {}
        limits = raw.get("limits", {})
        config = cls(raw.get("project_name", cls.project_name), Path(raw.get("workspace", "workspace")),
                     Path(raw.get("report_dir", "reports")), raw.get("runtime", "docker"),
                     list(raw.get("install", [])), list(raw.get("run", [])),
                     list(raw.get("expected_artifacts", [])), int(limits.get("timeout_seconds", 1800)),
                     str(limits.get("memory", "16g")), dict(raw.get("paper", {})))
        config.validate()
        return config

    def validate(self) -> None:
        if self.runtime not in {"docker", "local"}:
            raise ValueError("runtime must be 'docker' or 'local'")
        if self.timeout_seconds <= 0:
            raise ValueError("limits.timeout_seconds must be positive")
