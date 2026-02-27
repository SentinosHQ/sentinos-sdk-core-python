from enum import Enum


class MembershipStatus(str, Enum):
    ACTIVE = "ACTIVE"
    INVITED = "INVITED"
    REMOVED = "REMOVED"
    SUSPENDED = "SUSPENDED"

    def __str__(self) -> str:
        return str(self.value)
