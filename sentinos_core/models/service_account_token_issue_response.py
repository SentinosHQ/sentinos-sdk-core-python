from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="ServiceAccountTokenIssueResponse")


@_attrs_define
class ServiceAccountTokenIssueResponse:
    """
    Attributes:
        token_id (UUID):
        token (str):
        token_preview (str):
        service_account_id (UUID):
        created_at (datetime.datetime):
        expires_at (datetime.datetime | Unset):
    """

    token_id: UUID
    token: str
    token_preview: str
    service_account_id: UUID
    created_at: datetime.datetime
    expires_at: datetime.datetime | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        token_id = str(self.token_id)

        token = self.token

        token_preview = self.token_preview

        service_account_id = str(self.service_account_id)

        created_at = self.created_at.isoformat()

        expires_at: str | Unset = UNSET
        if not isinstance(self.expires_at, Unset):
            expires_at = self.expires_at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "token_id": token_id,
                "token": token,
                "token_preview": token_preview,
                "service_account_id": service_account_id,
                "created_at": created_at,
            }
        )
        if expires_at is not UNSET:
            field_dict["expires_at"] = expires_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        token_id = UUID(d.pop("token_id"))

        token = d.pop("token")

        token_preview = d.pop("token_preview")

        service_account_id = UUID(d.pop("service_account_id"))

        created_at = isoparse(d.pop("created_at"))

        _expires_at = d.pop("expires_at", UNSET)
        expires_at: datetime.datetime | Unset
        if isinstance(_expires_at, Unset):
            expires_at = UNSET
        else:
            expires_at = isoparse(_expires_at)

        service_account_token_issue_response = cls(
            token_id=token_id,
            token=token,
            token_preview=token_preview,
            service_account_id=service_account_id,
            created_at=created_at,
            expires_at=expires_at,
        )

        return service_account_token_issue_response
