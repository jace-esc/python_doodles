import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location(
    "level_order_solution", Path(__file__).parent / "solution.py"
)
_module = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_module)
TreeNode = _module.TreeNode
level_order = _module.level_order


def build_tree(values):
    """Build a tree from a LeetCode-style level-order list (None = missing child)."""
    if not values or values[0] is None:
        return None

    root = TreeNode(values[0])
    queue = [root]
    i = 1
    while queue and i < len(values):
        node = queue.pop(0)
        if i < len(values) and values[i] is not None:
            node.left = TreeNode(values[i])
            queue.append(node.left)
        i += 1
        if i < len(values) and values[i] is not None:
            node.right = TreeNode(values[i])
            queue.append(node.right)
        i += 1
    return root


def test_example_1():
    root = build_tree([3, 9, 20, None, None, 15, 7])
    assert level_order(root) == [[3], [9, 20], [15, 7]]


def test_single_node():
    root = build_tree([1])
    assert level_order(root) == [[1]]


def test_empty_tree():
    assert level_order(None) == []


def test_left_skewed_tree():
    root = TreeNode(1, left=TreeNode(2, left=TreeNode(3)))
    assert level_order(root) == [[1], [2], [3]]


def test_right_skewed_tree():
    root = TreeNode(1, right=TreeNode(2, right=TreeNode(3)))
    assert level_order(root) == [[1], [2], [3]]


def test_partial_level_with_gaps():
    root = build_tree([1, 2, 3, None, 4, None, 5])
    assert level_order(root) == [[1], [2, 3], [4, 5]]
