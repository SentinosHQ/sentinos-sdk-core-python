from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.distributed_trace_summary import DistributedTraceSummary


T = TypeVar("T", bound="TraceDistributedSummariesResponse200")


@_attrs_define
class TraceDistributedSummariesResponse200:
    """
    Attributes:
        traces (list[DistributedTraceSummary]):
    """

    traces: list[DistributedTraceSummary]

    def to_dict(self) -> dict[str, Any]:
        traces = []
        for traces_item_data in self.traces:
            traces_item = traces_item_data.to_dict()
            traces.append(traces_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "traces": traces,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.distributed_trace_summary import DistributedTraceSummary

        d = dict(src_dict)
        traces = []
        _traces = d.pop("traces")
        for traces_item_data in _traces:
            traces_item = DistributedTraceSummary.from_dict(traces_item_data)

            traces.append(traces_item)

        trace_distributed_summaries_response_200 = cls(
            traces=traces,
        )

        return trace_distributed_summaries_response_200
