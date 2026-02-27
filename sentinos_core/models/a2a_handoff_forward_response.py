from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="A2AHandoffForwardResponse")


@_attrs_define
class A2AHandoffForwardResponse:
    """
    Attributes:
        handoff_id (str):
        forwarded (bool):
        decision (str):
        reason (str | Unset):
    """

    handoff_id: str
    forwarded: bool
    decision: str
    reason: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        handoff_id = self.handoff_id

        forwarded = self.forwarded

        decision = self.decision

        reason = self.reason

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "handoff_id": handoff_id,
                "forwarded": forwarded,
                "decision": decision,
            }
        )
        if reason is not UNSET:
            field_dict["reason"] = reason

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        handoff_id = d.pop("handoff_id")

        forwarded = d.pop("forwarded")

        decision = d.pop("decision")

        reason = d.pop("reason", UNSET)

        a2a_handoff_forward_response = cls(
            handoff_id=handoff_id,
            forwarded=forwarded,
            decision=decision,
            reason=reason,
        )

        return a2a_handoff_forward_response
