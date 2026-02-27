from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.chronos_observability_anomalies_response_200 import ChronosObservabilityAnomaliesResponse200
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    threshold: float | Unset = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    params["threshold"] = threshold

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/chronos/observability/anomalies",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ChronosObservabilityAnomaliesResponse200 | None:
    if response.status_code == 200:
        response_200 = ChronosObservabilityAnomaliesResponse200.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ChronosObservabilityAnomaliesResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    threshold: float | Unset = UNSET,
) -> Response[ChronosObservabilityAnomaliesResponse200]:
    """List trace anomalies

    Args:
        threshold (float | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ChronosObservabilityAnomaliesResponse200]
    """

    kwargs = _get_kwargs(
        threshold=threshold,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    threshold: float | Unset = UNSET,
) -> ChronosObservabilityAnomaliesResponse200 | None:
    """List trace anomalies

    Args:
        threshold (float | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ChronosObservabilityAnomaliesResponse200
    """

    return sync_detailed(
        client=client,
        threshold=threshold,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    threshold: float | Unset = UNSET,
) -> Response[ChronosObservabilityAnomaliesResponse200]:
    """List trace anomalies

    Args:
        threshold (float | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ChronosObservabilityAnomaliesResponse200]
    """

    kwargs = _get_kwargs(
        threshold=threshold,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    threshold: float | Unset = UNSET,
) -> ChronosObservabilityAnomaliesResponse200 | None:
    """List trace anomalies

    Args:
        threshold (float | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ChronosObservabilityAnomaliesResponse200
    """

    return (
        await asyncio_detailed(
            client=client,
            threshold=threshold,
        )
    ).parsed
