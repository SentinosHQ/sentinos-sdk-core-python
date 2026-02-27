from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="TraceRetentionUpdateBody")


@_attrs_define
class TraceRetentionUpdateBody:
    """
    Attributes:
        trace_days (int | Unset):
        export_days (int | Unset):
        ledger_days (int | Unset):
    """

    trace_days: int | Unset = UNSET
    export_days: int | Unset = UNSET
    ledger_days: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        trace_days = self.trace_days

        export_days = self.export_days

        ledger_days = self.ledger_days

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if trace_days is not UNSET:
            field_dict["trace_days"] = trace_days
        if export_days is not UNSET:
            field_dict["export_days"] = export_days
        if ledger_days is not UNSET:
            field_dict["ledger_days"] = ledger_days

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        trace_days = d.pop("trace_days", UNSET)

        export_days = d.pop("export_days", UNSET)

        ledger_days = d.pop("ledger_days", UNSET)

        trace_retention_update_body = cls(
            trace_days=trace_days,
            export_days=export_days,
            ledger_days=ledger_days,
        )

        return trace_retention_update_body
