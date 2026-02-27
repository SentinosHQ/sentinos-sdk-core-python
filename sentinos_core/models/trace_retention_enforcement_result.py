from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.trace_retention_enforcement_result_exports_affected_by_class import (
        TraceRetentionEnforcementResultExportsAffectedByClass,
    )
    from ..models.trace_retention_enforcement_result_traces_affected_by_class import (
        TraceRetentionEnforcementResultTracesAffectedByClass,
    )


T = TypeVar("T", bound="TraceRetentionEnforcementResult")


@_attrs_define
class TraceRetentionEnforcementResult:
    """
    Attributes:
        tenant_id (str):
        dry_run (bool):
        traces_cutoff (datetime.datetime):
        exports_cutoff (datetime.datetime):
        ledger_cutoff (datetime.datetime):
        traces_affected (int):
        exports_affected (int):
        ledger_anchors_affected (int):
        traces_affected_by_class (TraceRetentionEnforcementResultTracesAffectedByClass | Unset):
        exports_affected_by_class (TraceRetentionEnforcementResultExportsAffectedByClass | Unset):
    """

    tenant_id: str
    dry_run: bool
    traces_cutoff: datetime.datetime
    exports_cutoff: datetime.datetime
    ledger_cutoff: datetime.datetime
    traces_affected: int
    exports_affected: int
    ledger_anchors_affected: int
    traces_affected_by_class: TraceRetentionEnforcementResultTracesAffectedByClass | Unset = UNSET
    exports_affected_by_class: TraceRetentionEnforcementResultExportsAffectedByClass | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        tenant_id = self.tenant_id

        dry_run = self.dry_run

        traces_cutoff = self.traces_cutoff.isoformat()

        exports_cutoff = self.exports_cutoff.isoformat()

        ledger_cutoff = self.ledger_cutoff.isoformat()

        traces_affected = self.traces_affected

        exports_affected = self.exports_affected

        ledger_anchors_affected = self.ledger_anchors_affected

        traces_affected_by_class: dict[str, Any] | Unset = UNSET
        if not isinstance(self.traces_affected_by_class, Unset):
            traces_affected_by_class = self.traces_affected_by_class.to_dict()

        exports_affected_by_class: dict[str, Any] | Unset = UNSET
        if not isinstance(self.exports_affected_by_class, Unset):
            exports_affected_by_class = self.exports_affected_by_class.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "tenant_id": tenant_id,
                "dry_run": dry_run,
                "traces_cutoff": traces_cutoff,
                "exports_cutoff": exports_cutoff,
                "ledger_cutoff": ledger_cutoff,
                "traces_affected": traces_affected,
                "exports_affected": exports_affected,
                "ledger_anchors_affected": ledger_anchors_affected,
            }
        )
        if traces_affected_by_class is not UNSET:
            field_dict["traces_affected_by_class"] = traces_affected_by_class
        if exports_affected_by_class is not UNSET:
            field_dict["exports_affected_by_class"] = exports_affected_by_class

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.trace_retention_enforcement_result_exports_affected_by_class import (
            TraceRetentionEnforcementResultExportsAffectedByClass,
        )
        from ..models.trace_retention_enforcement_result_traces_affected_by_class import (
            TraceRetentionEnforcementResultTracesAffectedByClass,
        )

        d = dict(src_dict)
        tenant_id = d.pop("tenant_id")

        dry_run = d.pop("dry_run")

        traces_cutoff = isoparse(d.pop("traces_cutoff"))

        exports_cutoff = isoparse(d.pop("exports_cutoff"))

        ledger_cutoff = isoparse(d.pop("ledger_cutoff"))

        traces_affected = d.pop("traces_affected")

        exports_affected = d.pop("exports_affected")

        ledger_anchors_affected = d.pop("ledger_anchors_affected")

        _traces_affected_by_class = d.pop("traces_affected_by_class", UNSET)
        traces_affected_by_class: TraceRetentionEnforcementResultTracesAffectedByClass | Unset
        if isinstance(_traces_affected_by_class, Unset):
            traces_affected_by_class = UNSET
        else:
            traces_affected_by_class = TraceRetentionEnforcementResultTracesAffectedByClass.from_dict(
                _traces_affected_by_class
            )

        _exports_affected_by_class = d.pop("exports_affected_by_class", UNSET)
        exports_affected_by_class: TraceRetentionEnforcementResultExportsAffectedByClass | Unset
        if isinstance(_exports_affected_by_class, Unset):
            exports_affected_by_class = UNSET
        else:
            exports_affected_by_class = TraceRetentionEnforcementResultExportsAffectedByClass.from_dict(
                _exports_affected_by_class
            )

        trace_retention_enforcement_result = cls(
            tenant_id=tenant_id,
            dry_run=dry_run,
            traces_cutoff=traces_cutoff,
            exports_cutoff=exports_cutoff,
            ledger_cutoff=ledger_cutoff,
            traces_affected=traces_affected,
            exports_affected=exports_affected,
            ledger_anchors_affected=ledger_anchors_affected,
            traces_affected_by_class=traces_affected_by_class,
            exports_affected_by_class=exports_affected_by_class,
        )

        return trace_retention_enforcement_result
