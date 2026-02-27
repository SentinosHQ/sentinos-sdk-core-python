from enum import Enum


class ChronosSnapshotSchemaStatus(str, Enum):
    PENDING = "pending"
    READY = "ready"

    def __str__(self) -> str:
        return str(self.value)
