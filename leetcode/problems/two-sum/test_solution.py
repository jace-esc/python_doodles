import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location(
    "two_sum_solution", Path(__file__).parent / "solution.py"
)
_module = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_module)
two_sum = _module.two_sum


def assert_valid_pair(nums, target, result):
    assert len(result) == 2
    i, j = result
    assert i != j
    assert nums[i] + nums[j] == target


def test_example_1():
    nums, target = [2, 7, 11, 15], 9
    assert_valid_pair(nums, target, two_sum(nums, target))


def test_example_2():
    nums, target = [3, 2, 4], 6
    assert_valid_pair(nums, target, two_sum(nums, target))


def test_example_3_duplicates():
    nums, target = [3, 3], 6
    assert sorted(two_sum(nums, target)) == [0, 1]


def test_negative_numbers():
    nums, target = [-3, 4, 3, 90], 0
    assert_valid_pair(nums, target, two_sum(nums, target))


def test_solution_is_at_the_end():
    nums, target = [1, 2, 3, 4, 5], 9
    assert sorted(two_sum(nums, target)) == [3, 4]


def test_minimum_length_input():
    nums, target = [5, 5], 10
    assert sorted(two_sum(nums, target)) == [0, 1]
