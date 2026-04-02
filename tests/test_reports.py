from __future__ import annotations

from coffee_report.models import StudentCoffeeRecord
from coffee_report.reader import read_records
from coffee_report.reports import MedianCoffeeReport


def test_median_coffee_report_aggregates_and_sorts() -> None:
    records = [
        StudentCoffeeRecord("Ivan", 100),
        StudentCoffeeRecord("Anna", 300),
        StudentCoffeeRecord("Ivan", 200),
        StudentCoffeeRecord("Anna", 100),
        StudentCoffeeRecord("Boris", 250),
    ]

    report = MedianCoffeeReport()

    assert report.build(records) == [("Boris", 250), ("Anna", 200), ("Ivan", 150)]


def test_read_records_reads_multiple_files(tmp_path) -> None:
    first = tmp_path / "first.csv"
    first.write_text(
        "student,date,coffee_spent,sleep_hours,study_hours,mood,exam\n"
        "Anna,2024-06-01,100,7,5,ok,Math\n",
        encoding="utf-8",
    )
    second = tmp_path / "second.csv"
    second.write_text(
        "student,date,coffee_spent,sleep_hours,study_hours,mood,exam\n"
        "Ivan,2024-06-01,250,6,8,ok,Math\n",
        encoding="utf-8",
    )

    records = read_records([str(first), str(second)])

    assert records == [
        StudentCoffeeRecord("Anna", 100),
        StudentCoffeeRecord("Ivan", 250),
    ]
