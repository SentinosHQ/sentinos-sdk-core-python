from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from dateutil.parser import isoparse

T = TypeVar("T", bound="SCIMTokenIssueResponse")


@_attrs_define
class SCIMTokenIssueResponse:
    """
    Attributes:
        token_id (UUID):
        service_account_id (UUID):
        token (str):
        token_preview (str):
        created_at (datetime.datetime):
    """

    token_id: UUID
    service_account_id: UUID
    token: str
    token_preview: str
    created_at: datetime.datetime

    def to_dict(self) -> dict[str, Any]:
        token_id = str(self.token_id)

        service_account_id = str(self.service_account_id)

        token = self.token

        token_preview = self.token_preview

        created_at = self.created_at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "token_id": token_id,
                "service_account_id": service_account_id,
                "token": token,
                "token_preview": token_preview,
                "created_at": created_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        token_id = UUID(d.pop("token_id"))

        service_account_id = UUID(d.pop("service_account_id"))

        token = d.pop("token")

        token_preview = d.pop("token_preview")

        created_at = isoparse(d.pop("created_at"))

        scim_token_issue_response = cls(
            token_id=token_id,
            service_account_id=service_account_id,
            token=token,
            token_preview=token_preview,
            created_at=created_at,
        )

        return scim_token_issue_response
