from __future__ import annotations

import argparse
from .advisor import heuristic_report, llm_report
from .config import ReproConfig
from .environment import environment_plan
from .intent import parse_intent
from .repository import clone_repository, discover_repro_hints, inspect_repository, validate_artifacts
from .report import write_markdown_report, write_report
from .runner import run_commands


def main() -> int:
    parser = argparse.ArgumentParser(description="Reproduce paper-backed open-source projects.")
    parser.add_argument("request", help="Natural-language request or GitHub URL")
    parser.add_argument("--config", default="repro.yaml")
    parser.add_argument("--run", action="store_true", help="Explicitly run configured repository commands")
    parser.add_argument("--report-format", choices=("json", "markdown", "both"), default="both")
    parser.add_argument("--use-llm", action="store_true", help="Use a configured OpenAI-compatible endpoint for advice")
    args = parser.parse_args()
    config = ReproConfig.load(args.config)
    intent = parse_intent(args.request)
    if not intent.repository:
        raise SystemExit("Include a GitHub repository URL, e.g. https://github.com/org/repo")
    if args.run and not config.run:
        parser.error("repro.yaml has no run commands; inspect the planning report and add a reviewed smoke command first")
    repo = clone_repository(intent.repository, config.workspace)
    snapshot = inspect_repository(repo)
    plan = environment_plan(repo, config)
    runs = run_commands(repo, config) if args.run else []
    snapshot |= {
        "runtime": config.runtime,
        "expected_artifacts": validate_artifacts(repo, config.expected_artifacts),
        "paper_protocol": config.paper,
    }
    snapshot |= discover_repro_hints(repo)
    advice = llm_report(snapshot, runs) if args.use_llm else None
    advice = advice or heuristic_report(snapshot, runs)
    evidence = snapshot | {"environment_plan": plan}
    reports = []
    if args.report_format in ("json", "both"):
        reports.append(write_report(config.report_dir, evidence, runs, advice))
    if args.report_format in ("markdown", "both"):
        reports.append(write_markdown_report(config.report_dir, evidence, runs, advice))
    print("PaperTrail reports: " + ", ".join(str(report) for report in reports))
    if not args.run:
        print("Commands were not run. Review repro.yaml, then pass --run to grant execution.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
