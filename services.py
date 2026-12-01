"""Business logic: validation, grade calculation and record storage."""
from typing import Dict, List, Optional

from config import GRADE_THRESHOLDS, MAX_MARK, MIN_MARK


def calculate_grade(mark: float) -> str:
    """Return the letter grade for a mark between MIN_MARK and MAX_MARK.

    Raises:
        TypeError: if mark is not a number.
        ValueError: if mark is outside the valid range.
    """
    if isinstance(mark, bool) or not isinstance(mark, (int, float)):
        raise TypeError("mark must be a number")
    if mark < MIN_MARK or mark > MAX_MARK:
        raise ValueError(f"mark must be between {MIN_MARK} and {MAX_MARK}")
    for threshold, grade in GRADE_THRESHOLDS:
        if mark >= threshold:
            return grade
    raise ValueError("no grade found")


def validate_student(data: Optional[dict]) -> Optional[str]:
    """Return an error message if the payload is invalid, otherwise None."""
    if not isinstance(data, dict):
        return "JSON body required"
    name = data.get("name")
    if not isinstance(name, str) or not name.strip():
        return "name must be a non-empty string"
    mark = data.get("mark")
    if isinstance(mark, bool) or not isinstance(mark, (int, float)):
        return "mark must be a number"
    if mark < MIN_MARK or mark > MAX_MARK:
        return f"mark must be between {MIN_MARK} and {MAX_MARK}"
    return None


class StudentStore:
    """In-memory record storage with unique auto-incrementing IDs."""

    def __init__(self) -> None:
        self._students: Dict[int, dict] = {}
        self._next_id: int = 1

    def list(self) -> List[dict]:
        """Return all student records."""
        return list(self._students.values())

    def create(self, name: str, mark: float) -> dict:
        """Create a record with a new unique ID and return it."""
        record = {"id": self._next_id, "name": name.strip(), "mark": mark}
        self._students[self._next_id] = record
        self._next_id += 1
        return record

    def update(self, student_id: int, name: str, mark: float) -> Optional[dict]:
        """Update a record, or return None if the ID does not exist."""
        if student_id not in self._students:
            return None
        self._students[student_id].update(name=name.strip(), mark=mark)
        return self._students[student_id]

    def delete(self, student_id: int) -> bool:
        """Delete a record. Return True if it existed."""
        return self._students.pop(student_id, None) is not None