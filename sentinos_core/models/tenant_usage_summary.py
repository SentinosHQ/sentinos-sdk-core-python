from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from dateutil.parser import isoparse

if TYPE_CHECKING:
    from ..models.usage_metric_summary import UsageMetricSummary


T = TypeVar("T", bound="TenantUsageSummary")


@_attrs_define
class TenantUsageSummary:
    """
    Attributes:
        tenant_id (str):
        period_start (datetime.datetime):
        period_end (datetime.datetime):
        metrics (list[UsageMetricSummary]):
    """

    tenant_id: str
    period_start: datetime.datetime
    period_end: datetime.datetime
    metrics: list[UsageMetricSummary]

    def to_dict(self) -> dict[str, Any]:
        tenant_id = self.tenant_id

        period_start = self.period_start.isoformat()

        period_end = self.period_end.isoformat()

        metrics = []
        for metrics_item_data in self.metrics:
            metrics_item = metrics_item_data.to_dict()
            metrics.append(metrics_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "tenant_id": tenant_id,
                "period_start": period_start,
                "period_end": period_end,
                "metrics": metrics,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.usage_metric_summary import UsageMetricSummary

        d = dict(src_dict)
        tenant_id = d.pop("tenant_id")

        period_start = isoparse(d.pop("period_start"))

        period_end = isoparse(d.pop("period_end"))

        metrics = []
        _metrics = d.pop("metrics")
        for metrics_item_data in _metrics:
            metrics_item = UsageMetricSummary.from_dict(metrics_item_data)

            metrics.append(metrics_item)

        tenant_usage_summary = cls(
            tenant_id=tenant_id,
            period_start=period_start,
            period_end=period_end,
            metrics=metrics,
        )

        return tenant_usage_summary
