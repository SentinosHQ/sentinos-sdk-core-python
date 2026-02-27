from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..models.trace_data_class import TraceDataClass

if TYPE_CHECKING:
    from ..models.trace_privacy_policy_retention_by_class import TracePrivacyPolicyRetentionByClass


T = TypeVar("T", bound="TracePrivacyPolicy")


@_attrs_define
class TracePrivacyPolicy:
    """
    Attributes:
        tenant_id (str):
        enabled (bool):
        default_class (TraceDataClass):
        export_redaction_enabled (bool):
        write_redaction_enabled (bool):
        write_sealing_enabled (bool):
        retention_by_class (TracePrivacyPolicyRetentionByClass):
        updated_at (datetime.datetime):
    """

    tenant_id: str
    enabled: bool
    default_class: TraceDataClass
    export_redaction_enabled: bool
    write_redaction_enabled: bool
    write_sealing_enabled: bool
    retention_by_class: TracePrivacyPolicyRetentionByClass
    updated_at: datetime.datetime

    def to_dict(self) -> dict[str, Any]:
        tenant_id = self.tenant_id

        enabled = self.enabled

        default_class = self.default_class.value

        export_redaction_enabled = self.export_redaction_enabled

        write_redaction_enabled = self.write_redaction_enabled

        write_sealing_enabled = self.write_sealing_enabled

        retention_by_class = self.retention_by_class.to_dict()

        updated_at = self.updated_at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "tenant_id": tenant_id,
                "enabled": enabled,
                "default_class": default_class,
                "export_redaction_enabled": export_redaction_enabled,
                "write_redaction_enabled": write_redaction_enabled,
                "write_sealing_enabled": write_sealing_enabled,
                "retention_by_class": retention_by_class,
                "updated_at": updated_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.trace_privacy_policy_retention_by_class import TracePrivacyPolicyRetentionByClass

        d = dict(src_dict)
        tenant_id = d.pop("tenant_id")

        enabled = d.pop("enabled")

        default_class = TraceDataClass(d.pop("default_class"))

        export_redaction_enabled = d.pop("export_redaction_enabled")

        write_redaction_enabled = d.pop("write_redaction_enabled")

        write_sealing_enabled = d.pop("write_sealing_enabled")

        retention_by_class = TracePrivacyPolicyRetentionByClass.from_dict(d.pop("retention_by_class"))

        updated_at = isoparse(d.pop("updated_at"))

        trace_privacy_policy = cls(
            tenant_id=tenant_id,
            enabled=enabled,
            default_class=default_class,
            export_redaction_enabled=export_redaction_enabled,
            write_redaction_enabled=write_redaction_enabled,
            write_sealing_enabled=write_sealing_enabled,
            retention_by_class=retention_by_class,
            updated_at=updated_at,
        )

        return trace_privacy_policy
