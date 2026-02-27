from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.trace_ledger_anchor import TraceLedgerAnchor


T = TypeVar("T", bound="TraceLedgerVerification")


@_attrs_define
class TraceLedgerVerification:
    """
    Attributes:
        trace_id (UUID):
        tenant_id (str):
        canonical_match (bool):
        chain_match (bool):
        chain_continuity_ok (bool):
        verified (bool):
        canonical_hash_stored (str | Unset):
        canonical_hash_actual (str | Unset):
        reason (str | Unset):
        anchor (TraceLedgerAnchor | Unset):
    """

    trace_id: UUID
    tenant_id: str
    canonical_match: bool
    chain_match: bool
    chain_continuity_ok: bool
    verified: bool
    canonical_hash_stored: str | Unset = UNSET
    canonical_hash_actual: str | Unset = UNSET
    reason: str | Unset = UNSET
    anchor: TraceLedgerAnchor | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        trace_id = str(self.trace_id)

        tenant_id = self.tenant_id

        canonical_match = self.canonical_match

        chain_match = self.chain_match

        chain_continuity_ok = self.chain_continuity_ok

        verified = self.verified

        canonical_hash_stored = self.canonical_hash_stored

        canonical_hash_actual = self.canonical_hash_actual

        reason = self.reason

        anchor: dict[str, Any] | Unset = UNSET
        if not isinstance(self.anchor, Unset):
            anchor = self.anchor.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "trace_id": trace_id,
                "tenant_id": tenant_id,
                "canonical_match": canonical_match,
                "chain_match": chain_match,
                "chain_continuity_ok": chain_continuity_ok,
                "verified": verified,
            }
        )
        if canonical_hash_stored is not UNSET:
            field_dict["canonical_hash_stored"] = canonical_hash_stored
        if canonical_hash_actual is not UNSET:
            field_dict["canonical_hash_actual"] = canonical_hash_actual
        if reason is not UNSET:
            field_dict["reason"] = reason
        if anchor is not UNSET:
            field_dict["anchor"] = anchor

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.trace_ledger_anchor import TraceLedgerAnchor

        d = dict(src_dict)
        trace_id = UUID(d.pop("trace_id"))

        tenant_id = d.pop("tenant_id")

        canonical_match = d.pop("canonical_match")

        chain_match = d.pop("chain_match")

        chain_continuity_ok = d.pop("chain_continuity_ok")

        verified = d.pop("verified")

        canonical_hash_stored = d.pop("canonical_hash_stored", UNSET)

        canonical_hash_actual = d.pop("canonical_hash_actual", UNSET)

        reason = d.pop("reason", UNSET)

        _anchor = d.pop("anchor", UNSET)
        anchor: TraceLedgerAnchor | Unset
        if isinstance(_anchor, Unset):
            anchor = UNSET
        else:
            anchor = TraceLedgerAnchor.from_dict(_anchor)

        trace_ledger_verification = cls(
            trace_id=trace_id,
            tenant_id=tenant_id,
            canonical_match=canonical_match,
            chain_match=chain_match,
            chain_continuity_ok=chain_continuity_ok,
            verified=verified,
            canonical_hash_stored=canonical_hash_stored,
            canonical_hash_actual=canonical_hash_actual,
            reason=reason,
            anchor=anchor,
        )

        return trace_ledger_verification
