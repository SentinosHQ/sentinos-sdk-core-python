from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.trace_replay_decision_explain_plan import TraceReplayDecisionExplainPlan


T = TypeVar("T", bound="TraceReplayDecision")


@_attrs_define
class TraceReplayDecision:
    """
    Attributes:
        decision (str | Unset):
        policy_key (str | Unset):
        policy_id (str | Unset):
        policy_version (str | Unset):
        reason (str | Unset):
        evidence (list[Any] | Unset):
        explain_plan (TraceReplayDecisionExplainPlan | Unset):
    """

    decision: str | Unset = UNSET
    policy_key: str | Unset = UNSET
    policy_id: str | Unset = UNSET
    policy_version: str | Unset = UNSET
    reason: str | Unset = UNSET
    evidence: list[Any] | Unset = UNSET
    explain_plan: TraceReplayDecisionExplainPlan | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        decision = self.decision

        policy_key = self.policy_key

        policy_id = self.policy_id

        policy_version = self.policy_version

        reason = self.reason

        evidence: list[Any] | Unset = UNSET
        if not isinstance(self.evidence, Unset):
            evidence = self.evidence

        explain_plan: dict[str, Any] | Unset = UNSET
        if not isinstance(self.explain_plan, Unset):
            explain_plan = self.explain_plan.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if decision is not UNSET:
            field_dict["decision"] = decision
        if policy_key is not UNSET:
            field_dict["policy_key"] = policy_key
        if policy_id is not UNSET:
            field_dict["policy_id"] = policy_id
        if policy_version is not UNSET:
            field_dict["policy_version"] = policy_version
        if reason is not UNSET:
            field_dict["reason"] = reason
        if evidence is not UNSET:
            field_dict["evidence"] = evidence
        if explain_plan is not UNSET:
            field_dict["explain_plan"] = explain_plan

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.trace_replay_decision_explain_plan import TraceReplayDecisionExplainPlan

        d = dict(src_dict)
        decision = d.pop("decision", UNSET)

        policy_key = d.pop("policy_key", UNSET)

        policy_id = d.pop("policy_id", UNSET)

        policy_version = d.pop("policy_version", UNSET)

        reason = d.pop("reason", UNSET)

        evidence = cast(list[Any], d.pop("evidence", UNSET))

        _explain_plan = d.pop("explain_plan", UNSET)
        explain_plan: TraceReplayDecisionExplainPlan | Unset
        if isinstance(_explain_plan, Unset):
            explain_plan = UNSET
        else:
            explain_plan = TraceReplayDecisionExplainPlan.from_dict(_explain_plan)

        trace_replay_decision = cls(
            decision=decision,
            policy_key=policy_key,
            policy_id=policy_id,
            policy_version=policy_version,
            reason=reason,
            evidence=evidence,
            explain_plan=explain_plan,
        )

        return trace_replay_decision
