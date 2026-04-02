from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class StudentCoffeeRecord:
    student: str
    coffee_spent: int
