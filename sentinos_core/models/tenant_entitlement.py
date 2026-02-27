from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..models.tenant_entitlement_plan_code import TenantEntitlementPlanCode
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.tenant_entitlement_metadata import TenantEntitlementMetadata


T = TypeVar("T", bound="TenantEntitlement")


@_attrs_define
class TenantEntitlement:
    """
    Attributes:
        tenant_id (str):
        plan_code (TenantEntitlementPlanCode):
        execute_monthly_limit (int):
        trace_export_monthly_limit (int):
        trace_replay_monthly_limit (int):
        hard_enforce (bool):
        updated_at (datetime.datetime):
        metadata (TenantEntitlementMetadata | Unset):
    """

    tenant_id: str
    plan_code: TenantEntitlementPlanCode
    execute_monthly_limit: int
    trace_export_monthly_limit: int
    trace_replay_monthly_limit: int
    hard_enforce: bool
    updated_at: datetime.datetime
    metadata: TenantEntitlementMetadata | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        tenant_id = self.tenant_id

        plan_code = self.plan_code.value

        execute_monthly_limit = self.execute_monthly_limit

        trace_export_monthly_limit = self.trace_export_monthly_limit

        trace_replay_monthly_limit = self.trace_replay_monthly_limit

        hard_enforce = self.hard_enforce

        updated_at = self.updated_at.isoformat()

        metadata: dict[str, Any] | Unset = UNSET
        if not isinstance(self.metadata, Unset):
            metadata = self.metadata.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "tenant_id": tenant_id,
                "plan_code": plan_code,
                "execute_monthly_limit": execute_monthly_limit,
                "trace_export_monthly_limit": trace_export_monthly_limit,
                "trace_replay_monthly_limit": trace_replay_monthly_limit,
                "hard_enforce": hard_enforce,
                "updated_at": updated_at,
            }
        )
        if metadata is not UNSET:
            field_dict["metadata"] = metadata

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.tenant_entitlement_metadata import TenantEntitlementMetadata

        d = dict(src_dict)
        tenant_id = d.pop("tenant_id")

        plan_code = TenantEntitlementPlanCode(d.pop("plan_code"))

        execute_monthly_limit = d.pop("execute_monthly_limit")

        trace_export_monthly_limit = d.pop("trace_export_monthly_limit")

        trace_replay_monthly_limit = d.pop("trace_replay_monthly_limit")

        hard_enforce = d.pop("hard_enforce")

        updated_at = isoparse(d.pop("updated_at"))

        _metadata = d.pop("metadata", UNSET)
        metadata: TenantEntitlementMetadata | Unset
        if isinstance(_metadata, Unset):
            metadata = UNSET
        else:
            metadata = TenantEntitlementMetadata.from_dict(_metadata)

        tenant_entitlement = cls(
            tenant_id=tenant_id,
            plan_code=plan_code,
            execute_monthly_limit=execute_monthly_limit,
            trace_export_monthly_limit=trace_export_monthly_limit,
            trace_replay_monthly_limit=trace_replay_monthly_limit,
            hard_enforce=hard_enforce,
            updated_at=updated_at,
            metadata=metadata,
        )

        return tenant_entitlement
