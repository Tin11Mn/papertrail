from __future__ import annotations

from dataclasses import asdict
import json
import os
from typing import Any
from urllib.error import URLError
from urllib.request import Request, urlopen


def build_prompt(snapshot: dict[str, Any], runs: list[Any]) -> str:
    return ("You are a senior ML reproducibility reviewer. Return JSON with keys blockers, reliability, "
            "performance, code_quality, paper_alignment. "
            f"Repository evidence: {snapshot}. Run evidence: {[asdict(run) for run in runs]}.")


def heuristic_report(snapshot: dict[str, Any], runs: list[Any]) -> dict[str, list[dict[str, str]]]:
    findings = {key: [] for key in ("blockers", "reliability", "performance", "code_quality", "paper_alignment")}
    if not snapshot["has_readme"]:
        findings["blockers"].append({"issue": "Missing README", "action": "Document an exact quickstart."})
    if not snapshot["has_requirements"] and not snapshot["has_pyproject"]:
        findings["blockers"].append({"issue": "No dependency manifest", "action": "Pin Python and package versions."})
    if snapshot.get("runtime", "docker") == "docker" and not snapshot["has_dockerfile"]:
        findings["reliability"].append({"issue": "No container", "action": "Commit generated Dockerfile.papertrail."})
    if not snapshot["has_tests"]:
        findings["code_quality"].append({"issue": "No test suite", "action": "Add a smoke test for one training batch."})
    if not snapshot["has_license"]:
        findings["reliability"].append({"issue": "No license", "action": "Add an explicit open-source license."})
    for run in runs:
        if run.returncode != 0:
            findings["blockers"].append({"issue": f"Command failed: {run.command}", "action": "Pin the missing dependency and preserve the failing log."})
        if run.seconds > 600:
            findings["performance"].append({"issue": f"Slow command: {run.command}", "action": "Profile dataloading and add a tiny-data smoke mode."})
    findings["paper_alignment"].append({"issue": "Metrics need verification", "action": "Record seed, dataset revision, hardware, and paper target metric."})
    return findings


def llm_report(snapshot: dict[str, Any], runs: list[Any]) -> dict[str, list[dict[str, str]]] | None:
    """Use an explicitly configured OpenAI-compatible endpoint; return None on any failure."""
    endpoint = os.getenv("PAPERTRAIL_LLM_URL")
    api_key = os.getenv("PAPERTRAIL_LLM_API_KEY")
    model = os.getenv("PAPERTRAIL_LLM_MODEL", "gpt-4.1-mini")
    if not endpoint or not api_key:
        return None
    payload = json.dumps({"model": model, "response_format": {"type": "json_object"}, "messages": [
        {"role": "user", "content": build_prompt(snapshot, runs)}
    ]}).encode("utf-8")
    request = Request(endpoint, data=payload, headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"})
    try:
        with urlopen(request, timeout=30) as response:  # nosec B310: user explicitly configures endpoint
            content = json.loads(response.read().decode("utf-8"))["choices"][0]["message"]["content"]
        result = json.loads(content)
        required = {"blockers", "reliability", "performance", "code_quality", "paper_alignment"}
        return result if required.issubset(result) else None
    except (KeyError, TypeError, ValueError, URLError, TimeoutError):
        return None
