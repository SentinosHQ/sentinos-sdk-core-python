from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from dateutil.parser import isoparse

T = TypeVar("T", bound="TraceRetentionPolicy")


@_attrs_define
class TraceRetentionPolicy:
    """
    Attributes:
        tenant_id (str):
        trace_days (int):
        export_days (int):
        ledger_days (int):
        updated_at (datetime.datetime):
    """

    tenant_id: str
    trace_days: int
    export_days: int
    ledger_days: int
    updated_at: datetime.datetime

    def to_dict(self) -> dict[str, Any]:
        tenant_id = self.tenant_id

        trace_days = self.trace_days

        export_days = self.export_days

        ledger_days = self.ledger_days

        updated_at = self.updated_at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "tenant_id": tenant_id,
                "trace_days": trace_days,
                "export_days": export_days,
                "ledger_days": ledger_days,
                "updated_at": updated_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        tenant_id = d.pop("tenant_id")

        trace_days = d.pop("trace_days")

        export_days = d.pop("export_days")

        ledger_days = d.pop("ledger_days")

        updated_at = isoparse(d.pop("updated_at"))

        trace_retention_policy = cls(
            tenant_id=tenant_id,
            trace_days=trace_days,
            export_days=export_days,
            ledger_days=ledger_days,
            updated_at=updated_at,
        )

        return trace_retention_policy
