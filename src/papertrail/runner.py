from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import subprocess
import time
from .config import ReproConfig
from .environment import generate_dockerfile


@dataclass
class CommandResult:
    command: str
    returncode: int
    seconds: float
    output: str


def _run(command: str | list[str], repo: Path, timeout: int, shell: bool = False) -> CommandResult:
    display = command if isinstance(command, str) else " ".join(command)
    started = time.monotonic()
    try:
        process = subprocess.run(command, cwd=repo, shell=shell, text=True, stdout=subprocess.PIPE,
                                 stderr=subprocess.STDOUT, timeout=timeout, check=False)
        return CommandResult(display, process.returncode, time.monotonic() - started, process.stdout)
    except subprocess.TimeoutExpired as error:
        output = error.stdout or ""
        return CommandResult(display, 124, time.monotonic() - started, f"Timed out after {timeout}s\n{output}")
    except OSError as error:
        return CommandResult(display, 127, time.monotonic() - started, str(error))


def _docker_image(config: ReproConfig) -> str:
    safe_name = "".join(char if char.isalnum() or char in "-_" else "-" for char in config.project_name.lower())
    return f"papertrail/{safe_name or 'paper-project'}"


def run_commands(repo: Path, config: ReproConfig) -> list[CommandResult]:
    if config.runtime == "docker":
        dockerfile = generate_dockerfile(repo, config)
        image = _docker_image(config)
        build = _run(["docker", "build", "-f", dockerfile.name, "-t", image, "."], repo, config.timeout_seconds)
        if build.returncode != 0:
            return [build]
        return [build] + [_run(["docker", "run", "--rm", "--memory", config.memory, "-v",
                                        f"{repo.resolve()}:/workspace", "-w", "/workspace", image, "bash", "-lc", command],
                                       repo, config.timeout_seconds) for command in config.run]
    results = [_run(command, repo, config.timeout_seconds, shell=True) for command in config.install]
    if any(result.returncode != 0 for result in results):
        return results
    return results + [_run(command, repo, config.timeout_seconds, shell=True) for command in config.run]
