from enum import Enum


class KernelResolveEscalationBodyStatus(str, Enum):
    APPROVED = "APPROVED"
    CANCELLED = "CANCELLED"
    DENIED = "DENIED"

    def __str__(self) -> str:
        return str(self.value)
