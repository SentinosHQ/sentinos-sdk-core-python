from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.scimjit_precedence import SCIMJITPrecedence
from ..types import UNSET, Unset

T = TypeVar("T", bound="OrgLoginMethodsPatchRequest")


@_attrs_define
class OrgLoginMethodsPatchRequest:
    """
    Attributes:
        password_enabled (bool | Unset):
        google_oidc_enabled (bool | Unset):
        saml_enabled (bool | Unset):
        saml_strict (bool | Unset):
        allow_user_override (bool | Unset):
        jit_provisioning_enabled (bool | Unset):
        workforce_exchange_enabled (bool | Unset):
        workforce_allowed_idps (list[str] | Unset):
        scim_jit_precedence (SCIMJITPrecedence | Unset):
    """

    password_enabled: bool | Unset = UNSET
    google_oidc_enabled: bool | Unset = UNSET
    saml_enabled: bool | Unset = UNSET
    saml_strict: bool | Unset = UNSET
    allow_user_override: bool | Unset = UNSET
    jit_provisioning_enabled: bool | Unset = UNSET
    workforce_exchange_enabled: bool | Unset = UNSET
    workforce_allowed_idps: list[str] | Unset = UNSET
    scim_jit_precedence: SCIMJITPrecedence | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        password_enabled = self.password_enabled

        google_oidc_enabled = self.google_oidc_enabled

        saml_enabled = self.saml_enabled

        saml_strict = self.saml_strict

        allow_user_override = self.allow_user_override

        jit_provisioning_enabled = self.jit_provisioning_enabled

        workforce_exchange_enabled = self.workforce_exchange_enabled

        workforce_allowed_idps: list[str] | Unset = UNSET
        if not isinstance(self.workforce_allowed_idps, Unset):
            workforce_allowed_idps = self.workforce_allowed_idps

        scim_jit_precedence: str | Unset = UNSET
        if not isinstance(self.scim_jit_precedence, Unset):
            scim_jit_precedence = self.scim_jit_precedence.value

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if password_enabled is not UNSET:
            field_dict["password_enabled"] = password_enabled
        if google_oidc_enabled is not UNSET:
            field_dict["google_oidc_enabled"] = google_oidc_enabled
        if saml_enabled is not UNSET:
            field_dict["saml_enabled"] = saml_enabled
        if saml_strict is not UNSET:
            field_dict["saml_strict"] = saml_strict
        if allow_user_override is not UNSET:
            field_dict["allow_user_override"] = allow_user_override
        if jit_provisioning_enabled is not UNSET:
            field_dict["jit_provisioning_enabled"] = jit_provisioning_enabled
        if workforce_exchange_enabled is not UNSET:
            field_dict["workforce_exchange_enabled"] = workforce_exchange_enabled
        if workforce_allowed_idps is not UNSET:
            field_dict["workforce_allowed_idps"] = workforce_allowed_idps
        if scim_jit_precedence is not UNSET:
            field_dict["scim_jit_precedence"] = scim_jit_precedence

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        password_enabled = d.pop("password_enabled", UNSET)

        google_oidc_enabled = d.pop("google_oidc_enabled", UNSET)

        saml_enabled = d.pop("saml_enabled", UNSET)

        saml_strict = d.pop("saml_strict", UNSET)

        allow_user_override = d.pop("allow_user_override", UNSET)

        jit_provisioning_enabled = d.pop("jit_provisioning_enabled", UNSET)

        workforce_exchange_enabled = d.pop("workforce_exchange_enabled", UNSET)

        workforce_allowed_idps = cast(list[str], d.pop("workforce_allowed_idps", UNSET))

        _scim_jit_precedence = d.pop("scim_jit_precedence", UNSET)
        scim_jit_precedence: SCIMJITPrecedence | Unset
        if isinstance(_scim_jit_precedence, Unset):
            scim_jit_precedence = UNSET
        else:
            scim_jit_precedence = SCIMJITPrecedence(_scim_jit_precedence)

        org_login_methods_patch_request = cls(
            password_enabled=password_enabled,
            google_oidc_enabled=google_oidc_enabled,
            saml_enabled=saml_enabled,
            saml_strict=saml_strict,
            allow_user_override=allow_user_override,
            jit_provisioning_enabled=jit_provisioning_enabled,
            workforce_exchange_enabled=workforce_exchange_enabled,
            workforce_allowed_idps=workforce_allowed_idps,
            scim_jit_precedence=scim_jit_precedence,
        )

        return org_login_methods_patch_request
