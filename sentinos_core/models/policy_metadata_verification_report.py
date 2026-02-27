from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.policy_metadata_verification_report_status import PolicyMetadataVerificationReportStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="PolicyMetadataVerificationReport")


@_attrs_define
class PolicyMetadataVerificationReport:
    """
    Attributes:
        status (PolicyMetadataVerificationReportStatus):
        proof_id (str | Unset):
    """

    status: PolicyMetadataVerificationReportStatus
    proof_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        status = self.status.value

        proof_id = self.proof_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "status": status,
            }
        )
        if proof_id is not UNSET:
            field_dict["proof_id"] = proof_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        status = PolicyMetadataVerificationReportStatus(d.pop("status"))

        proof_id = d.pop("proof_id", UNSET)

        policy_metadata_verification_report = cls(
            status=status,
            proof_id=proof_id,
        )

        policy_metadata_verification_report.additional_properties = d
        return policy_metadata_verification_report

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
