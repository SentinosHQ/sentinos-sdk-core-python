from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.policy_dsl_schema import PolicyDslSchema
    from ..models.testcase_suite import TestcaseSuite


T = TypeVar("T", bound="ArbiterCompileResponse200")


@_attrs_define
class ArbiterCompileResponse200:
    """
    Attributes:
        policy_dsl (PolicyDslSchema):
        candidate_rego (str):
        testcases (TestcaseSuite):
        confidence_score (float):
        generated_at (str):
        matched_template (str | Unset):
    """

    policy_dsl: PolicyDslSchema
    candidate_rego: str
    testcases: TestcaseSuite
    confidence_score: float
    generated_at: str
    matched_template: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        policy_dsl = self.policy_dsl.to_dict()

        candidate_rego = self.candidate_rego

        testcases = self.testcases.to_dict()

        confidence_score = self.confidence_score

        generated_at = self.generated_at

        matched_template = self.matched_template

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "policy_dsl": policy_dsl,
                "candidate_rego": candidate_rego,
                "testcases": testcases,
                "confidence_score": confidence_score,
                "generated_at": generated_at,
            }
        )
        if matched_template is not UNSET:
            field_dict["matched_template"] = matched_template

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.policy_dsl_schema import PolicyDslSchema
        from ..models.testcase_suite import TestcaseSuite

        d = dict(src_dict)
        policy_dsl = PolicyDslSchema.from_dict(d.pop("policy_dsl"))

        candidate_rego = d.pop("candidate_rego")

        testcases = TestcaseSuite.from_dict(d.pop("testcases"))

        confidence_score = d.pop("confidence_score")

        generated_at = d.pop("generated_at")

        matched_template = d.pop("matched_template", UNSET)

        arbiter_compile_response_200 = cls(
            policy_dsl=policy_dsl,
            candidate_rego=candidate_rego,
            testcases=testcases,
            confidence_score=confidence_score,
            generated_at=generated_at,
            matched_template=matched_template,
        )

        return arbiter_compile_response_200
