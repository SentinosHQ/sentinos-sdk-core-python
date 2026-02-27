from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PolicyDslSchemaMeta")


@_attrs_define
class PolicyDslSchemaMeta:
    """
    Attributes:
        owner (str | Unset):
        severity (str | Unset):
        tags (list[str] | Unset):
        version_hint (str | Unset):
        template_id (str | Unset):
    """

    owner: str | Unset = UNSET
    severity: str | Unset = UNSET
    tags: list[str] | Unset = UNSET
    version_hint: str | Unset = UNSET
    template_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        owner = self.owner

        severity = self.severity

        tags: list[str] | Unset = UNSET
        if not isinstance(self.tags, Unset):
            tags = self.tags

        version_hint = self.version_hint

        template_id = self.template_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if owner is not UNSET:
            field_dict["owner"] = owner
        if severity is not UNSET:
            field_dict["severity"] = severity
        if tags is not UNSET:
            field_dict["tags"] = tags
        if version_hint is not UNSET:
            field_dict["version_hint"] = version_hint
        if template_id is not UNSET:
            field_dict["template_id"] = template_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        owner = d.pop("owner", UNSET)

        severity = d.pop("severity", UNSET)

        tags = cast(list[str], d.pop("tags", UNSET))

        version_hint = d.pop("version_hint", UNSET)

        template_id = d.pop("template_id", UNSET)

        policy_dsl_schema_meta = cls(
            owner=owner,
            severity=severity,
            tags=tags,
            version_hint=version_hint,
            template_id=template_id,
        )

        policy_dsl_schema_meta.additional_properties = d
        return policy_dsl_schema_meta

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
