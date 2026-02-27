from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.kernel_list_autonomy_sessions_response_200 import KernelListAutonomySessionsResponse200
from ...models.kernel_list_autonomy_sessions_status import KernelListAutonomySessionsStatus
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    status: KernelListAutonomySessionsStatus | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    json_status: str | Unset = UNSET
    if not isinstance(status, Unset):
        json_status = status.value

    params["status"] = json_status

    params["limit"] = limit

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/kernel/autonomy/sessions",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> KernelListAutonomySessionsResponse200 | None:
    if response.status_code == 200:
        response_200 = KernelListAutonomySessionsResponse200.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[KernelListAutonomySessionsResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    status: KernelListAutonomySessionsStatus | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> Response[KernelListAutonomySessionsResponse200]:
    """List autonomy sessions for a tenant

    Args:
        status (KernelListAutonomySessionsStatus | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[KernelListAutonomySessionsResponse200]
    """

    kwargs = _get_kwargs(
        status=status,
        limit=limit,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    status: KernelListAutonomySessionsStatus | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> KernelListAutonomySessionsResponse200 | None:
    """List autonomy sessions for a tenant

    Args:
        status (KernelListAutonomySessionsStatus | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        KernelListAutonomySessionsResponse200
    """

    return sync_detailed(
        client=client,
        status=status,
        limit=limit,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    status: KernelListAutonomySessionsStatus | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> Response[KernelListAutonomySessionsResponse200]:
    """List autonomy sessions for a tenant

    Args:
        status (KernelListAutonomySessionsStatus | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[KernelListAutonomySessionsResponse200]
    """

    kwargs = _get_kwargs(
        status=status,
        limit=limit,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    status: KernelListAutonomySessionsStatus | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> KernelListAutonomySessionsResponse200 | None:
    """List autonomy sessions for a tenant

    Args:
        status (KernelListAutonomySessionsStatus | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        KernelListAutonomySessionsResponse200
    """

    return (
        await asyncio_detailed(
            client=client,
            status=status,
            limit=limit,
        )
    ).parsed
