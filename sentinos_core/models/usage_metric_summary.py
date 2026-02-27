from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="UsageMetricSummary")


@_attrs_define
class UsageMetricSummary:
    """
    Attributes:
        metric_key (str):
        used (int):
        limit (int):
        remaining (int):
        percent (float):
    """

    metric_key: str
    used: int
    limit: int
    remaining: int
    percent: float

    def to_dict(self) -> dict[str, Any]:
        metric_key = self.metric_key

        used = self.used

        limit = self.limit

        remaining = self.remaining

        percent = self.percent

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "metric_key": metric_key,
                "used": used,
                "limit": limit,
                "remaining": remaining,
                "percent": percent,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        metric_key = d.pop("metric_key")

        used = d.pop("used")

        limit = d.pop("limit")

        remaining = d.pop("remaining")

        percent = d.pop("percent")

        usage_metric_summary = cls(
            metric_key=metric_key,
            used=used,
            limit=limit,
            remaining=remaining,
            percent=percent,
        )

        return usage_metric_summary
