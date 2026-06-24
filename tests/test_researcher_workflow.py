from pathlib import Path

import pytest

from papertrail.config import ReproConfig
from papertrail.repository import discover_repro_hints, suggest_smoke_commands
from papertrail.runner import _run


def test_suggests_train_help_without_executing_it(tmp_path: Path) -> None:
    (tmp_path / "train.py").write_text("raise RuntimeError('must not execute')", encoding="utf-8")
    assert suggest_smoke_commands(tmp_path) == ["python train.py --help"]


def test_discovers_nested_package_commands_and_requirements(tmp_path: Path) -> None:
    package = tmp_path / "vit_jax"
    package.mkdir()
    (package / "__init__.py").touch()
    (package / "train.py").touch()
    (package / "requirements.txt").touch()
    hints = discover_repro_hints(tmp_path)
    assert hints["dependency_manifests"] == ["vit_jax/requirements.txt"]
    assert hints["suggested_install_commands"] == ["pip install -r vit_jax/requirements.txt"]
    assert hints["suggested_smoke_commands"] == ["python -m vit_jax.train --help"]


def test_captures_missing_executable_as_result(tmp_path: Path) -> None:
    result = _run(["papertrail-command-that-does-not-exist"], tmp_path, timeout=1)
    assert result.returncode == 127
    assert result.output


def test_rejects_unknown_runtime() -> None:
    with pytest.raises(ValueError, match="runtime"):
        ReproConfig(runtime="remote").validate()
