from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="ControlplaneCreateRoleBody")


@_attrs_define
class ControlplaneCreateRoleBody:
    """
    Attributes:
        name (str):
        slug (str):
        permissions (list[str]):
    """

    name: str
    slug: str
    permissions: list[str]

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        slug = self.slug

        permissions = self.permissions

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
                "slug": slug,
                "permissions": permissions,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        slug = d.pop("slug")

        permissions = cast(list[str], d.pop("permissions"))

        controlplane_create_role_body = cls(
            name=name,
            slug=slug,
            permissions=permissions,
        )

        return controlplane_create_role_body
