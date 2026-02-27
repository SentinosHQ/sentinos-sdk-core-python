from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..models.workforce_subject_status import WorkforceSubjectStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="WorkforceSubject")


@_attrs_define
class WorkforceSubject:
    """
    Attributes:
        principal_id (UUID):
        org_id (UUID):
        external_subject (str):
        external_idp (str):
        status (WorkforceSubjectStatus):
        created_at (datetime.datetime):
        updated_at (datetime.datetime):
        email (str | Unset):
        display_name (str | Unset):
        last_seen_at (datetime.datetime | Unset):
        group_snapshot_json (list[str] | Unset):
    """

    principal_id: UUID
    org_id: UUID
    external_subject: str
    external_idp: str
    status: WorkforceSubjectStatus
    created_at: datetime.datetime
    updated_at: datetime.datetime
    email: str | Unset = UNSET
    display_name: str | Unset = UNSET
    last_seen_at: datetime.datetime | Unset = UNSET
    group_snapshot_json: list[str] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        principal_id = str(self.principal_id)

        org_id = str(self.org_id)

        external_subject = self.external_subject

        external_idp = self.external_idp

        status = self.status.value

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        email = self.email

        display_name = self.display_name

        last_seen_at: str | Unset = UNSET
        if not isinstance(self.last_seen_at, Unset):
            last_seen_at = self.last_seen_at.isoformat()

        group_snapshot_json: list[str] | Unset = UNSET
        if not isinstance(self.group_snapshot_json, Unset):
            group_snapshot_json = self.group_snapshot_json

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "principal_id": principal_id,
                "org_id": org_id,
                "external_subject": external_subject,
                "external_idp": external_idp,
                "status": status,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )
        if email is not UNSET:
            field_dict["email"] = email
        if display_name is not UNSET:
            field_dict["display_name"] = display_name
        if last_seen_at is not UNSET:
            field_dict["last_seen_at"] = last_seen_at
        if group_snapshot_json is not UNSET:
            field_dict["group_snapshot_json"] = group_snapshot_json

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        principal_id = UUID(d.pop("principal_id"))

        org_id = UUID(d.pop("org_id"))

        external_subject = d.pop("external_subject")

        external_idp = d.pop("external_idp")

        status = WorkforceSubjectStatus(d.pop("status"))

        created_at = isoparse(d.pop("created_at"))

        updated_at = isoparse(d.pop("updated_at"))

        email = d.pop("email", UNSET)

        display_name = d.pop("display_name", UNSET)

        _last_seen_at = d.pop("last_seen_at", UNSET)
        last_seen_at: datetime.datetime | Unset
        if isinstance(_last_seen_at, Unset):
            last_seen_at = UNSET
        else:
            last_seen_at = isoparse(_last_seen_at)

        group_snapshot_json = cast(list[str], d.pop("group_snapshot_json", UNSET))

        workforce_subject = cls(
            principal_id=principal_id,
            org_id=org_id,
            external_subject=external_subject,
            external_idp=external_idp,
            status=status,
            created_at=created_at,
            updated_at=updated_at,
            email=email,
            display_name=display_name,
            last_seen_at=last_seen_at,
            group_snapshot_json=group_snapshot_json,
        )

        return workforce_subject
