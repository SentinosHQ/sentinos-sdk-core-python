from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="TeamSettingsPatchRequest")


@_attrs_define
class TeamSettingsPatchRequest:
    """
    Attributes:
        allow_user_team_create (bool):
        allow_membership_self_manage (bool):
    """

    allow_user_team_create: bool
    allow_membership_self_manage: bool

    def to_dict(self) -> dict[str, Any]:
        allow_user_team_create = self.allow_user_team_create

        allow_membership_self_manage = self.allow_membership_self_manage

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "allow_user_team_create": allow_user_team_create,
                "allow_membership_self_manage": allow_membership_self_manage,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        allow_user_team_create = d.pop("allow_user_team_create")

        allow_membership_self_manage = d.pop("allow_membership_self_manage")

        team_settings_patch_request = cls(
            allow_user_team_create=allow_user_team_create,
            allow_membership_self_manage=allow_membership_self_manage,
        )

        return team_settings_patch_request
