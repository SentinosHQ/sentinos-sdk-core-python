from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..models.scimjit_precedence import SCIMJITPrecedence

T = TypeVar("T", bound="OrgLoginMethods")


@_attrs_define
class OrgLoginMethods:
    """
    Attributes:
        org_id (UUID):
        password_enabled (bool):
        google_oidc_enabled (bool):
        saml_enabled (bool):
        saml_strict (bool):
        allow_user_override (bool):
        jit_provisioning_enabled (bool):
        workforce_exchange_enabled (bool):
        workforce_allowed_idps (list[str]):
        scim_jit_precedence (SCIMJITPrecedence):
        updated_at (datetime.datetime):
    """

    org_id: UUID
    password_enabled: bool
    google_oidc_enabled: bool
    saml_enabled: bool
    saml_strict: bool
    allow_user_override: bool
    jit_provisioning_enabled: bool
    workforce_exchange_enabled: bool
    workforce_allowed_idps: list[str]
    scim_jit_precedence: SCIMJITPrecedence
    updated_at: datetime.datetime

    def to_dict(self) -> dict[str, Any]:
        org_id = str(self.org_id)

        password_enabled = self.password_enabled

        google_oidc_enabled = self.google_oidc_enabled

        saml_enabled = self.saml_enabled

        saml_strict = self.saml_strict

        allow_user_override = self.allow_user_override

        jit_provisioning_enabled = self.jit_provisioning_enabled

        workforce_exchange_enabled = self.workforce_exchange_enabled

        workforce_allowed_idps = self.workforce_allowed_idps

        scim_jit_precedence = self.scim_jit_precedence.value

        updated_at = self.updated_at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "org_id": org_id,
                "password_enabled": password_enabled,
                "google_oidc_enabled": google_oidc_enabled,
                "saml_enabled": saml_enabled,
                "saml_strict": saml_strict,
                "allow_user_override": allow_user_override,
                "jit_provisioning_enabled": jit_provisioning_enabled,
                "workforce_exchange_enabled": workforce_exchange_enabled,
                "workforce_allowed_idps": workforce_allowed_idps,
                "scim_jit_precedence": scim_jit_precedence,
                "updated_at": updated_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        org_id = UUID(d.pop("org_id"))

        password_enabled = d.pop("password_enabled")

        google_oidc_enabled = d.pop("google_oidc_enabled")

        saml_enabled = d.pop("saml_enabled")

        saml_strict = d.pop("saml_strict")

        allow_user_override = d.pop("allow_user_override")

        jit_provisioning_enabled = d.pop("jit_provisioning_enabled")

        workforce_exchange_enabled = d.pop("workforce_exchange_enabled")

        workforce_allowed_idps = cast(list[str], d.pop("workforce_allowed_idps"))

        scim_jit_precedence = SCIMJITPrecedence(d.pop("scim_jit_precedence"))

        updated_at = isoparse(d.pop("updated_at"))

        org_login_methods = cls(
            org_id=org_id,
            password_enabled=password_enabled,
            google_oidc_enabled=google_oidc_enabled,
            saml_enabled=saml_enabled,
            saml_strict=saml_strict,
            allow_user_override=allow_user_override,
            jit_provisioning_enabled=jit_provisioning_enabled,
            workforce_exchange_enabled=workforce_exchange_enabled,
            workforce_allowed_idps=workforce_allowed_idps,
            scim_jit_precedence=scim_jit_precedence,
            updated_at=updated_at,
        )

        return org_login_methods
