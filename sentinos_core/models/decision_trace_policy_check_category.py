from enum import Enum


class DecisionTracePolicyCheckCategory(str, Enum):
    PERMISSION = "permission"
    APPROVAL = "approval"
    BUDGET = "budget"
    PRIVACY = "privacy"
    HANDOFF = "handoff"
    IDENTITY = "identity"
    TOOL = "tool"
    CONTEXT = "context"
    OTHER = "other"

    def __str__(self) -> str:
        return str(self.value)
