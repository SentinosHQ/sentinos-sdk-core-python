from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..models.membership_status import MembershipStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="Membership")


@_attrs_define
class Membership:
    """
    Attributes:
        membership_id (UUID):
        org_id (UUID):
        principal_id (UUID):
        status (MembershipStatus):
        created_at (datetime.datetime):
        joined_at (datetime.datetime | Unset):
        roles (list[str] | Unset):
    """

    membership_id: UUID
    org_id: UUID
    principal_id: UUID
    status: MembershipStatus
    created_at: datetime.datetime
    joined_at: datetime.datetime | Unset = UNSET
    roles: list[str] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        membership_id = str(self.membership_id)

        org_id = str(self.org_id)

        principal_id = str(self.principal_id)

        status = self.status.value

        created_at = self.created_at.isoformat()

        joined_at: str | Unset = UNSET
        if not isinstance(self.joined_at, Unset):
            joined_at = self.joined_at.isoformat()

        roles: list[str] | Unset = UNSET
        if not isinstance(self.roles, Unset):
            roles = self.roles

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "membership_id": membership_id,
                "org_id": org_id,
                "principal_id": principal_id,
                "status": status,
                "created_at": created_at,
            }
        )
        if joined_at is not UNSET:
            field_dict["joined_at"] = joined_at
        if roles is not UNSET:
            field_dict["roles"] = roles

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        membership_id = UUID(d.pop("membership_id"))

        org_id = UUID(d.pop("org_id"))

        principal_id = UUID(d.pop("principal_id"))

        status = MembershipStatus(d.pop("status"))

        created_at = isoparse(d.pop("created_at"))

        _joined_at = d.pop("joined_at", UNSET)
        joined_at: datetime.datetime | Unset
        if isinstance(_joined_at, Unset):
            joined_at = UNSET
        else:
            joined_at = isoparse(_joined_at)

        roles = cast(list[str], d.pop("roles", UNSET))

        membership = cls(
            membership_id=membership_id,
            org_id=org_id,
            principal_id=principal_id,
            status=status,
            created_at=created_at,
            joined_at=joined_at,
            roles=roles,
        )

        return membership
