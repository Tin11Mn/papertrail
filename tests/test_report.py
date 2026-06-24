from types import SimpleNamespace

from papertrail.report import write_markdown_report
from papertrail.repository import validate_artifacts


def test_validates_expected_artifacts(tmp_path) -> None:
    (tmp_path / "checkpoint.bin").touch()
    assert validate_artifacts(tmp_path, ["checkpoint.bin", "missing.txt"]) == {
        "checkpoint.bin": True,
        "missing.txt": False,
    }


def test_writes_readable_markdown(tmp_path) -> None:
    output = write_markdown_report(
        tmp_path, {"has_readme": True}, [SimpleNamespace(command="python train.py", returncode=0, seconds=1.2)],
        {"blockers": [{"issue": "Example", "action": "Fix it"}]},
    )
    assert "# PaperTrail reproduction report" in output.read_text(encoding="utf-8")


def test_renders_runtime_value_instead_of_boolean(tmp_path) -> None:
    output = write_markdown_report(tmp_path, {"runtime": "local"}, [], {})
    assert "**runtime**: local" in output.read_text(encoding="utf-8")
