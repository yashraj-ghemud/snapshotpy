import copy
from typing import Any

from .models import InvalidOperationError, Operation, Patch, PathNotFoundError


class DiffEngine:
    """Core engine for computing differences and applying patches."""
    def __init__(self, strict: bool = True):
        self.strict = strict

    def diff(self, a: Any, b: Any, path: str = "") -> Patch:
        """Compute the patch required to transform 'a' into 'b'."""
        ops: list[Operation] = []
        self._diff_recursive(a, b, path, ops)
        return Patch(operations=ops)

    def _diff_recursive(self, a: Any, b: Any, path: str, ops: list[Operation]) -> None:
        if type(a) is not type(b):
            ops.append(Operation(op="replace", path=path or "/", value=b, old_value=a))
            return

        if isinstance(a, dict) and isinstance(b, dict):
            for k in a.keys() | b.keys():
                # Simple path construction, could be improved for JSON Pointer
                p = f"{path}/{k}" if path else f"/{k}"
                if k not in a:
                    ops.append(Operation(op="add", path=p, value=b[k]))
                elif k not in b:
                    ops.append(Operation(op="remove", path=p, old_value=a[k]))
                else:
                    self._diff_recursive(a[k], b[k], p, ops)
        elif isinstance(a, list) and isinstance(b, list):
            # Fallback to replace for lists for simplicity in this iteration
            if a != b:
                ops.append(Operation(op="replace", path=path or "/", value=b, old_value=a))
        else:
            if a != b:
                ops.append(Operation(op="replace", path=path or "/", value=b, old_value=a))

    def apply(self, patch: Patch, target: Any) -> Any:
        """Apply a patch to a target object, returning a new object."""
        result = copy.deepcopy(target)
        for op in patch.operations:
            result = self._apply_op(op, result)
        return result

    def _apply_op(self, op: Operation, target: Any) -> Any:
        if op.path == "/":
            if op.op == "replace":
                return op.value
            raise InvalidOperationError("Cannot apply non-replace op to root")
            
        parts = [p for p in op.path.split("/") if p]
        curr = target
        for _, part in enumerate(parts[:-1]):
            if isinstance(curr, dict):
                if part not in curr:
                    raise PathNotFoundError(f"Path not found: {part} in {op.path}")
                curr = curr[part]
            elif isinstance(curr, list):
                try:
                    idx = int(part)
                    curr = curr[idx]
                except (ValueError, IndexError) as e:
                    raise PathNotFoundError(f"Invalid list index: {part} in {op.path}") from e
            else:
                raise PathNotFoundError(f"Cannot traverse through non-container at {part}")
                
        last = parts[-1]
        
        if op.op == "add":
            if isinstance(curr, dict):
                curr[last] = op.value
            elif isinstance(curr, list):
                try:
                    curr.insert(int(last), op.value)
                except ValueError as e:
                    raise InvalidOperationError(f"Invalid list index for add: {last}") from e
        elif op.op == "remove":
            if isinstance(curr, dict):
                if last not in curr:
                    raise PathNotFoundError(f"Key not found for remove: {last}")
                del curr[last]
            elif isinstance(curr, list):
                try:
                    del curr[int(last)]
                except (ValueError, IndexError) as e:
                    raise PathNotFoundError(f"Index not found for remove: {last}") from e
        elif op.op == "replace":
            if isinstance(curr, dict):
                if last not in curr and self.strict:
                    raise PathNotFoundError(f"Key not found for replace: {last}")
                curr[last] = op.value
            elif isinstance(curr, list):
                try:
                    curr[int(last)] = op.value
                except (ValueError, IndexError) as e:
                    raise PathNotFoundError(f"Index not found for replace: {last}") from e
                
        return target
