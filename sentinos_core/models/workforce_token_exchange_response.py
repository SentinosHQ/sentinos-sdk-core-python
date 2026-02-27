from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.membership import Membership
    from ..models.workforce_auth_tokens import WorkforceAuthTokens
    from ..models.workforce_subject import WorkforceSubject


T = TypeVar("T", bound="WorkforceTokenExchangeResponse")


@_attrs_define
class WorkforceTokenExchangeResponse:
    """
    Attributes:
        tokens (WorkforceAuthTokens):
        subject (WorkforceSubject):
        membership (Membership):
    """

    tokens: WorkforceAuthTokens
    subject: WorkforceSubject
    membership: Membership

    def to_dict(self) -> dict[str, Any]:
        tokens = self.tokens.to_dict()

        subject = self.subject.to_dict()

        membership = self.membership.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "tokens": tokens,
                "subject": subject,
                "membership": membership,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.membership import Membership
        from ..models.workforce_auth_tokens import WorkforceAuthTokens
        from ..models.workforce_subject import WorkforceSubject

        d = dict(src_dict)
        tokens = WorkforceAuthTokens.from_dict(d.pop("tokens"))

        subject = WorkforceSubject.from_dict(d.pop("subject"))

        membership = Membership.from_dict(d.pop("membership"))

        workforce_token_exchange_response = cls(
            tokens=tokens,
            subject=subject,
            membership=membership,
        )

        return workforce_token_exchange_response
