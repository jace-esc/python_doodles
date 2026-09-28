import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location(
    "longest_substring_solution", Path(__file__).parent / "solution.py"
)
_module = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_module)
length_of_longest_substring = _module.length_of_longest_substring


def test_example_1():
    assert length_of_longest_substring("abcabcbb") == 3


def test_example_2_all_same_char():
    assert length_of_longest_substring("bbbbb") == 1


def test_example_3_subsequence_trap():
    assert length_of_longest_substring("pwwkew") == 3


def test_empty_string():
    assert length_of_longest_substring("") == 0


def test_single_char():
    assert length_of_longest_substring("a") == 1


def test_all_unique():
    assert length_of_longest_substring("abcdef") == 6


def test_repeat_at_start_and_end():
    assert length_of_longest_substring("abba") == 2


def test_spaces_and_digits():
    assert length_of_longest_substring("a1 b2 a1") == 5
