from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.simulation_job import SimulationJob


T = TypeVar("T", bound="ArbiterGetSimulationJobResponse200")


@_attrs_define
class ArbiterGetSimulationJobResponse200:
    """
    Attributes:
        job (SimulationJob):
    """

    job: SimulationJob

    def to_dict(self) -> dict[str, Any]:
        job = self.job.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "job": job,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.simulation_job import SimulationJob

        d = dict(src_dict)
        job = SimulationJob.from_dict(d.pop("job"))

        arbiter_get_simulation_job_response_200 = cls(
            job=job,
        )

        return arbiter_get_simulation_job_response_200
