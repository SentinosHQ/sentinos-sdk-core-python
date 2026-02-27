from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from dateutil.parser import isoparse

T = TypeVar("T", bound="Organization")


@_attrs_define
class Organization:
    """
    Attributes:
        org_id (UUID):
        slug (str):
        name (str):
        status (str):
        created_at (datetime.datetime):
        updated_at (datetime.datetime):
    """

    org_id: UUID
    slug: str
    name: str
    status: str
    created_at: datetime.datetime
    updated_at: datetime.datetime

    def to_dict(self) -> dict[str, Any]:
        org_id = str(self.org_id)

        slug = self.slug

        name = self.name

        status = self.status

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "org_id": org_id,
                "slug": slug,
                "name": name,
                "status": status,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        org_id = UUID(d.pop("org_id"))

        slug = d.pop("slug")

        name = d.pop("name")

        status = d.pop("status")

        created_at = isoparse(d.pop("created_at"))

        updated_at = isoparse(d.pop("updated_at"))

        organization = cls(
            org_id=org_id,
            slug=slug,
            name=name,
            status=status,
            created_at=created_at,
            updated_at=updated_at,
        )

        return organization
