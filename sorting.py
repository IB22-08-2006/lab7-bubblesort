"""Sorting logic and data helpers for bubble sort demos."""

from __future__ import annotations

import random
from typing import Callable, List, Optional, Sequence, Tuple

CompareCallback = Callable[[Sequence[int], int, int, int], None]


def swap(arr: List[int], i: int, j: int) -> None:
    """Swap two elements in-place in arr."""
    arr[i], arr[j] = arr[j], arr[i]


def parse_numbers(raw_text: str) -> List[int]:
    """Convert user text like '5 2 9 1' into a list of ints."""
    chunks = raw_text.split()
    values: List[int] = []

    for chunk in chunks:
        values.append(int(chunk))

    return values


def should_swap(left: int, right: int) -> bool:
    """Return True if two neighboring numbers are out of order."""
    return left > right


def bubble_pass(data: List[int], end_index: int) -> int:
    """Perform one pass over data[0:end_index] and return swap count."""
    swaps = 0

    for index in range(0, end_index - 1):
        if should_swap(data[index], data[index + 1]):
            swap(data, index, index + 1)
            swaps += 1

    return swaps


def bubble_sort(numbers: List[int]) -> Tuple[List[int], int]:
    """Sort numbers with bubble sort and return (sorted_copy, pass_count)."""
    sorted_copy = numbers.copy()

    if len(sorted_copy) < 2:
        return sorted_copy, 0

    passes = 0
    unsorted_end = len(sorted_copy)

    while unsorted_end > 1:
        swaps = bubble_pass(sorted_copy, unsorted_end)
        passes += 1

        if swaps == 0:
            break

        unsorted_end -= 1

    return sorted_copy, passes


def bubble_sort_in_place(
    arr: List[int],
    on_compare: Optional[CompareCallback] = None,
) -> int:
    """Sort arr in place and return the number of executed passes.

    on_compare receives (arr, left_index, right_index, sorted_from_index).
    """
    n = len(arr)

    if n < 2:
        return 0

    passes = 0

    for i in range(n):
        swaps = 0
        sorted_from = n - i

        for j in range(0, n - i - 1):
            if on_compare is not None:
                on_compare(arr, j, j + 1, sorted_from)

            if should_swap(arr[j], arr[j + 1]):
                swap(arr, j, j + 1)
                swaps += 1

        passes += 1

        if swaps == 0:
            break

    return passes


def generate_list(size: int) -> List[int]:
    """Generate a list of random integers in [1, 100]."""
    return [random.randint(1, 100) for _ in range(size)]
