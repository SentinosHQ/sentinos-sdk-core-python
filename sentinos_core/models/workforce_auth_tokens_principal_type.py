from enum import Enum


class WorkforceAuthTokensPrincipalType(str, Enum):
    WORKFORCE = "WORKFORCE"

    def __str__(self) -> str:
        return str(self.value)
