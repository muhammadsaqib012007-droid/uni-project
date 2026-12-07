# ==============================================================================
# Module: COM5013 Algorithms and Data Structures
# Student Name: Muhammad Saqib
# Roll Number / Student ID: 22430302
# ==============================================================================
"""Binary Min-Heap implementation."""

from typing import Generic, List, Optional, TypeVar

T = TypeVar("T")


class MinHeap(Generic[T]):
    """List-based Binary Min-Heap with O(1) peek and O(log n) push/pop."""

    def __init__(self) -> None:
        self._data: List[T] = []

    def __len__(self) -> int:
        return len(self._data)

    def is_empty(self) -> bool:
        return len(self._data) == 0

    def peek(self) -> Optional[T]:
        """Returns the smallest item without removing it."""
        return self._data[0] if self._data else None

    def push(self, item: T) -> None:
        """Adds an item and bubbles it up to maintain heap order."""
        self._data.append(item)
        self._sift_up(len(self._data) - 1)

    def pop_min(self) -> Optional[T]:
        """Removes and returns the smallest item."""
        if not self._data:
            return None
        if len(self._data) == 1:
            return self._data.pop()
        root = self._data[0]
        self._data[0] = self._data.pop()
        self._sift_down(0)
        return root

    def _sift_up(self, index: int) -> None:
        while index > 0:
            parent = (index - 1) // 2
            if self._data[index] < self._data[parent]:
                self._data[index], self._data[parent] = self._data[parent], self._data[index]
                index = parent
            else:
                break

    def _sift_down(self, index: int) -> None:
        n = len(self._data)
        while True:
            smallest = index
            left = 2 * index + 1
            right = 2 * index + 2
            if left < n and self._data[left] < self._data[smallest]:
                smallest = left
            if right < n and self._data[right] < self._data[smallest]:
                smallest = right
            if smallest != index:
                self._data[index], self._data[smallest] = self._data[smallest], self._data[index]
                index = smallest
            else:
                break
