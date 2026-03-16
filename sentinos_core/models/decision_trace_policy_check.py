from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.decision_trace_policy_check_category import DecisionTracePolicyCheckCategory
from ..models.decision_trace_policy_check_status import DecisionTracePolicyCheckStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="DecisionTracePolicyCheck")


@_attrs_define
class DecisionTracePolicyCheck:
    """
    Attributes:
        key (str):
        label (str):
        category (DecisionTracePolicyCheckCategory):
        status (DecisionTracePolicyCheckStatus):
        reason (str | Unset):
        matched (bool | Unset):
        metadata (dict[str, Any] | Unset):
    """

    key: str
    label: str
    category: DecisionTracePolicyCheckCategory
    status: DecisionTracePolicyCheckStatus
    reason: str | Unset = UNSET
    matched: bool | Unset = UNSET
    metadata: dict[str, Any] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        key = self.key
        label = self.label
        category = self.category.value
        status = self.status.value
        reason = self.reason
        matched = self.matched
        metadata = self.metadata

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "key": key,
                "label": label,
                "category": category,
                "status": status,
            }
        )
        if reason is not UNSET:
            field_dict["reason"] = reason
        if matched is not UNSET:
            field_dict["matched"] = matched
        if metadata is not UNSET:
            field_dict["metadata"] = metadata

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        key = d.pop("key")
        label = d.pop("label")
        category = DecisionTracePolicyCheckCategory(d.pop("category"))
        status = DecisionTracePolicyCheckStatus(d.pop("status"))
        reason = d.pop("reason", UNSET)
        matched = d.pop("matched", UNSET)
        metadata = d.pop("metadata", UNSET)

        decision_trace_policy_check = cls(
            key=key,
            label=label,
            category=category,
            status=status,
            reason=reason,
            matched=matched,
            metadata=metadata,
        )

        decision_trace_policy_check.additional_properties = d
        return decision_trace_policy_check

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
