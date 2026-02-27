from enum import Enum


class TeamMembershipRecordProvisionedBy(str, Enum):
    SAML_MAPPING = "SAML_MAPPING"
    SCIM = "SCIM"
    SERVICE_ACCOUNT = "SERVICE_ACCOUNT"
    USER = "USER"

    def __str__(self) -> str:
        return str(self.value)
