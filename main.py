"""Bubble sort learning skeleton.

Goal:
- Keep this app runnable from day one.
- Let you implement bubble sort in small steps using TODOs.
"""

from typing import List, Tuple


def parse_numbers(raw_text: str) -> List[int]:
    """Convert user text like '5 2 9 1' into a list of ints.

    TODO:
    1) Split the input string into chunks.
    2) Convert each chunk to an int.
    3) Return the resulting list.
    """
    # Temporary placeholder so the app can run before you implement parsing.
    return []


def should_swap(left: int, right: int) -> bool:
    """Return True if two neighboring numbers are out of order.

    TODO:
    - For ascending sort, decide when left and right should be swapped.
    """
    # TODO: Replace with real comparison logic.
    return False


def bubble_pass(data: List[int], end_index: int) -> int:
    """Perform one pass over data[0:end_index].

    Return value:
    - Number of swaps done in this pass.

    TODO:
    1) Loop from index 0 up to end_index - 1.
    2) Compare neighbors with should_swap(...).
    3) Swap when needed.
    4) Count how many swaps happened.
    """
    # TODO: Replace with one full bubble-sort pass.
    return 0


def bubble_sort(numbers: List[int]) -> Tuple[List[int], int]:
    """Sort numbers with bubble sort.

    Returns:
    - A sorted copy of numbers
    - The number of passes executed

    TODO:
    1) Copy the input list (do not mutate the original).
    2) Repeatedly call bubble_pass(...), shrinking the unsorted section each time.
    3) Stop early when a pass does 0 swaps.
    """
    # Placeholder implementation: copy without sorting.
    sorted_copy = numbers.copy()
    passes = 0
    return sorted_copy, passes


def run_cli() -> None:
    """Simple command-line interface for the learning app."""
    print("Bubble Sort Skeleton")
    print("Type numbers separated by spaces. Example: 7 3 9 1")

    raw = input("Numbers: ").strip()

    if not raw:
        print("No input provided.")
        return

    values = parse_numbers(raw)

    # TODO: Improve validation after parse_numbers is implemented.
    if not values:
        print("Could not parse numbers yet. Implement parse_numbers first.")
        return

    sorted_values, pass_count = bubble_sort(values)
    print(f"Original: {values}")
    print(f"Sorted:   {sorted_values}")
    print(f"Passes:   {pass_count}")


if __name__ == "__main__":
    run_cli()

