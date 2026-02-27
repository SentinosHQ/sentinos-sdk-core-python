from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..models.service_account_record_status import ServiceAccountRecordStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="ServiceAccountRecord")


@_attrs_define
class ServiceAccountRecord:
    """
    Attributes:
        service_account_id (UUID):
        org_id (UUID):
        name (str):
        status (ServiceAccountRecordStatus):
        created_at (datetime.datetime):
        updated_at (datetime.datetime):
        description (str | Unset):
    """

    service_account_id: UUID
    org_id: UUID
    name: str
    status: ServiceAccountRecordStatus
    created_at: datetime.datetime
    updated_at: datetime.datetime
    description: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        service_account_id = str(self.service_account_id)

        org_id = str(self.org_id)

        name = self.name

        status = self.status.value

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        description = self.description

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "service_account_id": service_account_id,
                "org_id": org_id,
                "name": name,
                "status": status,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        service_account_id = UUID(d.pop("service_account_id"))

        org_id = UUID(d.pop("org_id"))

        name = d.pop("name")

        status = ServiceAccountRecordStatus(d.pop("status"))

        created_at = isoparse(d.pop("created_at"))

        updated_at = isoparse(d.pop("updated_at"))

        description = d.pop("description", UNSET)

        service_account_record = cls(
            service_account_id=service_account_id,
            org_id=org_id,
            name=name,
            status=status,
            created_at=created_at,
            updated_at=updated_at,
            description=description,
        )

        return service_account_record
