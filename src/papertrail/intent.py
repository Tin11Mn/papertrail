from __future__ import annotations

from dataclasses import dataclass
import re


@dataclass
class Intent:
    repository: str | None
    task: str
    paper_hint: str | None


def parse_intent(text: str) -> Intent:
    """Extract a GitHub URL and lightweight paper cue from natural language."""
    url = re.search(r"https?://github\.com/[\w.-]+/[\w.-]+(?:\.git)?", text)
    arxiv = re.search(r"arxiv\.org/(?:abs|pdf)/([\d.]+)", text, re.I)
    task = "reproduce" if re.search(r"reproduc|复现|run", text, re.I) else "inspect"
    return Intent(url.group(0) if url else None, task, arxiv.group(1) if arxiv else None)
