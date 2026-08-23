import json
from typing import Any

from .engine import DiffEngine
from .models import Operation, Patch


def diff(a: Any, b: Any, strict: bool = True) -> Patch:
    """Generate a patch from a to b."""
    engine = DiffEngine(strict=strict)
    return engine.diff(a, b)


def apply_patch(patch: Patch, target: Any, strict: bool = True) -> Any:
    """Apply a patch to target."""
    engine = DiffEngine(strict=strict)
    return engine.apply(patch, target)


def reverse_patch(patch: Patch) -> Patch:
    """Generate a reverse patch."""
    reversed_ops = []
    for op in reversed(patch.operations):
        if op.op == "add":
            reversed_ops.append(Operation(op="remove", path=op.path, old_value=op.value))
        elif op.op == "remove":
            reversed_ops.append(Operation(op="add", path=op.path, value=op.old_value))
        elif op.op == "replace":
            reversed_ops.append(
                Operation(op="replace", path=op.path, value=op.old_value, old_value=op.value)
            )
        else:
            raise NotImplementedError(f"Reverse for {op.op} not implemented")
    return Patch(operations=reversed_ops)


def serialize_patch(patch: Patch) -> str:
    """Serialize patch to JSON string."""
    return json.dumps(patch.to_dict())


def deserialize_patch(data: str) -> Patch:
    """Deserialize patch from JSON string."""
    return Patch.from_dict(json.loads(data))


def snapshot(value: Any) -> str:
    """Create a deterministic snapshot string of the value."""
    return json.dumps(value, sort_keys=True, indent=2)


def compare(a: Any, b: Any) -> bool:
    """Compare two values for equality."""
    return bool(a == b)
