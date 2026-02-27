from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.org_login_methods import OrgLoginMethods
    from ..models.user_login_method_override import UserLoginMethodOverride


T = TypeVar("T", bound="UserLoginMethodOverrideResponse")


@_attrs_define
class UserLoginMethodOverrideResponse:
    """
    Attributes:
        effective (OrgLoginMethods):
        override (None | Unset | UserLoginMethodOverride):
    """

    effective: OrgLoginMethods
    override: None | Unset | UserLoginMethodOverride = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.user_login_method_override import UserLoginMethodOverride

        effective = self.effective.to_dict()

        override: dict[str, Any] | None | Unset
        if isinstance(self.override, Unset):
            override = UNSET
        elif isinstance(self.override, UserLoginMethodOverride):
            override = self.override.to_dict()
        else:
            override = self.override

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "effective": effective,
            }
        )
        if override is not UNSET:
            field_dict["override"] = override

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.org_login_methods import OrgLoginMethods
        from ..models.user_login_method_override import UserLoginMethodOverride

        d = dict(src_dict)
        effective = OrgLoginMethods.from_dict(d.pop("effective"))

        def _parse_override(data: object) -> None | Unset | UserLoginMethodOverride:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                override_type_1 = UserLoginMethodOverride.from_dict(data)

                return override_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UserLoginMethodOverride, data)

        override = _parse_override(d.pop("override", UNSET))

        user_login_method_override_response = cls(
            effective=effective,
            override=override,
        )

        return user_login_method_override_response
