from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="TraceReplayComparison")


@_attrs_define
class TraceReplayComparison:
    """
    Attributes:
        decision_changed (bool):
        policy_changed (bool):
        reason_changed (bool):
        checks_added (int):
        checks_removed (int):
        checks_changed (int):
        cost_changed (bool):
        total_cost_delta_usd (float):
        avoided_cost_delta_usd (float):
    """

    decision_changed: bool
    policy_changed: bool
    reason_changed: bool
    checks_added: int
    checks_removed: int
    checks_changed: int
    cost_changed: bool
    total_cost_delta_usd: float
    avoided_cost_delta_usd: float

    def to_dict(self) -> dict[str, Any]:
        return {
            "decision_changed": self.decision_changed,
            "policy_changed": self.policy_changed,
            "reason_changed": self.reason_changed,
            "checks_added": self.checks_added,
            "checks_removed": self.checks_removed,
            "checks_changed": self.checks_changed,
            "cost_changed": self.cost_changed,
            "total_cost_delta_usd": self.total_cost_delta_usd,
            "avoided_cost_delta_usd": self.avoided_cost_delta_usd,
        }

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        return cls(
            decision_changed=d.pop("decision_changed"),
            policy_changed=d.pop("policy_changed"),
            reason_changed=d.pop("reason_changed"),
            checks_added=d.pop("checks_added"),
            checks_removed=d.pop("checks_removed"),
            checks_changed=d.pop("checks_changed"),
            cost_changed=d.pop("cost_changed"),
            total_cost_delta_usd=d.pop("total_cost_delta_usd"),
            avoided_cost_delta_usd=d.pop("avoided_cost_delta_usd"),
        )
