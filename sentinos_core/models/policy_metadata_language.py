from enum import Enum


class PolicyMetadataLanguage(str, Enum):
    REGO = "rego"

    def __str__(self) -> str:
        return str(self.value)
