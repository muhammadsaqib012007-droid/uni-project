# ==============================================================================
# Module: COM5013 Algorithms and Data Structures
# Student Name: Muhammad Saqib
# Roll Number / Student ID: 22430302
# ==============================================================================
"""Stable Merge Sort implementation."""

from typing import Callable, List, Optional, TypeVar

T = TypeVar("T")


def merge_sort(items: List[T], key_func: Optional[Callable[[T], object]] = None) -> List[T]:
    """Sorts a list in O(n log n) time while keeping equal items in their original order."""
    n = len(items)
    if n <= 1:
        return list(items)
    mid = n // 2
    left_half = merge_sort(items[:mid], key_func)
    right_half = merge_sort(items[mid:], key_func)
    return _merge(left_half, right_half, key_func)


def _merge(left: List[T], right: List[T], key_func: Optional[Callable[[T], object]]) -> List[T]:
    merged: List[T] = []
    i = 0
    j = 0
    while i < len(left) and j < len(right):
        left_key = key_func(left[i]) if key_func else left[i]
        right_key = key_func(right[j]) if key_func else right[j]
        # Using <= keeps the sort stable when two items have the same key
        if left_key <= right_key:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged
