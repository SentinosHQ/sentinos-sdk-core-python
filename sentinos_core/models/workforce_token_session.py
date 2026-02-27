from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="WorkforceTokenSession")


@_attrs_define
class WorkforceTokenSession:
    """
    Attributes:
        session_id (UUID):
        org_id (UUID):
        principal_id (UUID):
        authn_source (str):
        issued_at (datetime.datetime):
        expires_at (datetime.datetime):
        revoked_at (datetime.datetime | Unset):
        ip (str | Unset):
        user_agent (str | Unset):
        device_id (str | Unset):
    """

    session_id: UUID
    org_id: UUID
    principal_id: UUID
    authn_source: str
    issued_at: datetime.datetime
    expires_at: datetime.datetime
    revoked_at: datetime.datetime | Unset = UNSET
    ip: str | Unset = UNSET
    user_agent: str | Unset = UNSET
    device_id: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        session_id = str(self.session_id)

        org_id = str(self.org_id)

        principal_id = str(self.principal_id)

        authn_source = self.authn_source

        issued_at = self.issued_at.isoformat()

        expires_at = self.expires_at.isoformat()

        revoked_at: str | Unset = UNSET
        if not isinstance(self.revoked_at, Unset):
            revoked_at = self.revoked_at.isoformat()

        ip = self.ip

        user_agent = self.user_agent

        device_id = self.device_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "session_id": session_id,
                "org_id": org_id,
                "principal_id": principal_id,
                "authn_source": authn_source,
                "issued_at": issued_at,
                "expires_at": expires_at,
            }
        )
        if revoked_at is not UNSET:
            field_dict["revoked_at"] = revoked_at
        if ip is not UNSET:
            field_dict["ip"] = ip
        if user_agent is not UNSET:
            field_dict["user_agent"] = user_agent
        if device_id is not UNSET:
            field_dict["device_id"] = device_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        session_id = UUID(d.pop("session_id"))

        org_id = UUID(d.pop("org_id"))

        principal_id = UUID(d.pop("principal_id"))

        authn_source = d.pop("authn_source")

        issued_at = isoparse(d.pop("issued_at"))

        expires_at = isoparse(d.pop("expires_at"))

        _revoked_at = d.pop("revoked_at", UNSET)
        revoked_at: datetime.datetime | Unset
        if isinstance(_revoked_at, Unset):
            revoked_at = UNSET
        else:
            revoked_at = isoparse(_revoked_at)

        ip = d.pop("ip", UNSET)

        user_agent = d.pop("user_agent", UNSET)

        device_id = d.pop("device_id", UNSET)

        workforce_token_session = cls(
            session_id=session_id,
            org_id=org_id,
            principal_id=principal_id,
            authn_source=authn_source,
            issued_at=issued_at,
            expires_at=expires_at,
            revoked_at=revoked_at,
            ip=ip,
            user_agent=user_agent,
            device_id=device_id,
        )

        return workforce_token_session
