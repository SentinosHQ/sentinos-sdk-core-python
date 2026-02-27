from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..models.decision import Decision
from ..models.trace_data_class import TraceDataClass
from ..types import UNSET, Unset

T = TypeVar("T", bound="TraceExportBody")


@_attrs_define
class TraceExportBody:
    """
    Attributes:
        agent_id (str | Unset):
        policy_id (str | Unset):
        decision (Decision | Unset):
        data_class (TraceDataClass | Unset):
        from_ (datetime.datetime | Unset):
        to (datetime.datetime | Unset):
        limit (int | Unset):
    """

    agent_id: str | Unset = UNSET
    policy_id: str | Unset = UNSET
    decision: Decision | Unset = UNSET
    data_class: TraceDataClass | Unset = UNSET
    from_: datetime.datetime | Unset = UNSET
    to: datetime.datetime | Unset = UNSET
    limit: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        agent_id = self.agent_id

        policy_id = self.policy_id

        decision: str | Unset = UNSET
        if not isinstance(self.decision, Unset):
            decision = self.decision.value

        data_class: str | Unset = UNSET
        if not isinstance(self.data_class, Unset):
            data_class = self.data_class.value

        from_: str | Unset = UNSET
        if not isinstance(self.from_, Unset):
            from_ = self.from_.isoformat()

        to: str | Unset = UNSET
        if not isinstance(self.to, Unset):
            to = self.to.isoformat()

        limit = self.limit

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if agent_id is not UNSET:
            field_dict["agent_id"] = agent_id
        if policy_id is not UNSET:
            field_dict["policy_id"] = policy_id
        if decision is not UNSET:
            field_dict["decision"] = decision
        if data_class is not UNSET:
            field_dict["data_class"] = data_class
        if from_ is not UNSET:
            field_dict["from"] = from_
        if to is not UNSET:
            field_dict["to"] = to
        if limit is not UNSET:
            field_dict["limit"] = limit

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        agent_id = d.pop("agent_id", UNSET)

        policy_id = d.pop("policy_id", UNSET)

        _decision = d.pop("decision", UNSET)
        decision: Decision | Unset
        if isinstance(_decision, Unset):
            decision = UNSET
        else:
            decision = Decision(_decision)

        _data_class = d.pop("data_class", UNSET)
        data_class: TraceDataClass | Unset
        if isinstance(_data_class, Unset):
            data_class = UNSET
        else:
            data_class = TraceDataClass(_data_class)

        _from_ = d.pop("from", UNSET)
        from_: datetime.datetime | Unset
        if isinstance(_from_, Unset):
            from_ = UNSET
        else:
            from_ = isoparse(_from_)

        _to = d.pop("to", UNSET)
        to: datetime.datetime | Unset
        if isinstance(_to, Unset):
            to = UNSET
        else:
            to = isoparse(_to)

        limit = d.pop("limit", UNSET)

        trace_export_body = cls(
            agent_id=agent_id,
            policy_id=policy_id,
            decision=decision,
            data_class=data_class,
            from_=from_,
            to=to,
            limit=limit,
        )

        return trace_export_body
