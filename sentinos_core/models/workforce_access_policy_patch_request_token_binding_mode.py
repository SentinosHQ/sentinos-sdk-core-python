from enum import Enum


class WorkforceAccessPolicyPatchRequestTokenBindingMode(str, Enum):
    DISABLED = "DISABLED"
    OPTIONAL = "OPTIONAL"
    REQUIRED = "REQUIRED"

    def __str__(self) -> str:
        return str(self.value)
