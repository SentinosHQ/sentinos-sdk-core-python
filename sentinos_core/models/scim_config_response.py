from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.scim_token_record import SCIMTokenRecord


T = TypeVar("T", bound="SCIMConfigResponse")


@_attrs_define
class SCIMConfigResponse:
    """
    Attributes:
        org_id (UUID):
        base_url (str):
        token_count (int):
        tokens (list[SCIMTokenRecord]):
    """

    org_id: UUID
    base_url: str
    token_count: int
    tokens: list[SCIMTokenRecord]

    def to_dict(self) -> dict[str, Any]:
        org_id = str(self.org_id)

        base_url = self.base_url

        token_count = self.token_count

        tokens = []
        for tokens_item_data in self.tokens:
            tokens_item = tokens_item_data.to_dict()
            tokens.append(tokens_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "org_id": org_id,
                "base_url": base_url,
                "token_count": token_count,
                "tokens": tokens,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.scim_token_record import SCIMTokenRecord

        d = dict(src_dict)
        org_id = UUID(d.pop("org_id"))

        base_url = d.pop("base_url")

        token_count = d.pop("token_count")

        tokens = []
        _tokens = d.pop("tokens")
        for tokens_item_data in _tokens:
            tokens_item = SCIMTokenRecord.from_dict(tokens_item_data)

            tokens.append(tokens_item)

        scim_config_response = cls(
            org_id=org_id,
            base_url=base_url,
            token_count=token_count,
            tokens=tokens,
        )

        return scim_config_response
