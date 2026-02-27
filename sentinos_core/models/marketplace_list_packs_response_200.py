from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.marketplace_pack import MarketplacePack


T = TypeVar("T", bound="MarketplaceListPacksResponse200")


@_attrs_define
class MarketplaceListPacksResponse200:
    """
    Attributes:
        packs (list[MarketplacePack]):
    """

    packs: list[MarketplacePack]

    def to_dict(self) -> dict[str, Any]:
        packs = []
        for packs_item_data in self.packs:
            packs_item = packs_item_data.to_dict()
            packs.append(packs_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "packs": packs,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.marketplace_pack import MarketplacePack

        d = dict(src_dict)
        packs = []
        _packs = d.pop("packs")
        for packs_item_data in _packs:
            packs_item = MarketplacePack.from_dict(packs_item_data)

            packs.append(packs_item)

        marketplace_list_packs_response_200 = cls(
            packs=packs,
        )

        return marketplace_list_packs_response_200
