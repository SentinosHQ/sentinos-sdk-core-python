from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..models.member_record_status import MemberRecordStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="MemberRecord")


@_attrs_define
class MemberRecord:
    """
    Attributes:
        membership_id (UUID):
        principal_id (UUID):
        email (str):
        status (MemberRecordStatus):
        roles (list[str]):
        display_name (str | Unset):
        joined_at (datetime.datetime | Unset):
    """

    membership_id: UUID
    principal_id: UUID
    email: str
    status: MemberRecordStatus
    roles: list[str]
    display_name: str | Unset = UNSET
    joined_at: datetime.datetime | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        membership_id = str(self.membership_id)

        principal_id = str(self.principal_id)

        email = self.email

        status = self.status.value

        roles = self.roles

        display_name = self.display_name

        joined_at: str | Unset = UNSET
        if not isinstance(self.joined_at, Unset):
            joined_at = self.joined_at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "membership_id": membership_id,
                "principal_id": principal_id,
                "email": email,
                "status": status,
                "roles": roles,
            }
        )
        if display_name is not UNSET:
            field_dict["display_name"] = display_name
        if joined_at is not UNSET:
            field_dict["joined_at"] = joined_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        membership_id = UUID(d.pop("membership_id"))

        principal_id = UUID(d.pop("principal_id"))

        email = d.pop("email")

        status = MemberRecordStatus(d.pop("status"))

        roles = cast(list[str], d.pop("roles"))

        display_name = d.pop("display_name", UNSET)

        _joined_at = d.pop("joined_at", UNSET)
        joined_at: datetime.datetime | Unset
        if isinstance(_joined_at, Unset):
            joined_at = UNSET
        else:
            joined_at = isoparse(_joined_at)

        member_record = cls(
            membership_id=membership_id,
            principal_id=principal_id,
            email=email,
            status=status,
            roles=roles,
            display_name=display_name,
            joined_at=joined_at,
        )

        return member_record
