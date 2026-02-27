from enum import Enum


class PolicyMetadataSchemaSource(str, Enum):
    NL = "nl"
    REGO = "rego"

    def __str__(self) -> str:
        return str(self.value)
