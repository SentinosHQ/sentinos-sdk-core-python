from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..models.trace_data_class import TraceDataClass

if TYPE_CHECKING:
    from ..models.trace_privacy_redaction_event import TracePrivacyRedactionEvent


T = TypeVar("T", bound="TracePrivacyScanResult")


@_attrs_define
class TracePrivacyScanResult:
    """
    Attributes:
        tenant_id (str):
        data_class (TraceDataClass):
        policy_version (str):
        redacted (bool):
        redacted_payload (Any):
        events (list[TracePrivacyRedactionEvent]):
        scanned_at (datetime.datetime):
    """

    tenant_id: str
    data_class: TraceDataClass
    policy_version: str
    redacted: bool
    redacted_payload: Any
    events: list[TracePrivacyRedactionEvent]
    scanned_at: datetime.datetime

    def to_dict(self) -> dict[str, Any]:
        tenant_id = self.tenant_id

        data_class = self.data_class.value

        policy_version = self.policy_version

        redacted = self.redacted

        redacted_payload = self.redacted_payload

        events = []
        for events_item_data in self.events:
            events_item = events_item_data.to_dict()
            events.append(events_item)

        scanned_at = self.scanned_at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "tenant_id": tenant_id,
                "data_class": data_class,
                "policy_version": policy_version,
                "redacted": redacted,
                "redacted_payload": redacted_payload,
                "events": events,
                "scanned_at": scanned_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.trace_privacy_redaction_event import TracePrivacyRedactionEvent

        d = dict(src_dict)
        tenant_id = d.pop("tenant_id")

        data_class = TraceDataClass(d.pop("data_class"))

        policy_version = d.pop("policy_version")

        redacted = d.pop("redacted")

        redacted_payload = d.pop("redacted_payload")

        events = []
        _events = d.pop("events")
        for events_item_data in _events:
            events_item = TracePrivacyRedactionEvent.from_dict(events_item_data)

            events.append(events_item)

        scanned_at = isoparse(d.pop("scanned_at"))

        trace_privacy_scan_result = cls(
            tenant_id=tenant_id,
            data_class=data_class,
            policy_version=policy_version,
            redacted=redacted,
            redacted_payload=redacted_payload,
            events=events,
            scanned_at=scanned_at,
        )

        return trace_privacy_scan_result
