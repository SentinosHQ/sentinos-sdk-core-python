from enum import Enum


class DecisionTracePolicyCheckStatus(str, Enum):
    CHECKED = "CHECKED"
    ALLOWED = "ALLOWED"
    DENIED = "DENIED"
    ESCALATED = "ESCALATED"
    SHADOWED = "SHADOWED"

    def __str__(self) -> str:
        return str(self.value)
