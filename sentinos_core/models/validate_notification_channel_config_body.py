from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.validate_notification_channel_config_body_kind import ValidateNotificationChannelConfigBodyKind
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.validate_notification_channel_config_body_config import ValidateNotificationChannelConfigBodyConfig


T = TypeVar("T", bound="ValidateNotificationChannelConfigBody")


@_attrs_define
class ValidateNotificationChannelConfigBody:
    """
    Attributes:
        kind (ValidateNotificationChannelConfigBodyKind):
        config (ValidateNotificationChannelConfigBodyConfig | Unset):
    """

    kind: ValidateNotificationChannelConfigBodyKind
    config: ValidateNotificationChannelConfigBodyConfig | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind.value

        config: dict[str, Any] | Unset = UNSET
        if not isinstance(self.config, Unset):
            config = self.config.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "kind": kind,
            }
        )
        if config is not UNSET:
            field_dict["config"] = config

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.validate_notification_channel_config_body_config import (
            ValidateNotificationChannelConfigBodyConfig,
        )

        d = dict(src_dict)
        kind = ValidateNotificationChannelConfigBodyKind(d.pop("kind"))

        _config = d.pop("config", UNSET)
        config: ValidateNotificationChannelConfigBodyConfig | Unset
        if isinstance(_config, Unset):
            config = UNSET
        else:
            config = ValidateNotificationChannelConfigBodyConfig.from_dict(_config)

        validate_notification_channel_config_body = cls(
            kind=kind,
            config=config,
        )

        validate_notification_channel_config_body.additional_properties = d
        return validate_notification_channel_config_body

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
