from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.saml_config_patch_request_attribute_mappings_json import SAMLConfigPatchRequestAttributeMappingsJson


T = TypeVar("T", bound="SAMLConfigPatchRequest")


@_attrs_define
class SAMLConfigPatchRequest:
    """
    Attributes:
        enabled (bool):
        idp_entity_id (str | Unset):
        idp_sso_url (str | Unset):
        idp_cert_pem (str | Unset):
        sp_entity_id (str | Unset):
        attribute_mappings_json (SAMLConfigPatchRequestAttributeMappingsJson | Unset):
        default_role_id (UUID | Unset):
    """

    enabled: bool
    idp_entity_id: str | Unset = UNSET
    idp_sso_url: str | Unset = UNSET
    idp_cert_pem: str | Unset = UNSET
    sp_entity_id: str | Unset = UNSET
    attribute_mappings_json: SAMLConfigPatchRequestAttributeMappingsJson | Unset = UNSET
    default_role_id: UUID | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        enabled = self.enabled

        idp_entity_id = self.idp_entity_id

        idp_sso_url = self.idp_sso_url

        idp_cert_pem = self.idp_cert_pem

        sp_entity_id = self.sp_entity_id

        attribute_mappings_json: dict[str, Any] | Unset = UNSET
        if not isinstance(self.attribute_mappings_json, Unset):
            attribute_mappings_json = self.attribute_mappings_json.to_dict()

        default_role_id: str | Unset = UNSET
        if not isinstance(self.default_role_id, Unset):
            default_role_id = str(self.default_role_id)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "enabled": enabled,
            }
        )
        if idp_entity_id is not UNSET:
            field_dict["idp_entity_id"] = idp_entity_id
        if idp_sso_url is not UNSET:
            field_dict["idp_sso_url"] = idp_sso_url
        if idp_cert_pem is not UNSET:
            field_dict["idp_cert_pem"] = idp_cert_pem
        if sp_entity_id is not UNSET:
            field_dict["sp_entity_id"] = sp_entity_id
        if attribute_mappings_json is not UNSET:
            field_dict["attribute_mappings_json"] = attribute_mappings_json
        if default_role_id is not UNSET:
            field_dict["default_role_id"] = default_role_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.saml_config_patch_request_attribute_mappings_json import (
            SAMLConfigPatchRequestAttributeMappingsJson,
        )

        d = dict(src_dict)
        enabled = d.pop("enabled")

        idp_entity_id = d.pop("idp_entity_id", UNSET)

        idp_sso_url = d.pop("idp_sso_url", UNSET)

        idp_cert_pem = d.pop("idp_cert_pem", UNSET)

        sp_entity_id = d.pop("sp_entity_id", UNSET)

        _attribute_mappings_json = d.pop("attribute_mappings_json", UNSET)
        attribute_mappings_json: SAMLConfigPatchRequestAttributeMappingsJson | Unset
        if isinstance(_attribute_mappings_json, Unset):
            attribute_mappings_json = UNSET
        else:
            attribute_mappings_json = SAMLConfigPatchRequestAttributeMappingsJson.from_dict(_attribute_mappings_json)

        _default_role_id = d.pop("default_role_id", UNSET)
        default_role_id: UUID | Unset
        if isinstance(_default_role_id, Unset):
            default_role_id = UNSET
        else:
            default_role_id = UUID(_default_role_id)

        saml_config_patch_request = cls(
            enabled=enabled,
            idp_entity_id=idp_entity_id,
            idp_sso_url=idp_sso_url,
            idp_cert_pem=idp_cert_pem,
            sp_entity_id=sp_entity_id,
            attribute_mappings_json=attribute_mappings_json,
            default_role_id=default_role_id,
        )

        return saml_config_patch_request
