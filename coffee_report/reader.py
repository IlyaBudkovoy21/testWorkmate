from __future__ import annotations

import csv
from pathlib import Path

from coffee_report.models import StudentCoffeeRecord


class CsvReadError(Exception):
    """Raised when report input files cannot be read."""


def read_records(file_paths: list[str]) -> list[StudentCoffeeRecord]:
    records: list[StudentCoffeeRecord] = []
    for raw_path in file_paths:
        path = Path(raw_path)
        if not path.exists():
            raise FileNotFoundError(f"File not found: {path}")

        with path.open(newline="", encoding="utf-8") as csv_file:
            reader = csv.DictReader(csv_file)
            for row in reader:
                try:
                    student = row["student"]
                    coffee_spent = int(row["coffee_spent"])
                except (
                    KeyError,
                    TypeError,
                    ValueError,
                ) as exc:
                    raise CsvReadError(f"Invalid CSV structure in {path}") from exc

                records.append(StudentCoffeeRecord(student=student, coffee_spent=coffee_spent))

    return records
