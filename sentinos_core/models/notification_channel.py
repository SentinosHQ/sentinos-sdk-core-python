from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.notification_channel_kind import NotificationChannelKind
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.notification_channel_config import NotificationChannelConfig


T = TypeVar("T", bound="NotificationChannel")


@_attrs_define
class NotificationChannel:
    """
    Attributes:
        channel_id (UUID):
        tenant_id (str):
        kind (NotificationChannelKind):
        name (str):
        enabled (bool):
        created_at (datetime.datetime):
        updated_at (datetime.datetime):
        config (NotificationChannelConfig | Unset):
    """

    channel_id: UUID
    tenant_id: str
    kind: NotificationChannelKind
    name: str
    enabled: bool
    created_at: datetime.datetime
    updated_at: datetime.datetime
    config: NotificationChannelConfig | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        channel_id = str(self.channel_id)

        tenant_id = self.tenant_id

        kind = self.kind.value

        name = self.name

        enabled = self.enabled

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        config: dict[str, Any] | Unset = UNSET
        if not isinstance(self.config, Unset):
            config = self.config.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "channel_id": channel_id,
                "tenant_id": tenant_id,
                "kind": kind,
                "name": name,
                "enabled": enabled,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )
        if config is not UNSET:
            field_dict["config"] = config

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.notification_channel_config import NotificationChannelConfig

        d = dict(src_dict)
        channel_id = UUID(d.pop("channel_id"))

        tenant_id = d.pop("tenant_id")

        kind = NotificationChannelKind(d.pop("kind"))

        name = d.pop("name")

        enabled = d.pop("enabled")

        created_at = isoparse(d.pop("created_at"))

        updated_at = isoparse(d.pop("updated_at"))

        _config = d.pop("config", UNSET)
        config: NotificationChannelConfig | Unset
        if isinstance(_config, Unset):
            config = UNSET
        else:
            config = NotificationChannelConfig.from_dict(_config)

        notification_channel = cls(
            channel_id=channel_id,
            tenant_id=tenant_id,
            kind=kind,
            name=name,
            enabled=enabled,
            created_at=created_at,
            updated_at=updated_at,
            config=config,
        )

        notification_channel.additional_properties = d
        return notification_channel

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
