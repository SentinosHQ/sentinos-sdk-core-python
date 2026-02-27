from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

from ..models.role_record_role_kind import RoleRecordRoleKind
from ..types import UNSET, Unset

T = TypeVar("T", bound="RoleRecord")


@_attrs_define
class RoleRecord:
    """
    Attributes:
        role_id (UUID):
        name (str):
        slug (str):
        role_kind (RoleRecordRoleKind):
        is_system (bool):
        permissions (list[str]):
        org_id (UUID | Unset):
    """

    role_id: UUID
    name: str
    slug: str
    role_kind: RoleRecordRoleKind
    is_system: bool
    permissions: list[str]
    org_id: UUID | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        role_id = str(self.role_id)

        name = self.name

        slug = self.slug

        role_kind = self.role_kind.value

        is_system = self.is_system

        permissions = self.permissions

        org_id: str | Unset = UNSET
        if not isinstance(self.org_id, Unset):
            org_id = str(self.org_id)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "role_id": role_id,
                "name": name,
                "slug": slug,
                "role_kind": role_kind,
                "is_system": is_system,
                "permissions": permissions,
            }
        )
        if org_id is not UNSET:
            field_dict["org_id"] = org_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        role_id = UUID(d.pop("role_id"))

        name = d.pop("name")

        slug = d.pop("slug")

        role_kind = RoleRecordRoleKind(d.pop("role_kind"))

        is_system = d.pop("is_system")

        permissions = cast(list[str], d.pop("permissions"))

        _org_id = d.pop("org_id", UNSET)
        org_id: UUID | Unset
        if isinstance(_org_id, Unset):
            org_id = UNSET
        else:
            org_id = UUID(_org_id)

        role_record = cls(
            role_id=role_id,
            name=name,
            slug=slug,
            role_kind=role_kind,
            is_system=is_system,
            permissions=permissions,
            org_id=org_id,
        )

        return role_record
