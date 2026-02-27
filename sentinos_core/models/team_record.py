from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..models.team_record_provisioning_source import TeamRecordProvisioningSource
from ..types import UNSET, Unset

T = TypeVar("T", bound="TeamRecord")


@_attrs_define
class TeamRecord:
    """
    Attributes:
        team_id (UUID):
        org_id (UUID):
        name (str):
        handle (str):
        is_managed (bool):
        provisioning_source (TeamRecordProvisioningSource):
        created_at (datetime.datetime):
        updated_at (datetime.datetime):
        description (str | Unset):
    """

    team_id: UUID
    org_id: UUID
    name: str
    handle: str
    is_managed: bool
    provisioning_source: TeamRecordProvisioningSource
    created_at: datetime.datetime
    updated_at: datetime.datetime
    description: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        team_id = str(self.team_id)

        org_id = str(self.org_id)

        name = self.name

        handle = self.handle

        is_managed = self.is_managed

        provisioning_source = self.provisioning_source.value

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        description = self.description

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "team_id": team_id,
                "org_id": org_id,
                "name": name,
                "handle": handle,
                "is_managed": is_managed,
                "provisioning_source": provisioning_source,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        team_id = UUID(d.pop("team_id"))

        org_id = UUID(d.pop("org_id"))

        name = d.pop("name")

        handle = d.pop("handle")

        is_managed = d.pop("is_managed")

        provisioning_source = TeamRecordProvisioningSource(d.pop("provisioning_source"))

        created_at = isoparse(d.pop("created_at"))

        updated_at = isoparse(d.pop("updated_at"))

        description = d.pop("description", UNSET)

        team_record = cls(
            team_id=team_id,
            org_id=org_id,
            name=name,
            handle=handle,
            is_managed=is_managed,
            provisioning_source=provisioning_source,
            created_at=created_at,
            updated_at=updated_at,
            description=description,
        )

        return team_record
