from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..models.policy_metadata_schema_alert_severity import PolicyMetadataSchemaAlertSeverity
from ..models.policy_metadata_schema_language import PolicyMetadataSchemaLanguage
from ..models.policy_metadata_schema_severity import PolicyMetadataSchemaSeverity
from ..models.policy_metadata_schema_source import PolicyMetadataSchemaSource
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.policy_metadata_schema_scope import PolicyMetadataSchemaScope
    from ..models.policy_metadata_schema_verification_report import PolicyMetadataSchemaVerificationReport


T = TypeVar("T", bound="PolicyMetadataSchema")


@_attrs_define
class PolicyMetadataSchema:
    """
    Attributes:
        policy_id (str):
        version (str):
        scope (PolicyMetadataSchemaScope):
        language (PolicyMetadataSchemaLanguage):
        source (PolicyMetadataSchemaSource):
        created_at (datetime.datetime):
        owner (str | Unset):
        verification_report (PolicyMetadataSchemaVerificationReport | Unset):
        tags (list[str] | Unset):
        severity (PolicyMetadataSchemaSeverity | Unset):
        governance_category (str | Unset):
        alert_on_violation (bool | Unset):
        alert_severity (PolicyMetadataSchemaAlertSeverity | Unset):
    """

    policy_id: str
    version: str
    scope: PolicyMetadataSchemaScope
    language: PolicyMetadataSchemaLanguage
    source: PolicyMetadataSchemaSource
    created_at: datetime.datetime
    owner: str | Unset = UNSET
    verification_report: PolicyMetadataSchemaVerificationReport | Unset = UNSET
    tags: list[str] | Unset = UNSET
    severity: PolicyMetadataSchemaSeverity | Unset = UNSET
    governance_category: str | Unset = UNSET
    alert_on_violation: bool | Unset = UNSET
    alert_severity: PolicyMetadataSchemaAlertSeverity | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        policy_id = self.policy_id

        version = self.version

        scope = self.scope.to_dict()

        language = self.language.value

        source = self.source.value

        created_at = self.created_at.isoformat()

        owner = self.owner

        verification_report: dict[str, Any] | Unset = UNSET
        if not isinstance(self.verification_report, Unset):
            verification_report = self.verification_report.to_dict()

        tags: list[str] | Unset = UNSET
        if not isinstance(self.tags, Unset):
            tags = self.tags

        severity: str | Unset = UNSET
        if not isinstance(self.severity, Unset):
            severity = self.severity.value

        governance_category = self.governance_category

        alert_on_violation = self.alert_on_violation

        alert_severity: str | Unset = UNSET
        if not isinstance(self.alert_severity, Unset):
            alert_severity = self.alert_severity.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "policy_id": policy_id,
                "version": version,
                "scope": scope,
                "language": language,
                "source": source,
                "created_at": created_at,
            }
        )
        if owner is not UNSET:
            field_dict["owner"] = owner
        if verification_report is not UNSET:
            field_dict["verification_report"] = verification_report
        if tags is not UNSET:
            field_dict["tags"] = tags
        if severity is not UNSET:
            field_dict["severity"] = severity
        if governance_category is not UNSET:
            field_dict["governance_category"] = governance_category
        if alert_on_violation is not UNSET:
            field_dict["alert_on_violation"] = alert_on_violation
        if alert_severity is not UNSET:
            field_dict["alert_severity"] = alert_severity

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.policy_metadata_schema_scope import PolicyMetadataSchemaScope
        from ..models.policy_metadata_schema_verification_report import PolicyMetadataSchemaVerificationReport

        d = dict(src_dict)
        policy_id = d.pop("policy_id")

        version = d.pop("version")

        scope = PolicyMetadataSchemaScope.from_dict(d.pop("scope"))

        language = PolicyMetadataSchemaLanguage(d.pop("language"))

        source = PolicyMetadataSchemaSource(d.pop("source"))

        created_at = isoparse(d.pop("created_at"))

        owner = d.pop("owner", UNSET)

        _verification_report = d.pop("verification_report", UNSET)
        verification_report: PolicyMetadataSchemaVerificationReport | Unset
        if isinstance(_verification_report, Unset):
            verification_report = UNSET
        else:
            verification_report = PolicyMetadataSchemaVerificationReport.from_dict(_verification_report)

        tags = cast(list[str], d.pop("tags", UNSET))

        _severity = d.pop("severity", UNSET)
        severity: PolicyMetadataSchemaSeverity | Unset
        if isinstance(_severity, Unset):
            severity = UNSET
        else:
            severity = PolicyMetadataSchemaSeverity(_severity)

        governance_category = d.pop("governance_category", UNSET)

        alert_on_violation = d.pop("alert_on_violation", UNSET)

        _alert_severity = d.pop("alert_severity", UNSET)
        alert_severity: PolicyMetadataSchemaAlertSeverity | Unset
        if isinstance(_alert_severity, Unset):
            alert_severity = UNSET
        else:
            alert_severity = PolicyMetadataSchemaAlertSeverity(_alert_severity)

        policy_metadata_schema = cls(
            policy_id=policy_id,
            version=version,
            scope=scope,
            language=language,
            source=source,
            created_at=created_at,
            owner=owner,
            verification_report=verification_report,
            tags=tags,
            severity=severity,
            governance_category=governance_category,
            alert_on_violation=alert_on_violation,
            alert_severity=alert_severity,
        )

        return policy_metadata_schema
