"""Entry points for CLI and visual bubble sort demonstrations."""

from __future__ import annotations

import argparse

from sorting import (
    bubble_pass,
    bubble_sort,
    generate_list,
    parse_numbers,
    should_swap,
    swap,
)
from visualization import (
    display_list,
    run_pygame_bubble_visualization,
    run_terminal_bubble_visualization,
)


def run_cli() -> None:
    """Simple command-line interface for the learning app."""
    print("Bubble Sort Skeleton")
    print("Type numbers separated by spaces. Example: 7 3 9 1")

    raw = input("Numbers: ").strip()

    if not raw:
        print("No input provided.")
        return

    try:
        values = parse_numbers(raw)
    except ValueError:
        print("Invalid input. Please enter integers separated by spaces.")
        return

    if not values:
        print("No numbers provided.")
        return

    sorted_values, pass_count = bubble_sort(values)
    print(f"Original: {values}")
    print(f"Sorted:   {sorted_values}")
    print(f"Passes:   {pass_count}")


def run_plain_demo(size: int) -> None:
    """Show before/after without animation."""
    arr = generate_list(size)
    print("Before:", arr)
    sorted_arr, pass_count = bubble_sort(arr)
    print("After: ", sorted_arr)
    print("Passes:", pass_count)


def run_terminal_demo(size: int, delay: float) -> None:
    """Run terminal visualization (step-by-step animation)."""
    arr = generate_list(size)
    print("Starting terminal visualization...")
    passes = run_terminal_bubble_visualization(arr, delay=delay)
    print("Sorted:", arr)
    print("Passes:", passes)


def run_pygame_demo(size: int, delay_ms: int) -> None:
    """Run pygame bar visualization with controls."""
    arr = generate_list(size)
    try:
        passes = run_pygame_bubble_visualization(arr, delay_ms=delay_ms)
    except RuntimeError as error:
        print(error)
        return
    print("Sorted:", arr)
    print("Passes:", passes)


def main() -> None:
    """Program entry point.

    Modes:
    - cli: parse user-entered numbers and sort once
    - plain: random list before/after
    - terminal: terminal animation
    - pygame: graphical animation
    """
    parser = argparse.ArgumentParser(description="Bubble sort demos and visualizations")
    parser.add_argument(
        "--mode",
        choices=["cli", "plain", "terminal", "pygame"],
        default="cli",
        help="Execution mode",
    )
    parser.add_argument(
        "--size", type=int, default=20, help="Random list size for non-cli modes"
    )
    parser.add_argument(
        "--delay",
        type=float,
        default=0.3,
        help="Terminal frame delay in seconds",
    )
    parser.add_argument(
        "--delay-ms",
        type=int,
        default=100,
        help="Pygame frame delay in milliseconds",
    )
    args = parser.parse_args()

    if args.mode == "cli":
        run_cli()
    elif args.mode == "plain":
        run_plain_demo(args.size)
    elif args.mode == "terminal":
        run_terminal_demo(args.size, args.delay)
    else:
        run_pygame_demo(args.size, args.delay_ms)


if __name__ == "__main__":
    main()
