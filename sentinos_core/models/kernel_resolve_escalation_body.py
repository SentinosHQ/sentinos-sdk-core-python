from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.kernel_resolve_escalation_body_status import KernelResolveEscalationBodyStatus

T = TypeVar("T", bound="KernelResolveEscalationBody")


@_attrs_define
class KernelResolveEscalationBody:
    """
    Attributes:
        status (KernelResolveEscalationBodyStatus):
    """

    status: KernelResolveEscalationBodyStatus

    def to_dict(self) -> dict[str, Any]:
        status = self.status.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "status": status,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        status = KernelResolveEscalationBodyStatus(d.pop("status"))

        kernel_resolve_escalation_body = cls(
            status=status,
        )

        return kernel_resolve_escalation_body
