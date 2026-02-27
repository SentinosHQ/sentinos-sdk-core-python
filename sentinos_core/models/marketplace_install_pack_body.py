from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.marketplace_install_pack_body_target_status import MarketplaceInstallPackBodyTargetStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="MarketplaceInstallPackBody")


@_attrs_define
class MarketplaceInstallPackBody:
    """
    Attributes:
        target_status (MarketplaceInstallPackBodyTargetStatus | Unset):
        skip_simulation (bool | Unset):
        trace_limit (int | Unset):  Default: 100.
    """

    target_status: MarketplaceInstallPackBodyTargetStatus | Unset = UNSET
    skip_simulation: bool | Unset = UNSET
    trace_limit: int | Unset = 100

    def to_dict(self) -> dict[str, Any]:
        target_status: str | Unset = UNSET
        if not isinstance(self.target_status, Unset):
            target_status = self.target_status.value

        skip_simulation = self.skip_simulation

        trace_limit = self.trace_limit

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if target_status is not UNSET:
            field_dict["target_status"] = target_status
        if skip_simulation is not UNSET:
            field_dict["skip_simulation"] = skip_simulation
        if trace_limit is not UNSET:
            field_dict["trace_limit"] = trace_limit

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _target_status = d.pop("target_status", UNSET)
        target_status: MarketplaceInstallPackBodyTargetStatus | Unset
        if isinstance(_target_status, Unset):
            target_status = UNSET
        else:
            target_status = MarketplaceInstallPackBodyTargetStatus(_target_status)

        skip_simulation = d.pop("skip_simulation", UNSET)

        trace_limit = d.pop("trace_limit", UNSET)

        marketplace_install_pack_body = cls(
            target_status=target_status,
            skip_simulation=skip_simulation,
            trace_limit=trace_limit,
        )

        return marketplace_install_pack_body
