from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..models.trace_data_class import TraceDataClass
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.trace_privacy_policy_update_request_retention_by_class import (
        TracePrivacyPolicyUpdateRequestRetentionByClass,
    )


T = TypeVar("T", bound="TracePrivacyPolicyUpdateRequest")


@_attrs_define
class TracePrivacyPolicyUpdateRequest:
    """
    Attributes:
        enabled (bool | Unset):
        default_class (TraceDataClass | Unset):
        export_redaction_enabled (bool | Unset):
        write_redaction_enabled (bool | Unset):
        write_sealing_enabled (bool | Unset):
        retention_by_class (TracePrivacyPolicyUpdateRequestRetentionByClass | Unset):
    """

    enabled: bool | Unset = UNSET
    default_class: TraceDataClass | Unset = UNSET
    export_redaction_enabled: bool | Unset = UNSET
    write_redaction_enabled: bool | Unset = UNSET
    write_sealing_enabled: bool | Unset = UNSET
    retention_by_class: TracePrivacyPolicyUpdateRequestRetentionByClass | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        enabled = self.enabled

        default_class: str | Unset = UNSET
        if not isinstance(self.default_class, Unset):
            default_class = self.default_class.value

        export_redaction_enabled = self.export_redaction_enabled

        write_redaction_enabled = self.write_redaction_enabled

        write_sealing_enabled = self.write_sealing_enabled

        retention_by_class: dict[str, Any] | Unset = UNSET
        if not isinstance(self.retention_by_class, Unset):
            retention_by_class = self.retention_by_class.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if enabled is not UNSET:
            field_dict["enabled"] = enabled
        if default_class is not UNSET:
            field_dict["default_class"] = default_class
        if export_redaction_enabled is not UNSET:
            field_dict["export_redaction_enabled"] = export_redaction_enabled
        if write_redaction_enabled is not UNSET:
            field_dict["write_redaction_enabled"] = write_redaction_enabled
        if write_sealing_enabled is not UNSET:
            field_dict["write_sealing_enabled"] = write_sealing_enabled
        if retention_by_class is not UNSET:
            field_dict["retention_by_class"] = retention_by_class

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.trace_privacy_policy_update_request_retention_by_class import (
            TracePrivacyPolicyUpdateRequestRetentionByClass,
        )

        d = dict(src_dict)
        enabled = d.pop("enabled", UNSET)

        _default_class = d.pop("default_class", UNSET)
        default_class: TraceDataClass | Unset
        if isinstance(_default_class, Unset):
            default_class = UNSET
        else:
            default_class = TraceDataClass(_default_class)

        export_redaction_enabled = d.pop("export_redaction_enabled", UNSET)

        write_redaction_enabled = d.pop("write_redaction_enabled", UNSET)

        write_sealing_enabled = d.pop("write_sealing_enabled", UNSET)

        _retention_by_class = d.pop("retention_by_class", UNSET)
        retention_by_class: TracePrivacyPolicyUpdateRequestRetentionByClass | Unset
        if isinstance(_retention_by_class, Unset):
            retention_by_class = UNSET
        else:
            retention_by_class = TracePrivacyPolicyUpdateRequestRetentionByClass.from_dict(_retention_by_class)

        trace_privacy_policy_update_request = cls(
            enabled=enabled,
            default_class=default_class,
            export_redaction_enabled=export_redaction_enabled,
            write_redaction_enabled=write_redaction_enabled,
            write_sealing_enabled=write_sealing_enabled,
            retention_by_class=retention_by_class,
        )

        return trace_privacy_policy_update_request
