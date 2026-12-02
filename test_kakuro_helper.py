from kakuro_helper import find_combinations


def test_two_cell_minimum_sum():
    assert find_combinations(3, 2) == [(1, 2)]


def test_two_cell_maximum_sum():
    assert find_combinations(17, 2) == [(8, 9)]


def test_all_nine_digits():
    assert find_combinations(45, 9) == [(1, 2, 3, 4, 5, 6, 7, 8, 9)]


def test_multiple_results():
    assert find_combinations(10, 2) == [(1, 9), (2, 8), (3, 7), (4, 6)]


def test_required_digit():
    assert find_combinations(17, 3, required=[9]) == [(1, 7, 9), (2, 6, 9), (3, 5, 9)]


def test_excluded_digit():
    assert find_combinations(10, 2, excluded=[1]) == [(2, 8), (3, 7), (4, 6)]


def test_impossible_sum_returns_empty():
    assert find_combinations(2, 2) == []
    assert find_combinations(45, 8) == []
