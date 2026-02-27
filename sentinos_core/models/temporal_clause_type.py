from enum import Enum


class TemporalClauseType(str, Enum):
    REQUIRE_APPROVAL_WITHIN = "require_approval_within"

    def __str__(self) -> str:
        return str(self.value)
