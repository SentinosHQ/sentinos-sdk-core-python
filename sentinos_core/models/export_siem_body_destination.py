from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.export_siem_body_destination_type import ExportSIEMBodyDestinationType
from ..types import UNSET, Unset

T = TypeVar("T", bound="ExportSIEMBodyDestination")


@_attrs_define
class ExportSIEMBodyDestination:
    """
    Attributes:
        type_ (ExportSIEMBodyDestinationType | Unset):
        url (str | Unset):
        token (str | Unset):
    """

    type_: ExportSIEMBodyDestinationType | Unset = UNSET
    url: str | Unset = UNSET
    token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_.value

        url = self.url

        token = self.token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if type_ is not UNSET:
            field_dict["type"] = type_
        if url is not UNSET:
            field_dict["url"] = url
        if token is not UNSET:
            field_dict["token"] = token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _type_ = d.pop("type", UNSET)
        type_: ExportSIEMBodyDestinationType | Unset
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = ExportSIEMBodyDestinationType(_type_)

        url = d.pop("url", UNSET)

        token = d.pop("token", UNSET)

        export_siem_body_destination = cls(
            type_=type_,
            url=url,
            token=token,
        )

        export_siem_body_destination.additional_properties = d
        return export_siem_body_destination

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
