from enum import Enum


class TeamRecordProvisioningSource(str, Enum):
    GITHUB_SYNC = "GITHUB_SYNC"
    MANUAL = "MANUAL"
    SAML = "SAML"
    SCIM = "SCIM"

    def __str__(self) -> str:
        return str(self.value)
