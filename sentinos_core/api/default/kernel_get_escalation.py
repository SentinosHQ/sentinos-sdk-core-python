from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.kernel_get_escalation_response_200 import KernelGetEscalationResponse200
from ...types import Response


def _get_kwargs(
    escalation_id: UUID,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/kernel/escalations/{escalation_id}".format(
            escalation_id=quote(str(escalation_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> KernelGetEscalationResponse200 | None:
    if response.status_code == 200:
        response_200 = KernelGetEscalationResponse200.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[KernelGetEscalationResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    escalation_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Response[KernelGetEscalationResponse200]:
    """Get a specific escalation by id

    Args:
        escalation_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[KernelGetEscalationResponse200]
    """

    kwargs = _get_kwargs(
        escalation_id=escalation_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    escalation_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> KernelGetEscalationResponse200 | None:
    """Get a specific escalation by id

    Args:
        escalation_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        KernelGetEscalationResponse200
    """

    return sync_detailed(
        escalation_id=escalation_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    escalation_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Response[KernelGetEscalationResponse200]:
    """Get a specific escalation by id

    Args:
        escalation_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[KernelGetEscalationResponse200]
    """

    kwargs = _get_kwargs(
        escalation_id=escalation_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    escalation_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> KernelGetEscalationResponse200 | None:
    """Get a specific escalation by id

    Args:
        escalation_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        KernelGetEscalationResponse200
    """

    return (
        await asyncio_detailed(
            escalation_id=escalation_id,
            client=client,
        )
    ).parsed
