from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..models.team_membership_record_provisioned_by import TeamMembershipRecordProvisionedBy
from ..models.team_membership_record_team_role import TeamMembershipRecordTeamRole
from ..types import UNSET, Unset

T = TypeVar("T", bound="TeamMembershipRecord")


@_attrs_define
class TeamMembershipRecord:
    """
    Attributes:
        team_membership_id (UUID):
        team_id (UUID):
        membership_id (UUID):
        team_role (TeamMembershipRecordTeamRole):
        provisioned_by (TeamMembershipRecordProvisionedBy):
        created_at (datetime.datetime):
        provisioned_by_id (UUID | Unset):
    """

    team_membership_id: UUID
    team_id: UUID
    membership_id: UUID
    team_role: TeamMembershipRecordTeamRole
    provisioned_by: TeamMembershipRecordProvisionedBy
    created_at: datetime.datetime
    provisioned_by_id: UUID | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        team_membership_id = str(self.team_membership_id)

        team_id = str(self.team_id)

        membership_id = str(self.membership_id)

        team_role = self.team_role.value

        provisioned_by = self.provisioned_by.value

        created_at = self.created_at.isoformat()

        provisioned_by_id: str | Unset = UNSET
        if not isinstance(self.provisioned_by_id, Unset):
            provisioned_by_id = str(self.provisioned_by_id)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "team_membership_id": team_membership_id,
                "team_id": team_id,
                "membership_id": membership_id,
                "team_role": team_role,
                "provisioned_by": provisioned_by,
                "created_at": created_at,
            }
        )
        if provisioned_by_id is not UNSET:
            field_dict["provisioned_by_id"] = provisioned_by_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        team_membership_id = UUID(d.pop("team_membership_id"))

        team_id = UUID(d.pop("team_id"))

        membership_id = UUID(d.pop("membership_id"))

        team_role = TeamMembershipRecordTeamRole(d.pop("team_role"))

        provisioned_by = TeamMembershipRecordProvisionedBy(d.pop("provisioned_by"))

        created_at = isoparse(d.pop("created_at"))

        _provisioned_by_id = d.pop("provisioned_by_id", UNSET)
        provisioned_by_id: UUID | Unset
        if isinstance(_provisioned_by_id, Unset):
            provisioned_by_id = UNSET
        else:
            provisioned_by_id = UUID(_provisioned_by_id)

        team_membership_record = cls(
            team_membership_id=team_membership_id,
            team_id=team_id,
            membership_id=membership_id,
            team_role=team_role,
            provisioned_by=provisioned_by,
            created_at=created_at,
            provisioned_by_id=provisioned_by_id,
        )

        return team_membership_record
