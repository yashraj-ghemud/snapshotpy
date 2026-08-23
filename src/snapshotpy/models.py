from dataclasses import dataclass, field
from typing import Any, Literal, Optional

OpType = Literal["add", "remove", "replace", "move", "copy", "test"]

@dataclass
class Operation:
    """Represents a single mutation operation on a data structure."""
    op: OpType
    path: str
    value: Any = None
    from_path: Optional[str] = None
    old_value: Any = None

    def to_dict(self) -> dict[str, Any]:
        """Serialize the operation to a dictionary."""
        d: dict[str, Any] = {"op": self.op, "path": self.path}
        if self.op in ("add", "replace", "test"):
            d["value"] = self.value
        if self.op in ("move", "copy"):
            d["from"] = self.from_path
        if self.old_value is not None:
            d["old_value"] = self.old_value
        return d

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "Operation":
        """Deserialize an operation from a dictionary."""
        return cls(
            op=d["op"],
            path=d["path"],
            value=d.get("value"),
            from_path=d.get("from"),
            old_value=d.get("old_value")
        )

@dataclass
class Patch:
    """A collection of operations that transition one state to another."""
    operations: list[Operation] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        """Serialize the patch to a dictionary."""
        return {"operations": [op.to_dict() for op in self.operations]}

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "Patch":
        """Deserialize a patch from a dictionary."""
        return cls(operations=[Operation.from_dict(op) for op in d.get("operations", [])])

class PatchError(Exception):
    """Base class for patch application errors."""
    pass

class PathNotFoundError(PatchError):
    """Raised when a path is not found during patch application."""
    pass

class InvalidOperationError(PatchError):
    """Raised when an operation is invalid for the target."""
    pass
