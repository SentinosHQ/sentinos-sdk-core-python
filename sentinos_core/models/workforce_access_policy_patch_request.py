from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

from ..models.workforce_access_policy_patch_request_token_binding_mode import (
    WorkforceAccessPolicyPatchRequestTokenBindingMode,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.workforce_access_policy_patch_request_required_endpoint_signals_json import (
        WorkforceAccessPolicyPatchRequestRequiredEndpointSignalsJson,
    )
    from ..models.workforce_access_policy_patch_request_required_group_rules_json_type_0 import (
        WorkforceAccessPolicyPatchRequestRequiredGroupRulesJsonType0,
    )


T = TypeVar("T", bound="WorkforceAccessPolicyPatchRequest")


@_attrs_define
class WorkforceAccessPolicyPatchRequest:
    """
    Attributes:
        policy_name (str | Unset):
        enabled (bool | Unset):
        allowed_idps (list[str] | Unset):
        allowed_email_domains (list[str] | Unset):
        required_group_rules_json (list[str] | Unset | WorkforceAccessPolicyPatchRequestRequiredGroupRulesJsonType0):
        required_endpoint_signals_json (WorkforceAccessPolicyPatchRequestRequiredEndpointSignalsJson | Unset):
        default_role_id (UUID | Unset):
        session_ttl_minutes (int | Unset):
        max_session_ttl_minutes (int | Unset):
        token_binding_mode (WorkforceAccessPolicyPatchRequestTokenBindingMode | Unset):
    """

    policy_name: str | Unset = UNSET
    enabled: bool | Unset = UNSET
    allowed_idps: list[str] | Unset = UNSET
    allowed_email_domains: list[str] | Unset = UNSET
    required_group_rules_json: list[str] | Unset | WorkforceAccessPolicyPatchRequestRequiredGroupRulesJsonType0 = UNSET
    required_endpoint_signals_json: WorkforceAccessPolicyPatchRequestRequiredEndpointSignalsJson | Unset = UNSET
    default_role_id: UUID | Unset = UNSET
    session_ttl_minutes: int | Unset = UNSET
    max_session_ttl_minutes: int | Unset = UNSET
    token_binding_mode: WorkforceAccessPolicyPatchRequestTokenBindingMode | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.workforce_access_policy_patch_request_required_group_rules_json_type_0 import (
            WorkforceAccessPolicyPatchRequestRequiredGroupRulesJsonType0,
        )

        policy_name = self.policy_name

        enabled = self.enabled

        allowed_idps: list[str] | Unset = UNSET
        if not isinstance(self.allowed_idps, Unset):
            allowed_idps = self.allowed_idps

        allowed_email_domains: list[str] | Unset = UNSET
        if not isinstance(self.allowed_email_domains, Unset):
            allowed_email_domains = self.allowed_email_domains

        required_group_rules_json: dict[str, Any] | list[str] | Unset
        if isinstance(self.required_group_rules_json, Unset):
            required_group_rules_json = UNSET
        elif isinstance(self.required_group_rules_json, WorkforceAccessPolicyPatchRequestRequiredGroupRulesJsonType0):
            required_group_rules_json = self.required_group_rules_json.to_dict()
        else:
            required_group_rules_json = self.required_group_rules_json

        required_endpoint_signals_json: dict[str, Any] | Unset = UNSET
        if not isinstance(self.required_endpoint_signals_json, Unset):
            required_endpoint_signals_json = self.required_endpoint_signals_json.to_dict()

        default_role_id: str | Unset = UNSET
        if not isinstance(self.default_role_id, Unset):
            default_role_id = str(self.default_role_id)

        session_ttl_minutes = self.session_ttl_minutes

        max_session_ttl_minutes = self.max_session_ttl_minutes

        token_binding_mode: str | Unset = UNSET
        if not isinstance(self.token_binding_mode, Unset):
            token_binding_mode = self.token_binding_mode.value

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if policy_name is not UNSET:
            field_dict["policy_name"] = policy_name
        if enabled is not UNSET:
            field_dict["enabled"] = enabled
        if allowed_idps is not UNSET:
            field_dict["allowed_idps"] = allowed_idps
        if allowed_email_domains is not UNSET:
            field_dict["allowed_email_domains"] = allowed_email_domains
        if required_group_rules_json is not UNSET:
            field_dict["required_group_rules_json"] = required_group_rules_json
        if required_endpoint_signals_json is not UNSET:
            field_dict["required_endpoint_signals_json"] = required_endpoint_signals_json
        if default_role_id is not UNSET:
            field_dict["default_role_id"] = default_role_id
        if session_ttl_minutes is not UNSET:
            field_dict["session_ttl_minutes"] = session_ttl_minutes
        if max_session_ttl_minutes is not UNSET:
            field_dict["max_session_ttl_minutes"] = max_session_ttl_minutes
        if token_binding_mode is not UNSET:
            field_dict["token_binding_mode"] = token_binding_mode

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.workforce_access_policy_patch_request_required_endpoint_signals_json import (
            WorkforceAccessPolicyPatchRequestRequiredEndpointSignalsJson,
        )
        from ..models.workforce_access_policy_patch_request_required_group_rules_json_type_0 import (
            WorkforceAccessPolicyPatchRequestRequiredGroupRulesJsonType0,
        )

        d = dict(src_dict)
        policy_name = d.pop("policy_name", UNSET)

        enabled = d.pop("enabled", UNSET)

        allowed_idps = cast(list[str], d.pop("allowed_idps", UNSET))

        allowed_email_domains = cast(list[str], d.pop("allowed_email_domains", UNSET))

        def _parse_required_group_rules_json(
            data: object,
        ) -> list[str] | Unset | WorkforceAccessPolicyPatchRequestRequiredGroupRulesJsonType0:
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                required_group_rules_json_type_0 = (
                    WorkforceAccessPolicyPatchRequestRequiredGroupRulesJsonType0.from_dict(data)
                )

                return required_group_rules_json_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, list):
                raise TypeError()
            required_group_rules_json_type_1 = cast(list[str], data)

            return required_group_rules_json_type_1

        required_group_rules_json = _parse_required_group_rules_json(d.pop("required_group_rules_json", UNSET))

        _required_endpoint_signals_json = d.pop("required_endpoint_signals_json", UNSET)
        required_endpoint_signals_json: WorkforceAccessPolicyPatchRequestRequiredEndpointSignalsJson | Unset
        if isinstance(_required_endpoint_signals_json, Unset):
            required_endpoint_signals_json = UNSET
        else:
            required_endpoint_signals_json = WorkforceAccessPolicyPatchRequestRequiredEndpointSignalsJson.from_dict(
                _required_endpoint_signals_json
            )

        _default_role_id = d.pop("default_role_id", UNSET)
        default_role_id: UUID | Unset
        if isinstance(_default_role_id, Unset):
            default_role_id = UNSET
        else:
            default_role_id = UUID(_default_role_id)

        session_ttl_minutes = d.pop("session_ttl_minutes", UNSET)

        max_session_ttl_minutes = d.pop("max_session_ttl_minutes", UNSET)

        _token_binding_mode = d.pop("token_binding_mode", UNSET)
        token_binding_mode: WorkforceAccessPolicyPatchRequestTokenBindingMode | Unset
        if isinstance(_token_binding_mode, Unset):
            token_binding_mode = UNSET
        else:
            token_binding_mode = WorkforceAccessPolicyPatchRequestTokenBindingMode(_token_binding_mode)

        workforce_access_policy_patch_request = cls(
            policy_name=policy_name,
            enabled=enabled,
            allowed_idps=allowed_idps,
            allowed_email_domains=allowed_email_domains,
            required_group_rules_json=required_group_rules_json,
            required_endpoint_signals_json=required_endpoint_signals_json,
            default_role_id=default_role_id,
            session_ttl_minutes=session_ttl_minutes,
            max_session_ttl_minutes=max_session_ttl_minutes,
            token_binding_mode=token_binding_mode,
        )

        return workforce_access_policy_patch_request
