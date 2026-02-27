from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

T = TypeVar("T", bound="MarketplaceInstallPackResponse200")


@_attrs_define
class MarketplaceInstallPackResponse200:
    """
    Attributes:
        install_id (UUID):
        simulation_job_ids (list[UUID]):
    """

    install_id: UUID
    simulation_job_ids: list[UUID]

    def to_dict(self) -> dict[str, Any]:
        install_id = str(self.install_id)

        simulation_job_ids = []
        for simulation_job_ids_item_data in self.simulation_job_ids:
            simulation_job_ids_item = str(simulation_job_ids_item_data)
            simulation_job_ids.append(simulation_job_ids_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "install_id": install_id,
                "simulation_job_ids": simulation_job_ids,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        install_id = UUID(d.pop("install_id"))

        simulation_job_ids = []
        _simulation_job_ids = d.pop("simulation_job_ids")
        for simulation_job_ids_item_data in _simulation_job_ids:
            simulation_job_ids_item = UUID(simulation_job_ids_item_data)

            simulation_job_ids.append(simulation_job_ids_item)

        marketplace_install_pack_response_200 = cls(
            install_id=install_id,
            simulation_job_ids=simulation_job_ids,
        )

        return marketplace_install_pack_response_200
