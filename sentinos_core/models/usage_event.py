from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..models.usage_event_result import UsageEventResult
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.usage_event_metadata import UsageEventMetadata


T = TypeVar("T", bound="UsageEvent")


@_attrs_define
class UsageEvent:
    """
    Attributes:
        event_id (UUID):
        tenant_id (str):
        period_start (datetime.datetime):
        metric_key (str):
        quantity (int):
        result (UsageEventResult):
        current_total (int):
        limit_applied (int):
        created_at (datetime.datetime):
        trace_id (UUID | Unset):
        decision (str | Unset):
        tool (str | Unset):
        actor (str | Unset):
        metadata (UsageEventMetadata | Unset):
    """

    event_id: UUID
    tenant_id: str
    period_start: datetime.datetime
    metric_key: str
    quantity: int
    result: UsageEventResult
    current_total: int
    limit_applied: int
    created_at: datetime.datetime
    trace_id: UUID | Unset = UNSET
    decision: str | Unset = UNSET
    tool: str | Unset = UNSET
    actor: str | Unset = UNSET
    metadata: UsageEventMetadata | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        event_id = str(self.event_id)

        tenant_id = self.tenant_id

        period_start = self.period_start.isoformat()

        metric_key = self.metric_key

        quantity = self.quantity

        result = self.result.value

        current_total = self.current_total

        limit_applied = self.limit_applied

        created_at = self.created_at.isoformat()

        trace_id: str | Unset = UNSET
        if not isinstance(self.trace_id, Unset):
            trace_id = str(self.trace_id)

        decision = self.decision

        tool = self.tool

        actor = self.actor

        metadata: dict[str, Any] | Unset = UNSET
        if not isinstance(self.metadata, Unset):
            metadata = self.metadata.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "event_id": event_id,
                "tenant_id": tenant_id,
                "period_start": period_start,
                "metric_key": metric_key,
                "quantity": quantity,
                "result": result,
                "current_total": current_total,
                "limit_applied": limit_applied,
                "created_at": created_at,
            }
        )
        if trace_id is not UNSET:
            field_dict["trace_id"] = trace_id
        if decision is not UNSET:
            field_dict["decision"] = decision
        if tool is not UNSET:
            field_dict["tool"] = tool
        if actor is not UNSET:
            field_dict["actor"] = actor
        if metadata is not UNSET:
            field_dict["metadata"] = metadata

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.usage_event_metadata import UsageEventMetadata

        d = dict(src_dict)
        event_id = UUID(d.pop("event_id"))

        tenant_id = d.pop("tenant_id")

        period_start = isoparse(d.pop("period_start"))

        metric_key = d.pop("metric_key")

        quantity = d.pop("quantity")

        result = UsageEventResult(d.pop("result"))

        current_total = d.pop("current_total")

        limit_applied = d.pop("limit_applied")

        created_at = isoparse(d.pop("created_at"))

        _trace_id = d.pop("trace_id", UNSET)
        trace_id: UUID | Unset
        if isinstance(_trace_id, Unset):
            trace_id = UNSET
        else:
            trace_id = UUID(_trace_id)

        decision = d.pop("decision", UNSET)

        tool = d.pop("tool", UNSET)

        actor = d.pop("actor", UNSET)

        _metadata = d.pop("metadata", UNSET)
        metadata: UsageEventMetadata | Unset
        if isinstance(_metadata, Unset):
            metadata = UNSET
        else:
            metadata = UsageEventMetadata.from_dict(_metadata)

        usage_event = cls(
            event_id=event_id,
            tenant_id=tenant_id,
            period_start=period_start,
            metric_key=metric_key,
            quantity=quantity,
            result=result,
            current_total=current_total,
            limit_applied=limit_applied,
            created_at=created_at,
            trace_id=trace_id,
            decision=decision,
            tool=tool,
            actor=actor,
            metadata=metadata,
        )

        return usage_event
