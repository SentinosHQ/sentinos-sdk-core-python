from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.testcase import Testcase


T = TypeVar("T", bound="TestcaseSuite")


@_attrs_define
class TestcaseSuite:
    """
    Attributes:
        cases (list[Testcase]):
    """

    cases: list[Testcase]

    def to_dict(self) -> dict[str, Any]:
        cases = []
        for cases_item_data in self.cases:
            cases_item = cases_item_data.to_dict()
            cases.append(cases_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "cases": cases,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.testcase import Testcase

        d = dict(src_dict)
        cases = []
        _cases = d.pop("cases")
        for cases_item_data in _cases:
            cases_item = Testcase.from_dict(cases_item_data)

            cases.append(cases_item)

        testcase_suite = cls(
            cases=cases,
        )

        return testcase_suite
