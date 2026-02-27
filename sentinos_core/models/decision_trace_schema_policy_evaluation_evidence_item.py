from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="DecisionTraceSchemaPolicyEvaluationEvidenceItem")


@_attrs_define
class DecisionTraceSchemaPolicyEvaluationEvidenceItem:
    """
    Attributes:
        rule (str | Unset):
        snippet (str | Unset):
        hit (bool | Unset):
        confidence (float | Unset):
    """

    rule: str | Unset = UNSET
    snippet: str | Unset = UNSET
    hit: bool | Unset = UNSET
    confidence: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        rule = self.rule

        snippet = self.snippet

        hit = self.hit

        confidence = self.confidence

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if rule is not UNSET:
            field_dict["rule"] = rule
        if snippet is not UNSET:
            field_dict["snippet"] = snippet
        if hit is not UNSET:
            field_dict["hit"] = hit
        if confidence is not UNSET:
            field_dict["confidence"] = confidence

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        rule = d.pop("rule", UNSET)

        snippet = d.pop("snippet", UNSET)

        hit = d.pop("hit", UNSET)

        confidence = d.pop("confidence", UNSET)

        decision_trace_schema_policy_evaluation_evidence_item = cls(
            rule=rule,
            snippet=snippet,
            hit=hit,
            confidence=confidence,
        )

        decision_trace_schema_policy_evaluation_evidence_item.additional_properties = d
        return decision_trace_schema_policy_evaluation_evidence_item

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
