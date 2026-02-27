from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.testcase_input import TestcaseInput
    from ..models.testcase_want import TestcaseWant


T = TypeVar("T", bound="Testcase")


@_attrs_define
class Testcase:
    """
    Attributes:
        name (str):
        input_ (TestcaseInput):
        want (TestcaseWant):
    """

    name: str
    input_: TestcaseInput
    want: TestcaseWant

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        input_ = self.input_.to_dict()

        want = self.want.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
                "input": input_,
                "want": want,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.testcase_input import TestcaseInput
        from ..models.testcase_want import TestcaseWant

        d = dict(src_dict)
        name = d.pop("name")

        input_ = TestcaseInput.from_dict(d.pop("input"))

        want = TestcaseWant.from_dict(d.pop("want"))

        testcase = cls(
            name=name,
            input_=input_,
            want=want,
        )

        return testcase
