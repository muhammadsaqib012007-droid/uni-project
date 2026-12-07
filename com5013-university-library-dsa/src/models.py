# ==============================================================================
# Module: COM5013 Algorithms and Data Structures
# Student Name: Muhammad Saqib
# Roll Number / Student ID: 22430302
# ==============================================================================
"""Data models for books and loans in the library system."""

from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class BookItem:
    """Stores details for a book in the library catalogue."""
    isbn: int
    title: str
    author: str
    publication_year: int
    total_copies: int = 1
    available_copies: int = 1

    def __post_init__(self) -> None:
        if self.isbn < 0:
            raise ValueError("ISBN cannot be negative.")
        if self.total_copies < 0 or self.available_copies < 0:
            raise ValueError("Copy counts cannot be negative.")
        if self.available_copies > self.total_copies:
            raise ValueError("Available copies cannot exceed total copies.")


@dataclass(order=True)
class LoanRecord:
    """Stores an active loan, ordered by due_timestamp for the MinHeap."""
    due_timestamp: float
    loan_id: str
    isbn: int
    student_id: str
    borrowed_at: float
    returned: bool = False

    def is_overdue(self, current_timestamp: Optional[float] = None) -> bool:
        """Returns True if the loan is unreturned and past its due date."""
        now = current_timestamp if current_timestamp is not None else datetime.now().timestamp()
        return not self.returned and now > self.due_timestamp
