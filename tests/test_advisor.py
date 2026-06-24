from papertrail.advisor import heuristic_report
from papertrail.runner import CommandResult


def test_flags_missing_reproducibility_basics() -> None:
    snapshot = {"has_readme": False, "has_requirements": False, "has_pyproject": False,
                "has_dockerfile": False, "has_tests": False, "has_license": True}
    report = heuristic_report(snapshot, [CommandResult("python train.py", 1, 2.0, "ModuleNotFoundError")])
    assert len(report["blockers"]) >= 2
    assert report["code_quality"]


def test_does_not_request_dockerfile_for_explicit_local_run() -> None:
    snapshot = {"has_readme": True, "has_requirements": True, "has_pyproject": False,
                "has_dockerfile": False, "has_tests": True, "has_license": True, "runtime": "local"}
    assert not heuristic_report(snapshot, [])["reliability"]
