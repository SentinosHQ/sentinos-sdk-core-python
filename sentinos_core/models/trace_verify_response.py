from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="TraceVerifyResponse")


@_attrs_define
class TraceVerifyResponse:
    """
    Attributes:
        trace_id (UUID):
        verified (bool):
        signed_by (str | Unset):
    """

    trace_id: UUID
    verified: bool
    signed_by: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        trace_id = str(self.trace_id)

        verified = self.verified

        signed_by = self.signed_by

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "trace_id": trace_id,
                "verified": verified,
            }
        )
        if signed_by is not UNSET:
            field_dict["signed_by"] = signed_by

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        trace_id = UUID(d.pop("trace_id"))

        verified = d.pop("verified")

        signed_by = d.pop("signed_by", UNSET)

        trace_verify_response = cls(
            trace_id=trace_id,
            verified=verified,
            signed_by=signed_by,
        )

        return trace_verify_response
