import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location(
    "top_k_frequent_solution", Path(__file__).parent / "solution.py"
)
_module = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_module)
top_k_frequent = _module.top_k_frequent


def test_example_1():
    assert set(top_k_frequent([1, 1, 1, 2, 2, 3], 2)) == {1, 2}


def test_example_2_single_element():
    assert top_k_frequent([1], 1) == [1]


def test_k_equals_number_of_uniques():
    result = top_k_frequent([4, 4, 5, 5, 6], 3)
    assert set(result) == {4, 5, 6}
    assert len(result) == 3


def test_negative_numbers():
    assert set(top_k_frequent([-1, -1, -1, -2, -3, -3], 2)) == {-1, -3}


def test_returns_exactly_k_elements():
    result = top_k_frequent([1, 2, 3, 1, 2, 1, 4, 4, 4, 4], 2)
    assert len(result) == 2
    assert set(result) == {1, 4}


def test_no_duplicates_in_result():
    result = top_k_frequent([5, 5, 5, 5], 1)
    assert result == [5]
