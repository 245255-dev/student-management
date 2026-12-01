"""Central constants for the Student Management System."""

MIN_MARK: int = 0
MAX_MARK: int = 100

# Grade thresholds: (minimum mark, grade), checked from highest to lowest
GRADE_THRESHOLDS: tuple = (
    (90, "A"),
    (80, "B"),
    (70, "C"),
    (60, "D"),
    (0, "F"),
)
JOB_DELAY_SECONDS: float = 2.0
VALID_MODES: tuple = ("sequential", "threaded", "async")