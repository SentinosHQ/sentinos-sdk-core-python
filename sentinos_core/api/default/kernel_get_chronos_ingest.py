from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.kernel_get_chronos_ingest_response_200 import KernelGetChronosIngestResponse200
from ...types import Response


def _get_kwargs(
    ingest_id: UUID,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/kernel/chronos/ingest/{ingest_id}".format(
            ingest_id=quote(str(ingest_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> KernelGetChronosIngestResponse200 | None:
    if response.status_code == 200:
        response_200 = KernelGetChronosIngestResponse200.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[KernelGetChronosIngestResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    ingest_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Response[KernelGetChronosIngestResponse200]:
    """Fetch Kernel-recorded Chronos ingest attempt status

    Args:
        ingest_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[KernelGetChronosIngestResponse200]
    """

    kwargs = _get_kwargs(
        ingest_id=ingest_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    ingest_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> KernelGetChronosIngestResponse200 | None:
    """Fetch Kernel-recorded Chronos ingest attempt status

    Args:
        ingest_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        KernelGetChronosIngestResponse200
    """

    return sync_detailed(
        ingest_id=ingest_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    ingest_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Response[KernelGetChronosIngestResponse200]:
    """Fetch Kernel-recorded Chronos ingest attempt status

    Args:
        ingest_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[KernelGetChronosIngestResponse200]
    """

    kwargs = _get_kwargs(
        ingest_id=ingest_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    ingest_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> KernelGetChronosIngestResponse200 | None:
    """Fetch Kernel-recorded Chronos ingest attempt status

    Args:
        ingest_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        KernelGetChronosIngestResponse200
    """

    return (
        await asyncio_detailed(
            ingest_id=ingest_id,
            client=client,
        )
    ).parsed
