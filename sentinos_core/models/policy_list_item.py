from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..models.policy_status import PolicyStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.policy_metadata_schema import PolicyMetadataSchema


T = TypeVar("T", bound="PolicyListItem")


@_attrs_define
class PolicyListItem:
    """
    Attributes:
        policy_id (str):
        version (str):
        status (PolicyStatus):
        metadata (PolicyMetadataSchema):
        created_at (str):
        compiled_bundle_key (str | Unset):
        verification_status (str | Unset):
        promoted_at (str | Unset):
    """

    policy_id: str
    version: str
    status: PolicyStatus
    metadata: PolicyMetadataSchema
    created_at: str
    compiled_bundle_key: str | Unset = UNSET
    verification_status: str | Unset = UNSET
    promoted_at: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        policy_id = self.policy_id

        version = self.version

        status = self.status.value

        metadata = self.metadata.to_dict()

        created_at = self.created_at

        compiled_bundle_key = self.compiled_bundle_key

        verification_status = self.verification_status

        promoted_at = self.promoted_at

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "policy_id": policy_id,
                "version": version,
                "status": status,
                "metadata": metadata,
                "created_at": created_at,
            }
        )
        if compiled_bundle_key is not UNSET:
            field_dict["compiled_bundle_key"] = compiled_bundle_key
        if verification_status is not UNSET:
            field_dict["verification_status"] = verification_status
        if promoted_at is not UNSET:
            field_dict["promoted_at"] = promoted_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.policy_metadata_schema import PolicyMetadataSchema

        d = dict(src_dict)
        policy_id = d.pop("policy_id")

        version = d.pop("version")

        status = PolicyStatus(d.pop("status"))

        metadata = PolicyMetadataSchema.from_dict(d.pop("metadata"))

        created_at = d.pop("created_at")

        compiled_bundle_key = d.pop("compiled_bundle_key", UNSET)

        verification_status = d.pop("verification_status", UNSET)

        promoted_at = d.pop("promoted_at", UNSET)

        policy_list_item = cls(
            policy_id=policy_id,
            version=version,
            status=status,
            metadata=metadata,
            created_at=created_at,
            compiled_bundle_key=compiled_bundle_key,
            verification_status=verification_status,
            promoted_at=promoted_at,
        )

        return policy_list_item
