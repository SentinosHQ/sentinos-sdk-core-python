from enum import Enum


class ListNotificationChannelsKind(str, Enum):
    DATADOG = "DATADOG"
    EMAIL = "EMAIL"
    PAGERDUTY = "PAGERDUTY"
    SLACK = "SLACK"
    WEBHOOK = "WEBHOOK"

    def __str__(self) -> str:
        return str(self.value)
