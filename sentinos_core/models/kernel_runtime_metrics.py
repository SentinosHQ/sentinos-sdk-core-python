from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.kernel_runtime_metrics_latency_histogram_item import KernelRuntimeMetricsLatencyHistogramItem
    from ..models.kernel_runtime_metrics_wasm_cache import KernelRuntimeMetricsWasmCache


T = TypeVar("T", bound="KernelRuntimeMetrics")


@_attrs_define
class KernelRuntimeMetrics:
    """
    Attributes:
        tenant_id (str):
        cpu_percent (float):
        memory_used_mb (float):
        memory_total_mb (float):
        wasm_cache (KernelRuntimeMetricsWasmCache | Unset):
        latency_avg_ms (float | Unset):
        latency_p99_ms (float | Unset):
        latency_histogram (list[KernelRuntimeMetricsLatencyHistogramItem] | Unset):
        collected_at (datetime.datetime | Unset):
    """

    tenant_id: str
    cpu_percent: float
    memory_used_mb: float
    memory_total_mb: float
    wasm_cache: KernelRuntimeMetricsWasmCache | Unset = UNSET
    latency_avg_ms: float | Unset = UNSET
    latency_p99_ms: float | Unset = UNSET
    latency_histogram: list[KernelRuntimeMetricsLatencyHistogramItem] | Unset = UNSET
    collected_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        tenant_id = self.tenant_id

        cpu_percent = self.cpu_percent

        memory_used_mb = self.memory_used_mb

        memory_total_mb = self.memory_total_mb

        wasm_cache: dict[str, Any] | Unset = UNSET
        if not isinstance(self.wasm_cache, Unset):
            wasm_cache = self.wasm_cache.to_dict()

        latency_avg_ms = self.latency_avg_ms

        latency_p99_ms = self.latency_p99_ms

        latency_histogram: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.latency_histogram, Unset):
            latency_histogram = []
            for latency_histogram_item_data in self.latency_histogram:
                latency_histogram_item = latency_histogram_item_data.to_dict()
                latency_histogram.append(latency_histogram_item)

        collected_at: str | Unset = UNSET
        if not isinstance(self.collected_at, Unset):
            collected_at = self.collected_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "tenant_id": tenant_id,
                "cpu_percent": cpu_percent,
                "memory_used_mb": memory_used_mb,
                "memory_total_mb": memory_total_mb,
            }
        )
        if wasm_cache is not UNSET:
            field_dict["wasm_cache"] = wasm_cache
        if latency_avg_ms is not UNSET:
            field_dict["latency_avg_ms"] = latency_avg_ms
        if latency_p99_ms is not UNSET:
            field_dict["latency_p99_ms"] = latency_p99_ms
        if latency_histogram is not UNSET:
            field_dict["latency_histogram"] = latency_histogram
        if collected_at is not UNSET:
            field_dict["collected_at"] = collected_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.kernel_runtime_metrics_latency_histogram_item import KernelRuntimeMetricsLatencyHistogramItem
        from ..models.kernel_runtime_metrics_wasm_cache import KernelRuntimeMetricsWasmCache

        d = dict(src_dict)
        tenant_id = d.pop("tenant_id")

        cpu_percent = d.pop("cpu_percent")

        memory_used_mb = d.pop("memory_used_mb")

        memory_total_mb = d.pop("memory_total_mb")

        _wasm_cache = d.pop("wasm_cache", UNSET)
        wasm_cache: KernelRuntimeMetricsWasmCache | Unset
        if isinstance(_wasm_cache, Unset):
            wasm_cache = UNSET
        else:
            wasm_cache = KernelRuntimeMetricsWasmCache.from_dict(_wasm_cache)

        latency_avg_ms = d.pop("latency_avg_ms", UNSET)

        latency_p99_ms = d.pop("latency_p99_ms", UNSET)

        _latency_histogram = d.pop("latency_histogram", UNSET)
        latency_histogram: list[KernelRuntimeMetricsLatencyHistogramItem] | Unset = UNSET
        if _latency_histogram is not UNSET:
            latency_histogram = []
            for latency_histogram_item_data in _latency_histogram:
                latency_histogram_item = KernelRuntimeMetricsLatencyHistogramItem.from_dict(latency_histogram_item_data)

                latency_histogram.append(latency_histogram_item)

        _collected_at = d.pop("collected_at", UNSET)
        collected_at: datetime.datetime | Unset
        if isinstance(_collected_at, Unset):
            collected_at = UNSET
        else:
            collected_at = isoparse(_collected_at)

        kernel_runtime_metrics = cls(
            tenant_id=tenant_id,
            cpu_percent=cpu_percent,
            memory_used_mb=memory_used_mb,
            memory_total_mb=memory_total_mb,
            wasm_cache=wasm_cache,
            latency_avg_ms=latency_avg_ms,
            latency_p99_ms=latency_p99_ms,
            latency_histogram=latency_histogram,
            collected_at=collected_at,
        )

        kernel_runtime_metrics.additional_properties = d
        return kernel_runtime_metrics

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
