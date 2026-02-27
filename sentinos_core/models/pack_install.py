from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="PackInstall")


@_attrs_define
class PackInstall:
    """
    Attributes:
        install_id (UUID):
        tenant_id (str):
        pack_id (str):
        installed_version (str):
        status (str):
        simulation_job_ids (list[UUID] | Unset):
        installed_at (datetime.datetime | Unset):
        installed_by (str | Unset):
    """

    install_id: UUID
    tenant_id: str
    pack_id: str
    installed_version: str
    status: str
    simulation_job_ids: list[UUID] | Unset = UNSET
    installed_at: datetime.datetime | Unset = UNSET
    installed_by: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        install_id = str(self.install_id)

        tenant_id = self.tenant_id

        pack_id = self.pack_id

        installed_version = self.installed_version

        status = self.status

        simulation_job_ids: list[str] | Unset = UNSET
        if not isinstance(self.simulation_job_ids, Unset):
            simulation_job_ids = []
            for simulation_job_ids_item_data in self.simulation_job_ids:
                simulation_job_ids_item = str(simulation_job_ids_item_data)
                simulation_job_ids.append(simulation_job_ids_item)

        installed_at: str | Unset = UNSET
        if not isinstance(self.installed_at, Unset):
            installed_at = self.installed_at.isoformat()

        installed_by = self.installed_by

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "install_id": install_id,
                "tenant_id": tenant_id,
                "pack_id": pack_id,
                "installed_version": installed_version,
                "status": status,
            }
        )
        if simulation_job_ids is not UNSET:
            field_dict["simulation_job_ids"] = simulation_job_ids
        if installed_at is not UNSET:
            field_dict["installed_at"] = installed_at
        if installed_by is not UNSET:
            field_dict["installed_by"] = installed_by

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        install_id = UUID(d.pop("install_id"))

        tenant_id = d.pop("tenant_id")

        pack_id = d.pop("pack_id")

        installed_version = d.pop("installed_version")

        status = d.pop("status")

        _simulation_job_ids = d.pop("simulation_job_ids", UNSET)
        simulation_job_ids: list[UUID] | Unset = UNSET
        if _simulation_job_ids is not UNSET:
            simulation_job_ids = []
            for simulation_job_ids_item_data in _simulation_job_ids:
                simulation_job_ids_item = UUID(simulation_job_ids_item_data)

                simulation_job_ids.append(simulation_job_ids_item)

        _installed_at = d.pop("installed_at", UNSET)
        installed_at: datetime.datetime | Unset
        if isinstance(_installed_at, Unset):
            installed_at = UNSET
        else:
            installed_at = isoparse(_installed_at)

        installed_by = d.pop("installed_by", UNSET)

        pack_install = cls(
            install_id=install_id,
            tenant_id=tenant_id,
            pack_id=pack_id,
            installed_version=installed_version,
            status=status,
            simulation_job_ids=simulation_job_ids,
            installed_at=installed_at,
            installed_by=installed_by,
        )

        return pack_install
