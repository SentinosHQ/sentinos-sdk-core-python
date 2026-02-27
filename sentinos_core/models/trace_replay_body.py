from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="TraceReplayBody")


@_attrs_define
class TraceReplayBody:
    """
    Attributes:
        policy_keys (list[str] | Unset):
        include_explain (bool | Unset):
    """

    policy_keys: list[str] | Unset = UNSET
    include_explain: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        policy_keys: list[str] | Unset = UNSET
        if not isinstance(self.policy_keys, Unset):
            policy_keys = self.policy_keys

        include_explain = self.include_explain

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if policy_keys is not UNSET:
            field_dict["policy_keys"] = policy_keys
        if include_explain is not UNSET:
            field_dict["include_explain"] = include_explain

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        policy_keys = cast(list[str], d.pop("policy_keys", UNSET))

        include_explain = d.pop("include_explain", UNSET)

        trace_replay_body = cls(
            policy_keys=policy_keys,
            include_explain=include_explain,
        )

        return trace_replay_body
