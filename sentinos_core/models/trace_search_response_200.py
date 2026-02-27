from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.trace_summary import TraceSummary


T = TypeVar("T", bound="TraceSearchResponse200")


@_attrs_define
class TraceSearchResponse200:
    """
    Attributes:
        traces (list[TraceSummary]):
        next_cursor (str | Unset):
    """

    traces: list[TraceSummary]
    next_cursor: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        traces = []
        for traces_item_data in self.traces:
            traces_item = traces_item_data.to_dict()
            traces.append(traces_item)

        next_cursor = self.next_cursor

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "traces": traces,
            }
        )
        if next_cursor is not UNSET:
            field_dict["next_cursor"] = next_cursor

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.trace_summary import TraceSummary

        d = dict(src_dict)
        traces = []
        _traces = d.pop("traces")
        for traces_item_data in _traces:
            traces_item = TraceSummary.from_dict(traces_item_data)

            traces.append(traces_item)

        next_cursor = d.pop("next_cursor", UNSET)

        trace_search_response_200 = cls(
            traces=traces,
            next_cursor=next_cursor,
        )

        return trace_search_response_200
