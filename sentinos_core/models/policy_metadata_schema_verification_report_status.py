from enum import Enum


class PolicyMetadataSchemaVerificationReportStatus(str, Enum):
    FAIL = "FAIL"
    PASS = "PASS"
    UNKNOWN = "UNKNOWN"

    def __str__(self) -> str:
        return str(self.value)
