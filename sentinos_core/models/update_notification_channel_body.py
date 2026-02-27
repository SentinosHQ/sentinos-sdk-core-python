from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.update_notification_channel_body_kind import UpdateNotificationChannelBodyKind
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.update_notification_channel_body_config import UpdateNotificationChannelBodyConfig


T = TypeVar("T", bound="UpdateNotificationChannelBody")


@_attrs_define
class UpdateNotificationChannelBody:
    """
    Attributes:
        kind (UpdateNotificationChannelBodyKind | Unset):
        name (str | Unset):
        config (UpdateNotificationChannelBodyConfig | Unset):
        enabled (bool | Unset):
    """

    kind: UpdateNotificationChannelBodyKind | Unset = UNSET
    name: str | Unset = UNSET
    config: UpdateNotificationChannelBodyConfig | Unset = UNSET
    enabled: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        kind: str | Unset = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind.value

        name = self.name

        config: dict[str, Any] | Unset = UNSET
        if not isinstance(self.config, Unset):
            config = self.config.to_dict()

        enabled = self.enabled

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if kind is not UNSET:
            field_dict["kind"] = kind
        if name is not UNSET:
            field_dict["name"] = name
        if config is not UNSET:
            field_dict["config"] = config
        if enabled is not UNSET:
            field_dict["enabled"] = enabled

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_notification_channel_body_config import UpdateNotificationChannelBodyConfig

        d = dict(src_dict)
        _kind = d.pop("kind", UNSET)
        kind: UpdateNotificationChannelBodyKind | Unset
        if isinstance(_kind, Unset):
            kind = UNSET
        else:
            kind = UpdateNotificationChannelBodyKind(_kind)

        name = d.pop("name", UNSET)

        _config = d.pop("config", UNSET)
        config: UpdateNotificationChannelBodyConfig | Unset
        if isinstance(_config, Unset):
            config = UNSET
        else:
            config = UpdateNotificationChannelBodyConfig.from_dict(_config)

        enabled = d.pop("enabled", UNSET)

        update_notification_channel_body = cls(
            kind=kind,
            name=name,
            config=config,
            enabled=enabled,
        )

        update_notification_channel_body.additional_properties = d
        return update_notification_channel_body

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
