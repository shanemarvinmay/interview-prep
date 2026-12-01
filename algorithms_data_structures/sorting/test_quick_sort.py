from algorithms_data_structures.sorting.quick_sort import quick_sort


def test_quick_sort_empty_list():
    values = []

    quick_sort(values, 0, len(values) - 1)

    assert values == []


def test_quick_sort_single_element():
    values = [7]

    quick_sort(values, 0, len(values) - 1)

    assert values == [7]


def test_quick_sort_already_sorted():
    values = [1, 2, 3, 4, 5]

    quick_sort(values, 0, len(values) - 1)

    assert values == [1, 2, 3, 4, 5]


def test_quick_sort_reverse_sorted():
    values = [5, 4, 3, 2, 1]

    quick_sort(values, 0, len(values) - 1)

    assert values == [1, 2, 3, 4, 5]


def test_quick_sort_duplicate_values():
    values = [3, 1, 2, 3, 1]

    quick_sort(values, 0, len(values) - 1)

    assert values == [1, 1, 2, 3, 3]


def test_quick_sort_all_equal_values():
    values = [4, 4, 4, 4]

    quick_sort(values, 0, len(values) - 1)

    assert values == [4, 4, 4, 4]


def test_quick_sort_negative_and_zero_values():
    values = [-3, 0, -1, -2]

    quick_sort(values, 0, len(values) - 1)

    assert values == [-3, -2, -1, 0]
