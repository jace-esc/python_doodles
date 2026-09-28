import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location(
    "valid_parentheses_solution", Path(__file__).parent / "solution.py"
)
_module = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_module)
is_valid = _module.is_valid


def test_example_1():
    assert is_valid("()") is True


def test_example_2_mixed_types():
    assert is_valid("()[]{}") is True


def test_example_3_mismatched_types():
    assert is_valid("(]") is False


def test_example_4_wrong_order():
    assert is_valid("([)]") is False


def test_example_5_nested():
    assert is_valid("{[]}") is True


def test_single_open_bracket():
    assert is_valid("(") is False


def test_single_close_bracket():
    assert is_valid(")") is False


def test_extra_closing_bracket():
    assert is_valid("()]") is False


def test_deeply_nested_valid():
    assert is_valid("((([{}])))") is True
