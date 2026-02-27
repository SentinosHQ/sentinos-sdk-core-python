from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="TraceLedgerAnchor")


@_attrs_define
class TraceLedgerAnchor:
    """
    Attributes:
        anchor_id (UUID):
        tenant_id (str):
        trace_id (UUID):
        leaf_hash (str):
        chain_hash (str):
        anchored_at (datetime.datetime):
        prev_anchor_id (UUID | Unset):
        prev_chain_hash (str | Unset):
        anchor_ref (str | Unset):
    """

    anchor_id: UUID
    tenant_id: str
    trace_id: UUID
    leaf_hash: str
    chain_hash: str
    anchored_at: datetime.datetime
    prev_anchor_id: UUID | Unset = UNSET
    prev_chain_hash: str | Unset = UNSET
    anchor_ref: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        anchor_id = str(self.anchor_id)

        tenant_id = self.tenant_id

        trace_id = str(self.trace_id)

        leaf_hash = self.leaf_hash

        chain_hash = self.chain_hash

        anchored_at = self.anchored_at.isoformat()

        prev_anchor_id: str | Unset = UNSET
        if not isinstance(self.prev_anchor_id, Unset):
            prev_anchor_id = str(self.prev_anchor_id)

        prev_chain_hash = self.prev_chain_hash

        anchor_ref = self.anchor_ref

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "anchor_id": anchor_id,
                "tenant_id": tenant_id,
                "trace_id": trace_id,
                "leaf_hash": leaf_hash,
                "chain_hash": chain_hash,
                "anchored_at": anchored_at,
            }
        )
        if prev_anchor_id is not UNSET:
            field_dict["prev_anchor_id"] = prev_anchor_id
        if prev_chain_hash is not UNSET:
            field_dict["prev_chain_hash"] = prev_chain_hash
        if anchor_ref is not UNSET:
            field_dict["anchor_ref"] = anchor_ref

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        anchor_id = UUID(d.pop("anchor_id"))

        tenant_id = d.pop("tenant_id")

        trace_id = UUID(d.pop("trace_id"))

        leaf_hash = d.pop("leaf_hash")

        chain_hash = d.pop("chain_hash")

        anchored_at = isoparse(d.pop("anchored_at"))

        _prev_anchor_id = d.pop("prev_anchor_id", UNSET)
        prev_anchor_id: UUID | Unset
        if isinstance(_prev_anchor_id, Unset):
            prev_anchor_id = UNSET
        else:
            prev_anchor_id = UUID(_prev_anchor_id)

        prev_chain_hash = d.pop("prev_chain_hash", UNSET)

        anchor_ref = d.pop("anchor_ref", UNSET)

        trace_ledger_anchor = cls(
            anchor_id=anchor_id,
            tenant_id=tenant_id,
            trace_id=trace_id,
            leaf_hash=leaf_hash,
            chain_hash=chain_hash,
            anchored_at=anchored_at,
            prev_anchor_id=prev_anchor_id,
            prev_chain_hash=prev_chain_hash,
            anchor_ref=anchor_ref,
        )

        return trace_ledger_anchor
