from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="SchemasChronosIngestRecord")


@_attrs_define
class SchemasChronosIngestRecord:
    """
    Attributes:
        ingest_id (UUID):
        tenant_id (str):
        status (str):
        created_at (datetime.datetime):
        updated_at (datetime.datetime):
        body_hash (str | Unset):
    """

    ingest_id: UUID
    tenant_id: str
    status: str
    created_at: datetime.datetime
    updated_at: datetime.datetime
    body_hash: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        ingest_id = str(self.ingest_id)

        tenant_id = self.tenant_id

        status = self.status

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        body_hash = self.body_hash

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "ingest_id": ingest_id,
                "tenant_id": tenant_id,
                "status": status,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )
        if body_hash is not UNSET:
            field_dict["body_hash"] = body_hash

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        ingest_id = UUID(d.pop("ingest_id"))

        tenant_id = d.pop("tenant_id")

        status = d.pop("status")

        created_at = isoparse(d.pop("created_at"))

        updated_at = isoparse(d.pop("updated_at"))

        body_hash = d.pop("body_hash", UNSET)

        schemas_chronos_ingest_record = cls(
            ingest_id=ingest_id,
            tenant_id=tenant_id,
            status=status,
            created_at=created_at,
            updated_at=updated_at,
            body_hash=body_hash,
        )

        return schemas_chronos_ingest_record
