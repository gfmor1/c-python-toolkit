from __future__ import annotations

from dataclasses import dataclass
from typing import ClassVar, Optional


@dataclass
class Athlete:
    """Base class for athletes.

    This project is intentionally simple (CLI + file persistence).
    The goal is clean, readable code and a predictable, testable data model.
    """

    name: str
    age: int
    country: Optional[str] = None
    salary: Optional[float] = None

    total_athletes: ClassVar[int] = 0  # shared counter

    def __post_init__(self) -> None:
        Athlete.total_athletes += 1

    def __str__(self) -> str:
        return (
            f"Athlete: {self.name}, Age: {self.age}, "
            f"Country: {self.country}, Salary: {self.salary}"
        )

    def printStats(self) -> None:
        """Legacy method kept for compatibility with the original CLI."""
        pass

    def printEndorsement(self) -> None:
        """Legacy method kept for compatibility with the original CLI."""
        pass
