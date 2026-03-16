from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.trace_ledger_verification import TraceLedgerVerification
    from ..models.trace_replay_comparison import TraceReplayComparison
    from ..models.trace_replay_decision import TraceReplayDecision


T = TypeVar("T", bound="TraceReplayResponse")


@_attrs_define
class TraceReplayResponse:
    """
    Attributes:
        trace_id (UUID):
        tenant_id (str):
        replayed_at (datetime.datetime):
        policy_keys (list[str]):
        drift_detected (bool):
        original (TraceReplayDecision | Unset):
        replay (TraceReplayDecision | Unset):
        ledger_verification (TraceLedgerVerification | Unset):
        comparison (TraceReplayComparison | Unset):
    """

    trace_id: UUID
    tenant_id: str
    replayed_at: datetime.datetime
    policy_keys: list[str]
    drift_detected: bool
    original: TraceReplayDecision | Unset = UNSET
    replay: TraceReplayDecision | Unset = UNSET
    ledger_verification: TraceLedgerVerification | Unset = UNSET
    comparison: TraceReplayComparison | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        trace_id = str(self.trace_id)

        tenant_id = self.tenant_id

        replayed_at = self.replayed_at.isoformat()

        policy_keys = self.policy_keys

        drift_detected = self.drift_detected

        original: dict[str, Any] | Unset = UNSET
        if not isinstance(self.original, Unset):
            original = self.original.to_dict()

        replay: dict[str, Any] | Unset = UNSET
        if not isinstance(self.replay, Unset):
            replay = self.replay.to_dict()

        ledger_verification: dict[str, Any] | Unset = UNSET
        if not isinstance(self.ledger_verification, Unset):
            ledger_verification = self.ledger_verification.to_dict()

        comparison: dict[str, Any] | Unset = UNSET
        if not isinstance(self.comparison, Unset):
            comparison = self.comparison.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "trace_id": trace_id,
                "tenant_id": tenant_id,
                "replayed_at": replayed_at,
                "policy_keys": policy_keys,
                "drift_detected": drift_detected,
            }
        )
        if original is not UNSET:
            field_dict["original"] = original
        if replay is not UNSET:
            field_dict["replay"] = replay
        if ledger_verification is not UNSET:
            field_dict["ledger_verification"] = ledger_verification
        if comparison is not UNSET:
            field_dict["comparison"] = comparison

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.trace_ledger_verification import TraceLedgerVerification
        from ..models.trace_replay_comparison import TraceReplayComparison
        from ..models.trace_replay_decision import TraceReplayDecision

        d = dict(src_dict)
        trace_id = UUID(d.pop("trace_id"))

        tenant_id = d.pop("tenant_id")

        replayed_at = isoparse(d.pop("replayed_at"))

        policy_keys = cast(list[str], d.pop("policy_keys"))

        drift_detected = d.pop("drift_detected")

        _original = d.pop("original", UNSET)
        original: TraceReplayDecision | Unset
        if isinstance(_original, Unset):
            original = UNSET
        else:
            original = TraceReplayDecision.from_dict(_original)

        _replay = d.pop("replay", UNSET)
        replay: TraceReplayDecision | Unset
        if isinstance(_replay, Unset):
            replay = UNSET
        else:
            replay = TraceReplayDecision.from_dict(_replay)

        _ledger_verification = d.pop("ledger_verification", UNSET)
        ledger_verification: TraceLedgerVerification | Unset
        if isinstance(_ledger_verification, Unset):
            ledger_verification = UNSET
        else:
            ledger_verification = TraceLedgerVerification.from_dict(_ledger_verification)

        _comparison = d.pop("comparison", UNSET)
        comparison: TraceReplayComparison | Unset
        if isinstance(_comparison, Unset):
            comparison = UNSET
        else:
            comparison = TraceReplayComparison.from_dict(_comparison)

        trace_replay_response = cls(
            trace_id=trace_id,
            tenant_id=tenant_id,
            replayed_at=replayed_at,
            policy_keys=policy_keys,
            drift_detected=drift_detected,
            original=original,
            replay=replay,
            ledger_verification=ledger_verification,
            comparison=comparison,
        )

        return trace_replay_response
