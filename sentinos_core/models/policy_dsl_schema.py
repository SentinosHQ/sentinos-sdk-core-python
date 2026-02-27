from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.policy_dsl_schema_meta import PolicyDslSchemaMeta
    from ..models.policy_dsl_schema_rules_item import PolicyDslSchemaRulesItem
    from ..models.temporal_clause import TemporalClause


T = TypeVar("T", bound="PolicyDslSchema")


@_attrs_define
class PolicyDslSchema:
    """
    Attributes:
        target_tools (list[str]):
        rules (list[PolicyDslSchemaRulesItem]):
        meta (PolicyDslSchemaMeta):
        temporal_clauses (list[TemporalClause] | Unset):
    """

    target_tools: list[str]
    rules: list[PolicyDslSchemaRulesItem]
    meta: PolicyDslSchemaMeta
    temporal_clauses: list[TemporalClause] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        target_tools = self.target_tools

        rules = []
        for rules_item_data in self.rules:
            rules_item = rules_item_data.to_dict()
            rules.append(rules_item)

        meta = self.meta.to_dict()

        temporal_clauses: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.temporal_clauses, Unset):
            temporal_clauses = []
            for temporal_clauses_item_data in self.temporal_clauses:
                temporal_clauses_item = temporal_clauses_item_data.to_dict()
                temporal_clauses.append(temporal_clauses_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "target_tools": target_tools,
                "rules": rules,
                "meta": meta,
            }
        )
        if temporal_clauses is not UNSET:
            field_dict["temporal_clauses"] = temporal_clauses

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.policy_dsl_schema_meta import PolicyDslSchemaMeta
        from ..models.policy_dsl_schema_rules_item import PolicyDslSchemaRulesItem
        from ..models.temporal_clause import TemporalClause

        d = dict(src_dict)
        target_tools = cast(list[str], d.pop("target_tools"))

        rules = []
        _rules = d.pop("rules")
        for rules_item_data in _rules:
            rules_item = PolicyDslSchemaRulesItem.from_dict(rules_item_data)

            rules.append(rules_item)

        meta = PolicyDslSchemaMeta.from_dict(d.pop("meta"))

        _temporal_clauses = d.pop("temporal_clauses", UNSET)
        temporal_clauses: list[TemporalClause] | Unset = UNSET
        if _temporal_clauses is not UNSET:
            temporal_clauses = []
            for temporal_clauses_item_data in _temporal_clauses:
                temporal_clauses_item = TemporalClause.from_dict(temporal_clauses_item_data)

                temporal_clauses.append(temporal_clauses_item)

        policy_dsl_schema = cls(
            target_tools=target_tools,
            rules=rules,
            meta=meta,
            temporal_clauses=temporal_clauses,
        )

        return policy_dsl_schema
