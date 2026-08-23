"""SnapshotPy: a universal object diff, patch, snapshot, and state-change engine.

Authored and maintained by Yashraj Sachin Ghemud.
"""

__author__ = "Yashraj Sachin Ghemud"
__maintainer__ = "Yashraj Sachin Ghemud"
__version__ = "0.1.0"

from .api import (
    apply_patch,
    compare,
    deserialize_patch,
    diff,
    reverse_patch,
    serialize_patch,
    snapshot,
)
from .engine import DiffEngine
from .models import InvalidOperationError, Operation, Patch, PatchError, PathNotFoundError

__all__ = [
    "diff",
    "apply_patch",
    "reverse_patch",
    "serialize_patch",
    "deserialize_patch",
    "snapshot",
    "compare",
    "DiffEngine",
    "Patch",
    "Operation",
    "PatchError",
    "PathNotFoundError",
    "InvalidOperationError",
]
