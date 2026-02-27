from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.decision import Decision
from ..types import UNSET, Unset

T = TypeVar("T", bound="KernelExecuteEscalateResponse")


@_attrs_define
class KernelExecuteEscalateResponse:
    """
    Attributes:
        trace_id (UUID):
        decision (Decision):
        escalation_id (str):
        message (str | Unset):
    """

    trace_id: UUID
    decision: Decision
    escalation_id: str
    message: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        trace_id = str(self.trace_id)

        decision = self.decision.value

        escalation_id = self.escalation_id

        message = self.message

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "trace_id": trace_id,
                "decision": decision,
                "escalation_id": escalation_id,
            }
        )
        if message is not UNSET:
            field_dict["message"] = message

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        trace_id = UUID(d.pop("trace_id"))

        decision = Decision(d.pop("decision"))

        escalation_id = d.pop("escalation_id")

        message = d.pop("message", UNSET)

        kernel_execute_escalate_response = cls(
            trace_id=trace_id,
            decision=decision,
            escalation_id=escalation_id,
            message=message,
        )

        return kernel_execute_escalate_response
