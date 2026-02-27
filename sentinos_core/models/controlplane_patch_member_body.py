from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.controlplane_patch_member_body_status import ControlplanePatchMemberBodyStatus

T = TypeVar("T", bound="ControlplanePatchMemberBody")


@_attrs_define
class ControlplanePatchMemberBody:
    """
    Attributes:
        status (ControlplanePatchMemberBodyStatus):
    """

    status: ControlplanePatchMemberBodyStatus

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
        status = ControlplanePatchMemberBodyStatus(d.pop("status"))

        controlplane_patch_member_body = cls(
            status=status,
        )

        return controlplane_patch_member_body
