from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="WorkforceGroupMappingPatchRequest")


@_attrs_define
class WorkforceGroupMappingPatchRequest:
    """
    Attributes:
        external_group (str | Unset):
        target_role_id (UUID | Unset):
        target_team_id (UUID | Unset):
        priority (int | Unset):
        deny_on_match (bool | Unset):
    """

    external_group: str | Unset = UNSET
    target_role_id: UUID | Unset = UNSET
    target_team_id: UUID | Unset = UNSET
    priority: int | Unset = UNSET
    deny_on_match: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        external_group = self.external_group

        target_role_id: str | Unset = UNSET
        if not isinstance(self.target_role_id, Unset):
            target_role_id = str(self.target_role_id)

        target_team_id: str | Unset = UNSET
        if not isinstance(self.target_team_id, Unset):
            target_team_id = str(self.target_team_id)

        priority = self.priority

        deny_on_match = self.deny_on_match

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if external_group is not UNSET:
            field_dict["external_group"] = external_group
        if target_role_id is not UNSET:
            field_dict["target_role_id"] = target_role_id
        if target_team_id is not UNSET:
            field_dict["target_team_id"] = target_team_id
        if priority is not UNSET:
            field_dict["priority"] = priority
        if deny_on_match is not UNSET:
            field_dict["deny_on_match"] = deny_on_match

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        external_group = d.pop("external_group", UNSET)

        _target_role_id = d.pop("target_role_id", UNSET)
        target_role_id: UUID | Unset
        if isinstance(_target_role_id, Unset):
            target_role_id = UNSET
        else:
            target_role_id = UUID(_target_role_id)

        _target_team_id = d.pop("target_team_id", UNSET)
        target_team_id: UUID | Unset
        if isinstance(_target_team_id, Unset):
            target_team_id = UNSET
        else:
            target_team_id = UUID(_target_team_id)

        priority = d.pop("priority", UNSET)

        deny_on_match = d.pop("deny_on_match", UNSET)

        workforce_group_mapping_patch_request = cls(
            external_group=external_group,
            target_role_id=target_role_id,
            target_team_id=target_team_id,
            priority=priority,
            deny_on_match=deny_on_match,
        )

        return workforce_group_mapping_patch_request
