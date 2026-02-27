from enum import Enum


class PolicyStatus(str, Enum):
    DRAFT = "draft"
    PROD = "prod"
    STAGING = "staging"

    def __str__(self) -> str:
        return str(self.value)
