from http import HTTPStatus
from typing import Any
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.list_alerts_response_200 import ListAlertsResponse200
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    status: str | Unset = UNSET,
    severity: str | Unset = UNSET,
    rule_id: UUID | Unset = UNSET,
    incident_id: UUID | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    params["status"] = status

    params["severity"] = severity

    json_rule_id: str | Unset = UNSET
    if not isinstance(rule_id, Unset):
        json_rule_id = str(rule_id)
    params["rule_id"] = json_rule_id

    json_incident_id: str | Unset = UNSET
    if not isinstance(incident_id, Unset):
        json_incident_id = str(incident_id)
    params["incident_id"] = json_incident_id

    params["limit"] = limit

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/alerts",
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> ListAlertsResponse200 | None:
    if response.status_code == 200:
        response_200 = ListAlertsResponse200.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ListAlertsResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    status: str | Unset = UNSET,
    severity: str | Unset = UNSET,
    rule_id: UUID | Unset = UNSET,
    incident_id: UUID | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> Response[ListAlertsResponse200]:
    """List alerts

    Args:
        status (str | Unset):
        severity (str | Unset):
        rule_id (UUID | Unset):
        incident_id (UUID | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListAlertsResponse200]
    """

    kwargs = _get_kwargs(
        status=status,
        severity=severity,
        rule_id=rule_id,
        incident_id=incident_id,
        limit=limit,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    status: str | Unset = UNSET,
    severity: str | Unset = UNSET,
    rule_id: UUID | Unset = UNSET,
    incident_id: UUID | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> ListAlertsResponse200 | None:
    """List alerts

    Args:
        status (str | Unset):
        severity (str | Unset):
        rule_id (UUID | Unset):
        incident_id (UUID | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListAlertsResponse200
    """

    return sync_detailed(
        client=client,
        status=status,
        severity=severity,
        rule_id=rule_id,
        incident_id=incident_id,
        limit=limit,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    status: str | Unset = UNSET,
    severity: str | Unset = UNSET,
    rule_id: UUID | Unset = UNSET,
    incident_id: UUID | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> Response[ListAlertsResponse200]:
    """List alerts

    Args:
        status (str | Unset):
        severity (str | Unset):
        rule_id (UUID | Unset):
        incident_id (UUID | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListAlertsResponse200]
    """

    kwargs = _get_kwargs(
        status=status,
        severity=severity,
        rule_id=rule_id,
        incident_id=incident_id,
        limit=limit,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    status: str | Unset = UNSET,
    severity: str | Unset = UNSET,
    rule_id: UUID | Unset = UNSET,
    incident_id: UUID | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> ListAlertsResponse200 | None:
    """List alerts

    Args:
        status (str | Unset):
        severity (str | Unset):
        rule_id (UUID | Unset):
        incident_id (UUID | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListAlertsResponse200
    """

    return (
        await asyncio_detailed(
            client=client,
            status=status,
            severity=severity,
            rule_id=rule_id,
            incident_id=incident_id,
            limit=limit,
        )
    ).parsed
