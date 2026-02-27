from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.trace_data_class import TraceDataClass
from ..types import UNSET, Unset

T = TypeVar("T", bound="TracePrivacyScanRequest")


@_attrs_define
class TracePrivacyScanRequest:
    """
    Attributes:
        payload (Any):
        data_class (TraceDataClass | Unset):
    """

    payload: Any
    data_class: TraceDataClass | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        payload = self.payload

        data_class: str | Unset = UNSET
        if not isinstance(self.data_class, Unset):
            data_class = self.data_class.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "payload": payload,
            }
        )
        if data_class is not UNSET:
            field_dict["data_class"] = data_class

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        payload = d.pop("payload")

        _data_class = d.pop("data_class", UNSET)
        data_class: TraceDataClass | Unset
        if isinstance(_data_class, Unset):
            data_class = UNSET
        else:
            data_class = TraceDataClass(_data_class)

        trace_privacy_scan_request = cls(
            payload=payload,
            data_class=data_class,
        )

        return trace_privacy_scan_request
