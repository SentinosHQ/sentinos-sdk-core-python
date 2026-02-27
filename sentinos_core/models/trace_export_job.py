from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..models.trace_data_class import TraceDataClass
from ..types import UNSET, Unset

T = TypeVar("T", bound="TraceExportJob")


@_attrs_define
class TraceExportJob:
    """
    Attributes:
        job_id (UUID):
        tenant_id (str):
        status (str):
        object_url (str):
        trace_count (int):
        created_at (datetime.datetime):
        data_class (TraceDataClass | Unset):
        payload_sha256 (str | Unset):
        retention_until (datetime.datetime | Unset):
    """

    job_id: UUID
    tenant_id: str
    status: str
    object_url: str
    trace_count: int
    created_at: datetime.datetime
    data_class: TraceDataClass | Unset = UNSET
    payload_sha256: str | Unset = UNSET
    retention_until: datetime.datetime | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        job_id = str(self.job_id)

        tenant_id = self.tenant_id

        status = self.status

        object_url = self.object_url

        trace_count = self.trace_count

        created_at = self.created_at.isoformat()

        data_class: str | Unset = UNSET
        if not isinstance(self.data_class, Unset):
            data_class = self.data_class.value

        payload_sha256 = self.payload_sha256

        retention_until: str | Unset = UNSET
        if not isinstance(self.retention_until, Unset):
            retention_until = self.retention_until.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "job_id": job_id,
                "tenant_id": tenant_id,
                "status": status,
                "object_url": object_url,
                "trace_count": trace_count,
                "created_at": created_at,
            }
        )
        if data_class is not UNSET:
            field_dict["data_class"] = data_class
        if payload_sha256 is not UNSET:
            field_dict["payload_sha256"] = payload_sha256
        if retention_until is not UNSET:
            field_dict["retention_until"] = retention_until

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        job_id = UUID(d.pop("job_id"))

        tenant_id = d.pop("tenant_id")

        status = d.pop("status")

        object_url = d.pop("object_url")

        trace_count = d.pop("trace_count")

        created_at = isoparse(d.pop("created_at"))

        _data_class = d.pop("data_class", UNSET)
        data_class: TraceDataClass | Unset
        if isinstance(_data_class, Unset):
            data_class = UNSET
        else:
            data_class = TraceDataClass(_data_class)

        payload_sha256 = d.pop("payload_sha256", UNSET)

        _retention_until = d.pop("retention_until", UNSET)
        retention_until: datetime.datetime | Unset
        if isinstance(_retention_until, Unset):
            retention_until = UNSET
        else:
            retention_until = isoparse(_retention_until)

        trace_export_job = cls(
            job_id=job_id,
            tenant_id=tenant_id,
            status=status,
            object_url=object_url,
            trace_count=trace_count,
            created_at=created_at,
            data_class=data_class,
            payload_sha256=payload_sha256,
            retention_until=retention_until,
        )

        return trace_export_job
