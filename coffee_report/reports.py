from __future__ import annotations

from abc import ABC, abstractmethod
from collections import defaultdict
from statistics import median

from coffee_report.models import StudentCoffeeRecord


class Report(ABC):
    name: str

    @abstractmethod
    def build(self, records: list[StudentCoffeeRecord]) -> list[tuple[str, int | float]]:
        raise NotImplementedError


class MedianCoffeeReport(Report):
    name = "median-coffee"

    def build(self, records: list[StudentCoffeeRecord]) -> list[tuple[str, int | float]]:
        grouped: dict[str, list[int]] = defaultdict(list)
        for record in records:
            grouped[record.student].append(record.coffee_spent)

        rows = [(student, median(values)) for student, values in grouped.items()]
        rows.sort(key=lambda row: (-float(row[1]), row[0]))
        return rows


REPORTS: dict[str, type[Report]] = {
    MedianCoffeeReport.name: MedianCoffeeReport,
}
