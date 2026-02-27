from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.compliance_control_evidence_item_details import ComplianceControlEvidenceItemDetails


T = TypeVar("T", bound="ComplianceControlEvidenceItem")


@_attrs_define
class ComplianceControlEvidenceItem:
    """
    Attributes:
        source (str | Unset):
        metric (str | Unset):
        value (Any | Unset):
        details (ComplianceControlEvidenceItemDetails | Unset):
    """

    source: str | Unset = UNSET
    metric: str | Unset = UNSET
    value: Any | Unset = UNSET
    details: ComplianceControlEvidenceItemDetails | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        source = self.source

        metric = self.metric

        value = self.value

        details: dict[str, Any] | Unset = UNSET
        if not isinstance(self.details, Unset):
            details = self.details.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if source is not UNSET:
            field_dict["source"] = source
        if metric is not UNSET:
            field_dict["metric"] = metric
        if value is not UNSET:
            field_dict["value"] = value
        if details is not UNSET:
            field_dict["details"] = details

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.compliance_control_evidence_item_details import ComplianceControlEvidenceItemDetails

        d = dict(src_dict)
        source = d.pop("source", UNSET)

        metric = d.pop("metric", UNSET)

        value = d.pop("value", UNSET)

        _details = d.pop("details", UNSET)
        details: ComplianceControlEvidenceItemDetails | Unset
        if isinstance(_details, Unset):
            details = UNSET
        else:
            details = ComplianceControlEvidenceItemDetails.from_dict(_details)

        compliance_control_evidence_item = cls(
            source=source,
            metric=metric,
            value=value,
            details=details,
        )

        compliance_control_evidence_item.additional_properties = d
        return compliance_control_evidence_item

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
