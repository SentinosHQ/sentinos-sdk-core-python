from enum import Enum


class SCIMJITPrecedence(str, Enum):
    JIT_FIRST = "JIT_FIRST"
    SCIM_FIRST = "SCIM_FIRST"

    def __str__(self) -> str:
        return str(self.value)
