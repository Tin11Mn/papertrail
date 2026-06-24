from __future__ import annotations

from pathlib import Path
import subprocess


def clone_repository(url: str, workspace: Path) -> Path:
    workspace.mkdir(parents=True, exist_ok=True)
    name = url.rstrip("/").removesuffix(".git").split("/")[-1]
    destination = workspace / name
    if destination.exists():
        return destination
    subprocess.run(["git", "clone", "--depth", "1", url, str(destination)], check=True)
    return destination


def _project_files(repo: Path, names: set[str], depth: int = 3) -> list[Path]:
    """Find likely project files while avoiding VCS and deep vendored trees."""
    return sorted(
        path for path in repo.rglob("*")
        if path.is_file()
        and path.name in names
        and ".git" not in path.relative_to(repo).parts
        and len(path.relative_to(repo).parts) <= depth
    )


def _relative_paths(repo: Path, paths: list[Path]) -> list[str]:
    return [path.relative_to(repo).as_posix() for path in paths]


def inspect_repository(repo: Path) -> dict[str, bool]:
    return {"has_readme": bool(_project_files(repo, {"README.md", "README.rst"})),
            "has_requirements": bool(_project_files(repo, {"requirements.txt", "requirements-dev.txt", "requirements-tpu.txt"})),
            "has_pyproject": bool(_project_files(repo, {"pyproject.toml", "setup.py", "setup.cfg"})),
            "has_dockerfile": bool(_project_files(repo, {"Dockerfile"})),
            "has_tests": (repo / "tests").exists() or bool(_project_files(repo, {"test.py", "train_test.py", "test_utils.py"})),
            "has_license": bool(_project_files(repo, {"LICENSE", "LICENSE.md"}))}


def validate_artifacts(repo: Path, expected: list[str]) -> dict[str, bool]:
    """Return existence evidence without opening, executing, or trusting artifacts."""
    return {item: (repo / item).exists() for item in expected}


def suggest_smoke_commands(repo: Path) -> list[str]:
    """Suggest, but never execute, the smallest likely entry point for a repository."""
    for filename in ("train.py", "main.py", "run.py"):
        matches = _project_files(repo, {filename})
        if matches:
            candidate = matches[0]
            relative = candidate.relative_to(repo)
            package_root = candidate.parent
            if (package_root / "__init__.py").exists():
                module = ".".join(relative.with_suffix("").parts)
                return [f"python -m {module} --help"]
            return [f"python {relative.as_posix()} --help"]
    if (repo / "tests").exists() or _project_files(repo, {"test.py", "train_test.py", "test_utils.py"}):
        return ["pytest -q"]
    return []


def discover_repro_hints(repo: Path) -> dict[str, list[str]]:
    requirements = _project_files(repo, {"requirements.txt", "requirements-dev.txt", "requirements-tpu.txt"})
    preferred = next((path for path in requirements if path.name == "requirements.txt"), requirements[0] if requirements else None)
    return {
        "dependency_manifests": _relative_paths(repo, requirements),
        "suggested_install_commands": ([f"pip install -r {preferred.relative_to(repo).as_posix()}"] if preferred else []),
        "suggested_smoke_commands": suggest_smoke_commands(repo),
    }
