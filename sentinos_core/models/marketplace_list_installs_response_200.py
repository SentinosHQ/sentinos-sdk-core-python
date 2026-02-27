from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.pack_install import PackInstall


T = TypeVar("T", bound="MarketplaceListInstallsResponse200")


@_attrs_define
class MarketplaceListInstallsResponse200:
    """
    Attributes:
        installs (list[PackInstall]):
    """

    installs: list[PackInstall]

    def to_dict(self) -> dict[str, Any]:
        installs = []
        for installs_item_data in self.installs:
            installs_item = installs_item_data.to_dict()
            installs.append(installs_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "installs": installs,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.pack_install import PackInstall

        d = dict(src_dict)
        installs = []
        _installs = d.pop("installs")
        for installs_item_data in _installs:
            installs_item = PackInstall.from_dict(installs_item_data)

            installs.append(installs_item)

        marketplace_list_installs_response_200 = cls(
            installs=installs,
        )

        return marketplace_list_installs_response_200
