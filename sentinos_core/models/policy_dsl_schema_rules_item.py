from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..models.policy_dsl_schema_rules_item_action import PolicyDslSchemaRulesItemAction

if TYPE_CHECKING:
    from ..models.condition_ast import ConditionAst


T = TypeVar("T", bound="PolicyDslSchemaRulesItem")


@_attrs_define
class PolicyDslSchemaRulesItem:
    """
    Attributes:
        id (str):
        action (PolicyDslSchemaRulesItemAction):
        condition_ast (ConditionAst):
    """

    id: str
    action: PolicyDslSchemaRulesItemAction
    condition_ast: ConditionAst

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        action = self.action.value

        condition_ast = self.condition_ast.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "action": action,
                "condition_ast": condition_ast,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.condition_ast import ConditionAst

        d = dict(src_dict)
        id = d.pop("id")

        action = PolicyDslSchemaRulesItemAction(d.pop("action"))

        condition_ast = ConditionAst.from_dict(d.pop("condition_ast"))

        policy_dsl_schema_rules_item = cls(
            id=id,
            action=action,
            condition_ast=condition_ast,
        )

        return policy_dsl_schema_rules_item
