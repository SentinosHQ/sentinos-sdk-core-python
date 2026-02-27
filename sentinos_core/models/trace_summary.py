from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..models.decision import Decision
from ..models.trace_data_class import TraceDataClass
from ..types import UNSET, Unset

T = TypeVar("T", bound="TraceSummary")


@_attrs_define
class TraceSummary:
    """
    Attributes:
        trace_id (UUID):
        tenant_id (str):
        created_at (datetime.datetime):
        data_class (TraceDataClass | Unset):
        agent_id (str | Unset):
        session_id (str | Unset):
        policy_id (str | Unset):
        decision (Decision | Unset):
        reason (str | Unset):
    """

    trace_id: UUID
    tenant_id: str
    created_at: datetime.datetime
    data_class: TraceDataClass | Unset = UNSET
    agent_id: str | Unset = UNSET
    session_id: str | Unset = UNSET
    policy_id: str | Unset = UNSET
    decision: Decision | Unset = UNSET
    reason: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        trace_id = str(self.trace_id)

        tenant_id = self.tenant_id

        created_at = self.created_at.isoformat()

        data_class: str | Unset = UNSET
        if not isinstance(self.data_class, Unset):
            data_class = self.data_class.value

        agent_id = self.agent_id

        session_id = self.session_id

        policy_id = self.policy_id

        decision: str | Unset = UNSET
        if not isinstance(self.decision, Unset):
            decision = self.decision.value

        reason = self.reason

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "trace_id": trace_id,
                "tenant_id": tenant_id,
                "created_at": created_at,
            }
        )
        if data_class is not UNSET:
            field_dict["data_class"] = data_class
        if agent_id is not UNSET:
            field_dict["agent_id"] = agent_id
        if session_id is not UNSET:
            field_dict["session_id"] = session_id
        if policy_id is not UNSET:
            field_dict["policy_id"] = policy_id
        if decision is not UNSET:
            field_dict["decision"] = decision
        if reason is not UNSET:
            field_dict["reason"] = reason

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        trace_id = UUID(d.pop("trace_id"))

        tenant_id = d.pop("tenant_id")

        created_at = isoparse(d.pop("created_at"))

        _data_class = d.pop("data_class", UNSET)
        data_class: TraceDataClass | Unset
        if isinstance(_data_class, Unset):
            data_class = UNSET
        else:
            data_class = TraceDataClass(_data_class)

        agent_id = d.pop("agent_id", UNSET)

        session_id = d.pop("session_id", UNSET)

        policy_id = d.pop("policy_id", UNSET)

        _decision = d.pop("decision", UNSET)
        decision: Decision | Unset
        if isinstance(_decision, Unset):
            decision = UNSET
        else:
            decision = Decision(_decision)

        reason = d.pop("reason", UNSET)

        trace_summary = cls(
            trace_id=trace_id,
            tenant_id=tenant_id,
            created_at=created_at,
            data_class=data_class,
            agent_id=agent_id,
            session_id=session_id,
            policy_id=policy_id,
            decision=decision,
            reason=reason,
        )

        return trace_summary
