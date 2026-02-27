from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..models.temporal_clause_type import TemporalClauseType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.condition_ast import ConditionAst


T = TypeVar("T", bound="TemporalClause")


@_attrs_define
class TemporalClause:
    """
    Attributes:
        id (str):
        type_ (TemporalClauseType):
        trigger_condition_ast (ConditionAst):
        within_seconds (int):
        approval_event (str | Unset):
    """

    id: str
    type_: TemporalClauseType
    trigger_condition_ast: ConditionAst
    within_seconds: int
    approval_event: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        type_ = self.type_.value

        trigger_condition_ast = self.trigger_condition_ast.to_dict()

        within_seconds = self.within_seconds

        approval_event = self.approval_event

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "type": type_,
                "trigger_condition_ast": trigger_condition_ast,
                "within_seconds": within_seconds,
            }
        )
        if approval_event is not UNSET:
            field_dict["approval_event"] = approval_event

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.condition_ast import ConditionAst

        d = dict(src_dict)
        id = d.pop("id")

        type_ = TemporalClauseType(d.pop("type"))

        trigger_condition_ast = ConditionAst.from_dict(d.pop("trigger_condition_ast"))

        within_seconds = d.pop("within_seconds")

        approval_event = d.pop("approval_event", UNSET)

        temporal_clause = cls(
            id=id,
            type_=type_,
            trigger_condition_ast=trigger_condition_ast,
            within_seconds=within_seconds,
            approval_event=approval_event,
        )

        return temporal_clause
