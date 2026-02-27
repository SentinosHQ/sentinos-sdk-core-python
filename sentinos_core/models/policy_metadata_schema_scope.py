from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="PolicyMetadataSchemaScope")


@_attrs_define
class PolicyMetadataSchemaScope:
    """
    Attributes:
        target_tools (list[str]):
        tenants (list[str]):
    """

    target_tools: list[str]
    tenants: list[str]

    def to_dict(self) -> dict[str, Any]:
        target_tools = self.target_tools

        tenants = self.tenants

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "target_tools": target_tools,
                "tenants": tenants,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        target_tools = cast(list[str], d.pop("target_tools"))

        tenants = cast(list[str], d.pop("tenants"))

        policy_metadata_schema_scope = cls(
            target_tools=target_tools,
            tenants=tenants,
        )

        return policy_metadata_schema_scope
