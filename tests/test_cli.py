from __future__ import annotations

from pathlib import Path

import pytest

from coffee_report.cli import build_result, get_report, main
from coffee_report.render import format_number, render_table


def test_format_number_keeps_integers() -> None:
    assert format_number(10.0) == "10"
    assert format_number(10.5) == "10.5"


def test_render_table_outputs_ascii_table() -> None:
    table = render_table(["student", "median_coffee"], [["Anna", "120"], ["Ivan", "250"]])

    assert "| student | median_coffee |" in table
    assert "| Anna    | 120" in table


def test_get_report_rejects_unknown_report() -> None:
    with pytest.raises(ValueError, match="Unknown report"):
        get_report("unknown")


def test_build_result_uses_cli_contract(tmp_path: Path) -> None:
    file_path = tmp_path / "data.csv"
    file_path.write_text(
        "student,date,coffee_spent,sleep_hours,study_hours,mood,exam\n"
        "Anna,2024-06-01,100,7,5,ok,Math\n"
        "Anna,2024-06-02,200,7,5,ok,Math\n",
        encoding="utf-8",
    )

    result = build_result("median-coffee", [str(file_path)])

    assert result.headers == ["student", "median_coffee"]
    assert result.rows == [["Anna", "150"]]


def test_main_returns_error_for_missing_file(capsys: pytest.CaptureFixture[str]) -> None:
    exit_code = main(["--files", "missing.csv", "--report", "median-coffee"])

    captured = capsys.readouterr()

    assert exit_code == 1
    assert "File not found" in captured.err
