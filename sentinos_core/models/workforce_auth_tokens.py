from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..models.workforce_auth_tokens_principal_type import WorkforceAuthTokensPrincipalType
from ..types import UNSET, Unset

T = TypeVar("T", bound="WorkforceAuthTokens")


@_attrs_define
class WorkforceAuthTokens:
    """
    Attributes:
        access_token (str):
        refresh_token (str):
        expires_at (datetime.datetime):
        refresh_expires_at (datetime.datetime):
        session_id (UUID):
        org_id (UUID):
        tenant_id (UUID):
        membership_id (UUID):
        permissions (list[str]):
        roles (list[str]):
        principal_type (WorkforceAuthTokensPrincipalType):
        workforce_subject (str | Unset):
        workforce_session_id (UUID | Unset):
        authn_source (str | Unset):
    """

    access_token: str
    refresh_token: str
    expires_at: datetime.datetime
    refresh_expires_at: datetime.datetime
    session_id: UUID
    org_id: UUID
    tenant_id: UUID
    membership_id: UUID
    permissions: list[str]
    roles: list[str]
    principal_type: WorkforceAuthTokensPrincipalType
    workforce_subject: str | Unset = UNSET
    workforce_session_id: UUID | Unset = UNSET
    authn_source: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        access_token = self.access_token

        refresh_token = self.refresh_token

        expires_at = self.expires_at.isoformat()

        refresh_expires_at = self.refresh_expires_at.isoformat()

        session_id = str(self.session_id)

        org_id = str(self.org_id)

        tenant_id = str(self.tenant_id)

        membership_id = str(self.membership_id)

        permissions = self.permissions

        roles = self.roles

        principal_type = self.principal_type.value

        workforce_subject = self.workforce_subject

        workforce_session_id: str | Unset = UNSET
        if not isinstance(self.workforce_session_id, Unset):
            workforce_session_id = str(self.workforce_session_id)

        authn_source = self.authn_source

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "access_token": access_token,
                "refresh_token": refresh_token,
                "expires_at": expires_at,
                "refresh_expires_at": refresh_expires_at,
                "session_id": session_id,
                "org_id": org_id,
                "tenant_id": tenant_id,
                "membership_id": membership_id,
                "permissions": permissions,
                "roles": roles,
                "principal_type": principal_type,
            }
        )
        if workforce_subject is not UNSET:
            field_dict["workforce_subject"] = workforce_subject
        if workforce_session_id is not UNSET:
            field_dict["workforce_session_id"] = workforce_session_id
        if authn_source is not UNSET:
            field_dict["authn_source"] = authn_source

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        access_token = d.pop("access_token")

        refresh_token = d.pop("refresh_token")

        expires_at = isoparse(d.pop("expires_at"))

        refresh_expires_at = isoparse(d.pop("refresh_expires_at"))

        session_id = UUID(d.pop("session_id"))

        org_id = UUID(d.pop("org_id"))

        tenant_id = UUID(d.pop("tenant_id"))

        membership_id = UUID(d.pop("membership_id"))

        permissions = cast(list[str], d.pop("permissions"))

        roles = cast(list[str], d.pop("roles"))

        principal_type = WorkforceAuthTokensPrincipalType(d.pop("principal_type"))

        workforce_subject = d.pop("workforce_subject", UNSET)

        _workforce_session_id = d.pop("workforce_session_id", UNSET)
        workforce_session_id: UUID | Unset
        if isinstance(_workforce_session_id, Unset):
            workforce_session_id = UNSET
        else:
            workforce_session_id = UUID(_workforce_session_id)

        authn_source = d.pop("authn_source", UNSET)

        workforce_auth_tokens = cls(
            access_token=access_token,
            refresh_token=refresh_token,
            expires_at=expires_at,
            refresh_expires_at=refresh_expires_at,
            session_id=session_id,
            org_id=org_id,
            tenant_id=tenant_id,
            membership_id=membership_id,
            permissions=permissions,
            roles=roles,
            principal_type=principal_type,
            workforce_subject=workforce_subject,
            workforce_session_id=workforce_session_id,
            authn_source=authn_source,
        )

        return workforce_auth_tokens
