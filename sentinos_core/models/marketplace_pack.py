from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.marketplace_policy_spec import MarketplacePolicySpec


T = TypeVar("T", bound="MarketplacePack")


@_attrs_define
class MarketplacePack:
    """
    Attributes:
        pack_id (str):
        name (str):
        version (str):
        verified (bool):
        policies (list[MarketplacePolicySpec]):
        tags (list[str]):
        install_count (int):
        created_at (datetime.datetime):
        tenant_id (str | Unset):
        description (str | Unset):
        author (str | Unset):
    """

    pack_id: str
    name: str
    version: str
    verified: bool
    policies: list[MarketplacePolicySpec]
    tags: list[str]
    install_count: int
    created_at: datetime.datetime
    tenant_id: str | Unset = UNSET
    description: str | Unset = UNSET
    author: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        pack_id = self.pack_id

        name = self.name

        version = self.version

        verified = self.verified

        policies = []
        for policies_item_data in self.policies:
            policies_item = policies_item_data.to_dict()
            policies.append(policies_item)

        tags = self.tags

        install_count = self.install_count

        created_at = self.created_at.isoformat()

        tenant_id = self.tenant_id

        description = self.description

        author = self.author

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "pack_id": pack_id,
                "name": name,
                "version": version,
                "verified": verified,
                "policies": policies,
                "tags": tags,
                "install_count": install_count,
                "created_at": created_at,
            }
        )
        if tenant_id is not UNSET:
            field_dict["tenant_id"] = tenant_id
        if description is not UNSET:
            field_dict["description"] = description
        if author is not UNSET:
            field_dict["author"] = author

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.marketplace_policy_spec import MarketplacePolicySpec

        d = dict(src_dict)
        pack_id = d.pop("pack_id")

        name = d.pop("name")

        version = d.pop("version")

        verified = d.pop("verified")

        policies = []
        _policies = d.pop("policies")
        for policies_item_data in _policies:
            policies_item = MarketplacePolicySpec.from_dict(policies_item_data)

            policies.append(policies_item)

        tags = cast(list[str], d.pop("tags"))

        install_count = d.pop("install_count")

        created_at = isoparse(d.pop("created_at"))

        tenant_id = d.pop("tenant_id", UNSET)

        description = d.pop("description", UNSET)

        author = d.pop("author", UNSET)

        marketplace_pack = cls(
            pack_id=pack_id,
            name=name,
            version=version,
            verified=verified,
            policies=policies,
            tags=tags,
            install_count=install_count,
            created_at=created_at,
            tenant_id=tenant_id,
            description=description,
            author=author,
        )

        return marketplace_pack
