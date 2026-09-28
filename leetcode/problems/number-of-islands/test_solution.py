import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location(
    "number_of_islands_solution", Path(__file__).parent / "solution.py"
)
_module = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_module)
num_islands = _module.num_islands


def test_example_1_one_big_island():
    grid = [
        ["1", "1", "1", "1", "0"],
        ["1", "1", "0", "1", "0"],
        ["1", "1", "0", "0", "0"],
        ["0", "0", "0", "0", "0"],
    ]
    assert num_islands(grid) == 1


def test_example_2_three_islands():
    grid = [
        ["1", "1", "0", "0", "0"],
        ["1", "1", "0", "0", "0"],
        ["0", "0", "1", "0", "0"],
        ["0", "0", "0", "1", "1"],
    ]
    assert num_islands(grid) == 3


def test_single_cell_land():
    assert num_islands([["1"]]) == 1


def test_single_cell_water():
    assert num_islands([["0"]]) == 0


def test_all_water():
    grid = [["0", "0"], ["0", "0"]]
    assert num_islands(grid) == 0


def test_all_land():
    grid = [["1", "1"], ["1", "1"]]
    assert num_islands(grid) == 1


def test_diagonal_does_not_connect():
    grid = [
        ["1", "0"],
        ["0", "1"],
    ]
    assert num_islands(grid) == 2
