import pytest

from main import (
    bubble_pass,
    bubble_sort,
    generate_list,
    parse_numbers,
    should_swap,
    swap,
)


def test_parse_numbers_basic_sequence() -> None:
    assert parse_numbers("5 2 9 1") == [5, 2, 9, 1]


def test_parse_numbers_ignores_extra_spaces() -> None:
    assert parse_numbers("  10   -3   7  ") == [10, -3, 7]


def test_parse_numbers_raises_for_non_integer() -> None:
    with pytest.raises(ValueError):
        parse_numbers("1 two 3")


def test_should_swap_for_ascending_order() -> None:
    assert should_swap(4, 2) is True
    assert should_swap(2, 4) is False
    assert should_swap(3, 3) is False


def test_swap_exchanges_positions() -> None:
    data = [1, 2, 3]
    swap(data, 0, 2)
    assert data == [3, 2, 1]


def test_bubble_pass_sorts_one_pass_and_counts_swaps() -> None:
    data = [4, 3, 2, 1]
    swaps = bubble_pass(data, 4)
    assert swaps == 3
    assert data == [3, 2, 1, 4]


def test_bubble_pass_respects_end_index_boundary() -> None:
    data = [3, 2, 1, 0]
    swaps = bubble_pass(data, 3)
    assert swaps == 2
    assert data == [2, 1, 3, 0]


def test_bubble_sort_sorts_numbers() -> None:
    sorted_values, passes = bubble_sort([5, 1, 4, 2, 8])
    assert sorted_values == [1, 2, 4, 5, 8]
    assert passes >= 1


def test_bubble_sort_does_not_mutate_input() -> None:
    original = [3, 1, 2]
    sorted_values, _ = bubble_sort(original)
    assert original == [3, 1, 2]
    assert sorted_values == [1, 2, 3]


def test_bubble_sort_stops_early_on_sorted_input() -> None:
    sorted_values, passes = bubble_sort([1, 2, 3, 4])
    assert sorted_values == [1, 2, 3, 4]
    assert passes == 1


def test_generate_list_size_and_bounds() -> None:
    values = generate_list(20)
    assert len(values) == 20
    assert all(1 <= value <= 100 for value in values)
