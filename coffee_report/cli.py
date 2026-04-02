from __future__ import annotations

import argparse
import sys
from dataclasses import dataclass

from coffee_report.reader import CsvReadError, read_records
from coffee_report.render import format_number, render_table
from coffee_report.reports import REPORTS, Report


@dataclass(frozen=True, slots=True)
class ReportResult:
    headers: list[str]
    rows: list[list[str]]


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Build coffee consumption reports.")
    parser.add_argument("--files", nargs="+", required=True, help="CSV files to process.")
    parser.add_argument("--report", required=True, help="Report name, for example median-coffee.")
    return parser


def get_report(name: str) -> type[Report]:
    try:
        return REPORTS[name]
    except KeyError as exc:
        available = ", ".join(sorted(REPORTS))
        raise ValueError(f"Unknown report: {name}. Available reports: {available}") from exc


def build_result(report_name: str, files: list[str]) -> ReportResult:
    report_cls = get_report(report_name)
    records = read_records(files)
    report = report_cls()
    data = report.build(records)
    rows = [[student, format_number(value)] for student, value in data]
    return ReportResult(headers=["student", "median_coffee"], rows=rows)


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    try:
        result = build_result(args.report, args.files)
    except (FileNotFoundError, ValueError, CsvReadError) as exc:
        print(exc, file=sys.stderr)
        return 1

    print(render_table(result.headers, result.rows))
    return 0
