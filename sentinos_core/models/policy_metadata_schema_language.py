from enum import Enum


class PolicyMetadataSchemaLanguage(str, Enum):
    REGO = "rego"

    def __str__(self) -> str:
        return str(self.value)
