from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.list_incidents_response_200 import ListIncidentsResponse200
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    status: str | Unset = UNSET,
    severity: str | Unset = UNSET,
    source: str | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    params["status"] = status

    params["severity"] = severity

    params["source"] = source

    params["limit"] = limit

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/incidents",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ListIncidentsResponse200 | None:
    if response.status_code == 200:
        response_200 = ListIncidentsResponse200.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ListIncidentsResponse200]:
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
    source: str | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> Response[ListIncidentsResponse200]:
    """List incidents

    Args:
        status (str | Unset):
        severity (str | Unset):
        source (str | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListIncidentsResponse200]
    """

    kwargs = _get_kwargs(
        status=status,
        severity=severity,
        source=source,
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
    source: str | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> ListIncidentsResponse200 | None:
    """List incidents

    Args:
        status (str | Unset):
        severity (str | Unset):
        source (str | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListIncidentsResponse200
    """

    return sync_detailed(
        client=client,
        status=status,
        severity=severity,
        source=source,
        limit=limit,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    status: str | Unset = UNSET,
    severity: str | Unset = UNSET,
    source: str | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> Response[ListIncidentsResponse200]:
    """List incidents

    Args:
        status (str | Unset):
        severity (str | Unset):
        source (str | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListIncidentsResponse200]
    """

    kwargs = _get_kwargs(
        status=status,
        severity=severity,
        source=source,
        limit=limit,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    status: str | Unset = UNSET,
    severity: str | Unset = UNSET,
    source: str | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> ListIncidentsResponse200 | None:
    """List incidents

    Args:
        status (str | Unset):
        severity (str | Unset):
        source (str | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListIncidentsResponse200
    """

    return (
        await asyncio_detailed(
            client=client,
            status=status,
            severity=severity,
            source=source,
            limit=limit,
        )
    ).parsed
