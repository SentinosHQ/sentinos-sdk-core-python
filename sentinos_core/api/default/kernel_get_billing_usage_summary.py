import datetime
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.tenant_usage_summary import TenantUsageSummary
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    period_at: datetime.datetime | Unset = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    json_period_at: str | Unset = UNSET
    if not isinstance(period_at, Unset):
        json_period_at = period_at.isoformat()
    params["period_at"] = json_period_at

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/kernel/billing/usage/summary",
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> TenantUsageSummary | None:
    if response.status_code == 200:
        response_200 = TenantUsageSummary.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[TenantUsageSummary]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    period_at: datetime.datetime | Unset = UNSET,
) -> Response[TenantUsageSummary]:
    """Get usage counters for a billing period (defaults to current UTC month)

    Args:
        period_at (datetime.datetime | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[TenantUsageSummary]
    """

    kwargs = _get_kwargs(
        period_at=period_at,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    period_at: datetime.datetime | Unset = UNSET,
) -> TenantUsageSummary | None:
    """Get usage counters for a billing period (defaults to current UTC month)

    Args:
        period_at (datetime.datetime | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        TenantUsageSummary
    """

    return sync_detailed(
        client=client,
        period_at=period_at,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    period_at: datetime.datetime | Unset = UNSET,
) -> Response[TenantUsageSummary]:
    """Get usage counters for a billing period (defaults to current UTC month)

    Args:
        period_at (datetime.datetime | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[TenantUsageSummary]
    """

    kwargs = _get_kwargs(
        period_at=period_at,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    period_at: datetime.datetime | Unset = UNSET,
) -> TenantUsageSummary | None:
    """Get usage counters for a billing period (defaults to current UTC month)

    Args:
        period_at (datetime.datetime | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        TenantUsageSummary
    """

    return (
        await asyncio_detailed(
            client=client,
            period_at=period_at,
        )
    ).parsed
