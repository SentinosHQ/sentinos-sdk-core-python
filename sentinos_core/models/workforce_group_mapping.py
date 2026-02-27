from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="WorkforceGroupMapping")


@_attrs_define
class WorkforceGroupMapping:
    """
    Attributes:
        mapping_id (UUID):
        org_id (UUID):
        external_group (str):
        priority (int):
        deny_on_match (bool):
        created_at (datetime.datetime):
        updated_at (datetime.datetime):
        target_role_id (UUID | Unset):
        target_team_id (UUID | Unset):
    """

    mapping_id: UUID
    org_id: UUID
    external_group: str
    priority: int
    deny_on_match: bool
    created_at: datetime.datetime
    updated_at: datetime.datetime
    target_role_id: UUID | Unset = UNSET
    target_team_id: UUID | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        mapping_id = str(self.mapping_id)

        org_id = str(self.org_id)

        external_group = self.external_group

        priority = self.priority

        deny_on_match = self.deny_on_match

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        target_role_id: str | Unset = UNSET
        if not isinstance(self.target_role_id, Unset):
            target_role_id = str(self.target_role_id)

        target_team_id: str | Unset = UNSET
        if not isinstance(self.target_team_id, Unset):
            target_team_id = str(self.target_team_id)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "mapping_id": mapping_id,
                "org_id": org_id,
                "external_group": external_group,
                "priority": priority,
                "deny_on_match": deny_on_match,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )
        if target_role_id is not UNSET:
            field_dict["target_role_id"] = target_role_id
        if target_team_id is not UNSET:
            field_dict["target_team_id"] = target_team_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        mapping_id = UUID(d.pop("mapping_id"))

        org_id = UUID(d.pop("org_id"))

        external_group = d.pop("external_group")

        priority = d.pop("priority")

        deny_on_match = d.pop("deny_on_match")

        created_at = isoparse(d.pop("created_at"))

        updated_at = isoparse(d.pop("updated_at"))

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

        workforce_group_mapping = cls(
            mapping_id=mapping_id,
            org_id=org_id,
            external_group=external_group,
            priority=priority,
            deny_on_match=deny_on_match,
            created_at=created_at,
            updated_at=updated_at,
            target_role_id=target_role_id,
            target_team_id=target_team_id,
        )

        return workforce_group_mapping
