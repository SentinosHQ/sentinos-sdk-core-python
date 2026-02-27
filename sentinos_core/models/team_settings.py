from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from dateutil.parser import isoparse

T = TypeVar("T", bound="TeamSettings")


@_attrs_define
class TeamSettings:
    """
    Attributes:
        org_id (UUID):
        allow_user_team_create (bool):
        allow_membership_self_manage (bool):
        updated_at (datetime.datetime):
    """

    org_id: UUID
    allow_user_team_create: bool
    allow_membership_self_manage: bool
    updated_at: datetime.datetime

    def to_dict(self) -> dict[str, Any]:
        org_id = str(self.org_id)

        allow_user_team_create = self.allow_user_team_create

        allow_membership_self_manage = self.allow_membership_self_manage

        updated_at = self.updated_at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "org_id": org_id,
                "allow_user_team_create": allow_user_team_create,
                "allow_membership_self_manage": allow_membership_self_manage,
                "updated_at": updated_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        org_id = UUID(d.pop("org_id"))

        allow_user_team_create = d.pop("allow_user_team_create")

        allow_membership_self_manage = d.pop("allow_membership_self_manage")

        updated_at = isoparse(d.pop("updated_at"))

        team_settings = cls(
            org_id=org_id,
            allow_user_team_create=allow_user_team_create,
            allow_membership_self_manage=allow_membership_self_manage,
            updated_at=updated_at,
        )

        return team_settings
