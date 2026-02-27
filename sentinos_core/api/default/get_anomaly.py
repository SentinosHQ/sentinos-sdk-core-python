from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.anomaly import Anomaly
from ...types import Response


def _get_kwargs(
    anomaly_id: UUID,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/anomalies/{anomaly_id}".format(
            anomaly_id=quote(str(anomaly_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Anomaly | None:
    if response.status_code == 200:
        response_200 = Anomaly.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Anomaly]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    anomaly_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Anomaly]:
    """Get anomaly by id

    Args:
        anomaly_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Anomaly]
    """

    kwargs = _get_kwargs(
        anomaly_id=anomaly_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    anomaly_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Anomaly | None:
    """Get anomaly by id

    Args:
        anomaly_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Anomaly
    """

    return sync_detailed(
        anomaly_id=anomaly_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    anomaly_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Anomaly]:
    """Get anomaly by id

    Args:
        anomaly_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Anomaly]
    """

    kwargs = _get_kwargs(
        anomaly_id=anomaly_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    anomaly_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Anomaly | None:
    """Get anomaly by id

    Args:
        anomaly_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Anomaly
    """

    return (
        await asyncio_detailed(
            anomaly_id=anomaly_id,
            client=client,
        )
    ).parsed
