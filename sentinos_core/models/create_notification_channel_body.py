from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.create_notification_channel_body_kind import CreateNotificationChannelBodyKind
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.create_notification_channel_body_config import CreateNotificationChannelBodyConfig


T = TypeVar("T", bound="CreateNotificationChannelBody")


@_attrs_define
class CreateNotificationChannelBody:
    """
    Attributes:
        kind (CreateNotificationChannelBodyKind):
        name (str):
        config (CreateNotificationChannelBodyConfig | Unset):
        enabled (bool | Unset):
    """

    kind: CreateNotificationChannelBodyKind
    name: str
    config: CreateNotificationChannelBodyConfig | Unset = UNSET
    enabled: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind.value

        name = self.name

        config: dict[str, Any] | Unset = UNSET
        if not isinstance(self.config, Unset):
            config = self.config.to_dict()

        enabled = self.enabled

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "kind": kind,
                "name": name,
            }
        )
        if config is not UNSET:
            field_dict["config"] = config
        if enabled is not UNSET:
            field_dict["enabled"] = enabled

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.create_notification_channel_body_config import CreateNotificationChannelBodyConfig

        d = dict(src_dict)
        kind = CreateNotificationChannelBodyKind(d.pop("kind"))

        name = d.pop("name")

        _config = d.pop("config", UNSET)
        config: CreateNotificationChannelBodyConfig | Unset
        if isinstance(_config, Unset):
            config = UNSET
        else:
            config = CreateNotificationChannelBodyConfig.from_dict(_config)

        enabled = d.pop("enabled", UNSET)

        create_notification_channel_body = cls(
            kind=kind,
            name=name,
            config=config,
            enabled=enabled,
        )

        create_notification_channel_body.additional_properties = d
        return create_notification_channel_body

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
