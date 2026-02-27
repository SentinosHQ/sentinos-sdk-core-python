from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="SCIMTokenRecord")


@_attrs_define
class SCIMTokenRecord:
    """
    Attributes:
        token_id (UUID):
        org_id (UUID):
        service_account_principal_id (UUID):
        status (str):
        created_at (datetime.datetime):
        revoked_at (datetime.datetime | Unset):
        token_preview (str | Unset):
    """

    token_id: UUID
    org_id: UUID
    service_account_principal_id: UUID
    status: str
    created_at: datetime.datetime
    revoked_at: datetime.datetime | Unset = UNSET
    token_preview: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        token_id = str(self.token_id)

        org_id = str(self.org_id)

        service_account_principal_id = str(self.service_account_principal_id)

        status = self.status

        created_at = self.created_at.isoformat()

        revoked_at: str | Unset = UNSET
        if not isinstance(self.revoked_at, Unset):
            revoked_at = self.revoked_at.isoformat()

        token_preview = self.token_preview

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "token_id": token_id,
                "org_id": org_id,
                "service_account_principal_id": service_account_principal_id,
                "status": status,
                "created_at": created_at,
            }
        )
        if revoked_at is not UNSET:
            field_dict["revoked_at"] = revoked_at
        if token_preview is not UNSET:
            field_dict["token_preview"] = token_preview

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        token_id = UUID(d.pop("token_id"))

        org_id = UUID(d.pop("org_id"))

        service_account_principal_id = UUID(d.pop("service_account_principal_id"))

        status = d.pop("status")

        created_at = isoparse(d.pop("created_at"))

        _revoked_at = d.pop("revoked_at", UNSET)
        revoked_at: datetime.datetime | Unset
        if isinstance(_revoked_at, Unset):
            revoked_at = UNSET
        else:
            revoked_at = isoparse(_revoked_at)

        token_preview = d.pop("token_preview", UNSET)

        scim_token_record = cls(
            token_id=token_id,
            org_id=org_id,
            service_account_principal_id=service_account_principal_id,
            status=status,
            created_at=created_at,
            revoked_at=revoked_at,
            token_preview=token_preview,
        )

        return scim_token_record
