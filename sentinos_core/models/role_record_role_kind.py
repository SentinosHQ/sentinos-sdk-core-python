from enum import Enum


class RoleRecordRoleKind(str, Enum):
    CUSTOM = "CUSTOM"
    MANAGED = "MANAGED"

    def __str__(self) -> str:
        return str(self.value)
