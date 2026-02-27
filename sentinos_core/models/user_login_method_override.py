from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="UserLoginMethodOverride")


@_attrs_define
class UserLoginMethodOverride:
    """
    Attributes:
        org_id (UUID):
        user_id (UUID):
        updated_at (datetime.datetime):
        password_enabled (bool | None | Unset):
        google_oidc_enabled (bool | None | Unset):
        saml_enabled (bool | None | Unset):
    """

    org_id: UUID
    user_id: UUID
    updated_at: datetime.datetime
    password_enabled: bool | None | Unset = UNSET
    google_oidc_enabled: bool | None | Unset = UNSET
    saml_enabled: bool | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        org_id = str(self.org_id)

        user_id = str(self.user_id)

        updated_at = self.updated_at.isoformat()

        password_enabled: bool | None | Unset
        if isinstance(self.password_enabled, Unset):
            password_enabled = UNSET
        else:
            password_enabled = self.password_enabled

        google_oidc_enabled: bool | None | Unset
        if isinstance(self.google_oidc_enabled, Unset):
            google_oidc_enabled = UNSET
        else:
            google_oidc_enabled = self.google_oidc_enabled

        saml_enabled: bool | None | Unset
        if isinstance(self.saml_enabled, Unset):
            saml_enabled = UNSET
        else:
            saml_enabled = self.saml_enabled

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "org_id": org_id,
                "user_id": user_id,
                "updated_at": updated_at,
            }
        )
        if password_enabled is not UNSET:
            field_dict["password_enabled"] = password_enabled
        if google_oidc_enabled is not UNSET:
            field_dict["google_oidc_enabled"] = google_oidc_enabled
        if saml_enabled is not UNSET:
            field_dict["saml_enabled"] = saml_enabled

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        org_id = UUID(d.pop("org_id"))

        user_id = UUID(d.pop("user_id"))

        updated_at = isoparse(d.pop("updated_at"))

        def _parse_password_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        password_enabled = _parse_password_enabled(d.pop("password_enabled", UNSET))

        def _parse_google_oidc_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        google_oidc_enabled = _parse_google_oidc_enabled(d.pop("google_oidc_enabled", UNSET))

        def _parse_saml_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        saml_enabled = _parse_saml_enabled(d.pop("saml_enabled", UNSET))

        user_login_method_override = cls(
            org_id=org_id,
            user_id=user_id,
            updated_at=updated_at,
            password_enabled=password_enabled,
            google_oidc_enabled=google_oidc_enabled,
            saml_enabled=saml_enabled,
        )

        return user_login_method_override
