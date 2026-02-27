from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.simulation_job_candidate import SimulationJobCandidate
    from ..models.simulation_job_result import SimulationJobResult


T = TypeVar("T", bound="SimulationJob")


@_attrs_define
class SimulationJob:
    """
    Attributes:
        job_id (UUID):
        tenant_id (str):
        status (str):
        trace_limit (int):
        candidate (SimulationJobCandidate):
        created_at (datetime.datetime):
        result (SimulationJobResult | Unset):
        error (str | Unset):
        completed_at (datetime.datetime | Unset):
    """

    job_id: UUID
    tenant_id: str
    status: str
    trace_limit: int
    candidate: SimulationJobCandidate
    created_at: datetime.datetime
    result: SimulationJobResult | Unset = UNSET
    error: str | Unset = UNSET
    completed_at: datetime.datetime | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        job_id = str(self.job_id)

        tenant_id = self.tenant_id

        status = self.status

        trace_limit = self.trace_limit

        candidate = self.candidate.to_dict()

        created_at = self.created_at.isoformat()

        result: dict[str, Any] | Unset = UNSET
        if not isinstance(self.result, Unset):
            result = self.result.to_dict()

        error = self.error

        completed_at: str | Unset = UNSET
        if not isinstance(self.completed_at, Unset):
            completed_at = self.completed_at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "job_id": job_id,
                "tenant_id": tenant_id,
                "status": status,
                "trace_limit": trace_limit,
                "candidate": candidate,
                "created_at": created_at,
            }
        )
        if result is not UNSET:
            field_dict["result"] = result
        if error is not UNSET:
            field_dict["error"] = error
        if completed_at is not UNSET:
            field_dict["completed_at"] = completed_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.simulation_job_candidate import SimulationJobCandidate
        from ..models.simulation_job_result import SimulationJobResult

        d = dict(src_dict)
        job_id = UUID(d.pop("job_id"))

        tenant_id = d.pop("tenant_id")

        status = d.pop("status")

        trace_limit = d.pop("trace_limit")

        candidate = SimulationJobCandidate.from_dict(d.pop("candidate"))

        created_at = isoparse(d.pop("created_at"))

        _result = d.pop("result", UNSET)
        result: SimulationJobResult | Unset
        if isinstance(_result, Unset):
            result = UNSET
        else:
            result = SimulationJobResult.from_dict(_result)

        error = d.pop("error", UNSET)

        _completed_at = d.pop("completed_at", UNSET)
        completed_at: datetime.datetime | Unset
        if isinstance(_completed_at, Unset):
            completed_at = UNSET
        else:
            completed_at = isoparse(_completed_at)

        simulation_job = cls(
            job_id=job_id,
            tenant_id=tenant_id,
            status=status,
            trace_limit=trace_limit,
            candidate=candidate,
            created_at=created_at,
            result=result,
            error=error,
            completed_at=completed_at,
        )

        return simulation_job
