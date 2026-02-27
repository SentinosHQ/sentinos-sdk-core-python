from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.policy_metadata_schema import PolicyMetadataSchema


T = TypeVar("T", bound="MarketplacePolicySpec")


@_attrs_define
class MarketplacePolicySpec:
    """
    Attributes:
        policy_id (str):
        rego (str):
        metadata (PolicyMetadataSchema):
    """

    policy_id: str
    rego: str
    metadata: PolicyMetadataSchema

    def to_dict(self) -> dict[str, Any]:
        policy_id = self.policy_id

        rego = self.rego

        metadata = self.metadata.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "policy_id": policy_id,
                "rego": rego,
                "metadata": metadata,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.policy_metadata_schema import PolicyMetadataSchema

        d = dict(src_dict)
        policy_id = d.pop("policy_id")

        rego = d.pop("rego")

        metadata = PolicyMetadataSchema.from_dict(d.pop("metadata"))

        marketplace_policy_spec = cls(
            policy_id=policy_id,
            rego=rego,
            metadata=metadata,
        )

        return marketplace_policy_spec
