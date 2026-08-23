import pytest

from snapshotpy import InvalidOperationError, PathNotFoundError, apply_patch, diff


def test_nested_lists():
    a = {"items": [1, 2, 3]}
    b = {"items": [1, 4, 3]}
    p = diff(a, b)
    c = apply_patch(p, a)
    assert c == b

def test_invalid_path():
    a = {"x": 1}
    b = {"y": 2}
    p = diff(a, b)
    with pytest.raises(PathNotFoundError):
        apply_patch(p, {"z": 3})

def test_invalid_root_op():
    from snapshotpy.models import Operation, Patch
    p = Patch(operations=[Operation(op="add", path="/", value=1)])
    with pytest.raises(InvalidOperationError):
        apply_patch(p, {})
