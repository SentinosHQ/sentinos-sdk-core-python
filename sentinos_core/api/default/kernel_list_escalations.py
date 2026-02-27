from http import HTTPStatus
from typing import Any
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.kernel_list_escalations_response_200 import KernelListEscalationsResponse200
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    status: str | Unset = UNSET,
    session_id: str | Unset = UNSET,
    trace_id: UUID | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    params["status"] = status

    params["session_id"] = session_id

    json_trace_id: str | Unset = UNSET
    if not isinstance(trace_id, Unset):
        json_trace_id = str(trace_id)
    params["trace_id"] = json_trace_id

    params["limit"] = limit

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/kernel/escalations",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> KernelListEscalationsResponse200 | None:
    if response.status_code == 200:
        response_200 = KernelListEscalationsResponse200.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[KernelListEscalationsResponse200]:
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
    session_id: str | Unset = UNSET,
    trace_id: UUID | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> Response[KernelListEscalationsResponse200]:
    """List escalations for a tenant

    Args:
        status (str | Unset):
        session_id (str | Unset):
        trace_id (UUID | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[KernelListEscalationsResponse200]
    """

    kwargs = _get_kwargs(
        status=status,
        session_id=session_id,
        trace_id=trace_id,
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
    session_id: str | Unset = UNSET,
    trace_id: UUID | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> KernelListEscalationsResponse200 | None:
    """List escalations for a tenant

    Args:
        status (str | Unset):
        session_id (str | Unset):
        trace_id (UUID | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        KernelListEscalationsResponse200
    """

    return sync_detailed(
        client=client,
        status=status,
        session_id=session_id,
        trace_id=trace_id,
        limit=limit,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    status: str | Unset = UNSET,
    session_id: str | Unset = UNSET,
    trace_id: UUID | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> Response[KernelListEscalationsResponse200]:
    """List escalations for a tenant

    Args:
        status (str | Unset):
        session_id (str | Unset):
        trace_id (UUID | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[KernelListEscalationsResponse200]
    """

    kwargs = _get_kwargs(
        status=status,
        session_id=session_id,
        trace_id=trace_id,
        limit=limit,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    status: str | Unset = UNSET,
    session_id: str | Unset = UNSET,
    trace_id: UUID | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> KernelListEscalationsResponse200 | None:
    """List escalations for a tenant

    Args:
        status (str | Unset):
        session_id (str | Unset):
        trace_id (UUID | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        KernelListEscalationsResponse200
    """

    return (
        await asyncio_detailed(
            client=client,
            status=status,
            session_id=session_id,
            trace_id=trace_id,
            limit=limit,
        )
    ).parsed
