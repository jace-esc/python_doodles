import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location(
    "merge_intervals_solution", Path(__file__).parent / "solution.py"
)
_module = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_module)
merge = _module.merge


def test_example_1():
    assert merge([[1, 3], [2, 6], [8, 10], [15, 18]]) == [[1, 6], [8, 10], [15, 18]]


def test_example_2_touching_intervals():
    assert merge([[1, 4], [4, 5]]) == [[1, 5]]


def test_single_interval():
    assert merge([[1, 4]]) == [[1, 4]]


def test_no_overlaps():
    assert merge([[1, 2], [3, 4], [5, 6]]) == [[1, 2], [3, 4], [5, 6]]


def test_all_overlap_into_one():
    assert merge([[1, 10], [2, 3], [4, 5], [6, 7]]) == [[1, 10]]


def test_unsorted_input():
    assert merge([[15, 18], [1, 3], [8, 10], [2, 6]]) == [[1, 6], [8, 10], [15, 18]]


def test_identical_intervals():
    assert merge([[1, 3], [1, 3]]) == [[1, 3]]
