from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="WorkforceTokenExchangeRequest")


@_attrs_define
class WorkforceTokenExchangeRequest:
    """
    Attributes:
        org_id (UUID):
        idp_issuer (str):
        external_subject (str):
        email (str | Unset):
        display_name (str | Unset):
        groups (list[str] | Unset):
        audience (str | Unset):
        requested_ttl_minutes (int | Unset):
        assertion_token (str | Unset):
        token_binding_value (str | Unset):
        device_id (str | Unset):
    """

    org_id: UUID
    idp_issuer: str
    external_subject: str
    email: str | Unset = UNSET
    display_name: str | Unset = UNSET
    groups: list[str] | Unset = UNSET
    audience: str | Unset = UNSET
    requested_ttl_minutes: int | Unset = UNSET
    assertion_token: str | Unset = UNSET
    token_binding_value: str | Unset = UNSET
    device_id: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        org_id = str(self.org_id)

        idp_issuer = self.idp_issuer

        external_subject = self.external_subject

        email = self.email

        display_name = self.display_name

        groups: list[str] | Unset = UNSET
        if not isinstance(self.groups, Unset):
            groups = self.groups

        audience = self.audience

        requested_ttl_minutes = self.requested_ttl_minutes

        assertion_token = self.assertion_token

        token_binding_value = self.token_binding_value

        device_id = self.device_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "org_id": org_id,
                "idp_issuer": idp_issuer,
                "external_subject": external_subject,
            }
        )
        if email is not UNSET:
            field_dict["email"] = email
        if display_name is not UNSET:
            field_dict["display_name"] = display_name
        if groups is not UNSET:
            field_dict["groups"] = groups
        if audience is not UNSET:
            field_dict["audience"] = audience
        if requested_ttl_minutes is not UNSET:
            field_dict["requested_ttl_minutes"] = requested_ttl_minutes
        if assertion_token is not UNSET:
            field_dict["assertion_token"] = assertion_token
        if token_binding_value is not UNSET:
            field_dict["token_binding_value"] = token_binding_value
        if device_id is not UNSET:
            field_dict["device_id"] = device_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        org_id = UUID(d.pop("org_id"))

        idp_issuer = d.pop("idp_issuer")

        external_subject = d.pop("external_subject")

        email = d.pop("email", UNSET)

        display_name = d.pop("display_name", UNSET)

        groups = cast(list[str], d.pop("groups", UNSET))

        audience = d.pop("audience", UNSET)

        requested_ttl_minutes = d.pop("requested_ttl_minutes", UNSET)

        assertion_token = d.pop("assertion_token", UNSET)

        token_binding_value = d.pop("token_binding_value", UNSET)

        device_id = d.pop("device_id", UNSET)

        workforce_token_exchange_request = cls(
            org_id=org_id,
            idp_issuer=idp_issuer,
            external_subject=external_subject,
            email=email,
            display_name=display_name,
            groups=groups,
            audience=audience,
            requested_ttl_minutes=requested_ttl_minutes,
            assertion_token=assertion_token,
            token_binding_value=token_binding_value,
            device_id=device_id,
        )

        return workforce_token_exchange_request
