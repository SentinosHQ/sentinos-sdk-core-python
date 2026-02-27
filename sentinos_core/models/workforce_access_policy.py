from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..models.workforce_access_policy_token_binding_mode import WorkforceAccessPolicyTokenBindingMode
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.workforce_access_policy_required_endpoint_signals_json import (
        WorkforceAccessPolicyRequiredEndpointSignalsJson,
    )
    from ..models.workforce_access_policy_required_group_rules_json_type_0 import (
        WorkforceAccessPolicyRequiredGroupRulesJsonType0,
    )


T = TypeVar("T", bound="WorkforceAccessPolicy")


@_attrs_define
class WorkforceAccessPolicy:
    """
    Attributes:
        org_id (UUID):
        policy_name (str):
        enabled (bool):
        allowed_idps (list[str]):
        allowed_email_domains (list[str]):
        session_ttl_minutes (int):
        max_session_ttl_minutes (int):
        token_binding_mode (WorkforceAccessPolicyTokenBindingMode):
        updated_at (datetime.datetime):
        required_group_rules_json (list[str] | Unset | WorkforceAccessPolicyRequiredGroupRulesJsonType0):
        required_endpoint_signals_json (WorkforceAccessPolicyRequiredEndpointSignalsJson | Unset):
        default_role_id (UUID | Unset):
    """

    org_id: UUID
    policy_name: str
    enabled: bool
    allowed_idps: list[str]
    allowed_email_domains: list[str]
    session_ttl_minutes: int
    max_session_ttl_minutes: int
    token_binding_mode: WorkforceAccessPolicyTokenBindingMode
    updated_at: datetime.datetime
    required_group_rules_json: list[str] | Unset | WorkforceAccessPolicyRequiredGroupRulesJsonType0 = UNSET
    required_endpoint_signals_json: WorkforceAccessPolicyRequiredEndpointSignalsJson | Unset = UNSET
    default_role_id: UUID | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.workforce_access_policy_required_group_rules_json_type_0 import (
            WorkforceAccessPolicyRequiredGroupRulesJsonType0,
        )

        org_id = str(self.org_id)

        policy_name = self.policy_name

        enabled = self.enabled

        allowed_idps = self.allowed_idps

        allowed_email_domains = self.allowed_email_domains

        session_ttl_minutes = self.session_ttl_minutes

        max_session_ttl_minutes = self.max_session_ttl_minutes

        token_binding_mode = self.token_binding_mode.value

        updated_at = self.updated_at.isoformat()

        required_group_rules_json: dict[str, Any] | list[str] | Unset
        if isinstance(self.required_group_rules_json, Unset):
            required_group_rules_json = UNSET
        elif isinstance(self.required_group_rules_json, WorkforceAccessPolicyRequiredGroupRulesJsonType0):
            required_group_rules_json = self.required_group_rules_json.to_dict()
        else:
            required_group_rules_json = self.required_group_rules_json

        required_endpoint_signals_json: dict[str, Any] | Unset = UNSET
        if not isinstance(self.required_endpoint_signals_json, Unset):
            required_endpoint_signals_json = self.required_endpoint_signals_json.to_dict()

        default_role_id: str | Unset = UNSET
        if not isinstance(self.default_role_id, Unset):
            default_role_id = str(self.default_role_id)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "org_id": org_id,
                "policy_name": policy_name,
                "enabled": enabled,
                "allowed_idps": allowed_idps,
                "allowed_email_domains": allowed_email_domains,
                "session_ttl_minutes": session_ttl_minutes,
                "max_session_ttl_minutes": max_session_ttl_minutes,
                "token_binding_mode": token_binding_mode,
                "updated_at": updated_at,
            }
        )
        if required_group_rules_json is not UNSET:
            field_dict["required_group_rules_json"] = required_group_rules_json
        if required_endpoint_signals_json is not UNSET:
            field_dict["required_endpoint_signals_json"] = required_endpoint_signals_json
        if default_role_id is not UNSET:
            field_dict["default_role_id"] = default_role_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.workforce_access_policy_required_endpoint_signals_json import (
            WorkforceAccessPolicyRequiredEndpointSignalsJson,
        )
        from ..models.workforce_access_policy_required_group_rules_json_type_0 import (
            WorkforceAccessPolicyRequiredGroupRulesJsonType0,
        )

        d = dict(src_dict)
        org_id = UUID(d.pop("org_id"))

        policy_name = d.pop("policy_name")

        enabled = d.pop("enabled")

        allowed_idps = cast(list[str], d.pop("allowed_idps"))

        allowed_email_domains = cast(list[str], d.pop("allowed_email_domains"))

        session_ttl_minutes = d.pop("session_ttl_minutes")

        max_session_ttl_minutes = d.pop("max_session_ttl_minutes")

        token_binding_mode = WorkforceAccessPolicyTokenBindingMode(d.pop("token_binding_mode"))

        updated_at = isoparse(d.pop("updated_at"))

        def _parse_required_group_rules_json(
            data: object,
        ) -> list[str] | Unset | WorkforceAccessPolicyRequiredGroupRulesJsonType0:
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                required_group_rules_json_type_0 = WorkforceAccessPolicyRequiredGroupRulesJsonType0.from_dict(data)

                return required_group_rules_json_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, list):
                raise TypeError()
            required_group_rules_json_type_1 = cast(list[str], data)

            return required_group_rules_json_type_1

        required_group_rules_json = _parse_required_group_rules_json(d.pop("required_group_rules_json", UNSET))

        _required_endpoint_signals_json = d.pop("required_endpoint_signals_json", UNSET)
        required_endpoint_signals_json: WorkforceAccessPolicyRequiredEndpointSignalsJson | Unset
        if isinstance(_required_endpoint_signals_json, Unset):
            required_endpoint_signals_json = UNSET
        else:
            required_endpoint_signals_json = WorkforceAccessPolicyRequiredEndpointSignalsJson.from_dict(
                _required_endpoint_signals_json
            )

        _default_role_id = d.pop("default_role_id", UNSET)
        default_role_id: UUID | Unset
        if isinstance(_default_role_id, Unset):
            default_role_id = UNSET
        else:
            default_role_id = UUID(_default_role_id)

        workforce_access_policy = cls(
            org_id=org_id,
            policy_name=policy_name,
            enabled=enabled,
            allowed_idps=allowed_idps,
            allowed_email_domains=allowed_email_domains,
            session_ttl_minutes=session_ttl_minutes,
            max_session_ttl_minutes=max_session_ttl_minutes,
            token_binding_mode=token_binding_mode,
            updated_at=updated_at,
            required_group_rules_json=required_group_rules_json,
            required_endpoint_signals_json=required_endpoint_signals_json,
            default_role_id=default_role_id,
        )

        return workforce_access_policy
