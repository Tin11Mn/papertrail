from __future__ import annotations

from dataclasses import asdict
from datetime import datetime, timezone
import json
from pathlib import Path
from typing import Any


def write_report(report_dir: Path, snapshot: dict[str, Any], runs: list[Any], advice: dict[str, Any]) -> Path:
    report_dir.mkdir(parents=True, exist_ok=True)
    payload = {
        "created_at": datetime.now(timezone.utc).isoformat(),
        "snapshot": snapshot,
        "runs": [asdict(run) for run in runs],
        "improvement_report": advice,
    }
    path = report_dir / "repro-report.json"
    path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    return path


def write_markdown_report(report_dir: Path, snapshot: dict[str, Any], runs: list[Any], advice: dict[str, Any]) -> Path:
    report_dir.mkdir(parents=True, exist_ok=True)
    lines = ["# PaperTrail reproduction report", "", "## Repository evidence", ""]
    for key, value in snapshot.items():
        if isinstance(value, (dict, list)):
            rendered = json.dumps(value, ensure_ascii=False)
        elif isinstance(value, bool):
            rendered = "yes" if value else "no"
        else:
            rendered = str(value)
        lines.append(f"- **{key}**: {rendered}")
    lines.extend(["", "## Commands", ""])
    lines.extend(f"- `{run.command}` - exit `{run.returncode}`, {run.seconds:.2f}s" for run in runs)
    if not runs:
        lines.append("- No repository commands executed; planning-only run.")
    for category, findings in advice.items():
        lines.extend(["", f"## {category.replace('_', ' ').title()}", ""])
        if not findings:
            lines.append("- No evidence-based findings.")
        for item in findings:
            lines.append(f"- **{item['issue']}** - {item['action']}")
    path = report_dir / "repro-report.md"
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return path
