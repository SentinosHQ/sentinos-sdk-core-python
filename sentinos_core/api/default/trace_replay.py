from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.trace_replay_body import TraceReplayBody
from ...models.trace_replay_response import TraceReplayResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    trace_id: UUID,
    *,
    body: TraceReplayBody | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/trace/{trace_id}/replay".format(
            trace_id=quote(str(trace_id), safe=""),
        ),
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> TraceReplayResponse | None:
    if response.status_code == 200:
        response_200 = TraceReplayResponse.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[TraceReplayResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    trace_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: TraceReplayBody | Unset = UNSET,
) -> Response[TraceReplayResponse]:
    """Replay a trace against current policy chain to detect decision drift

    Args:
        trace_id (UUID):
        body (TraceReplayBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[TraceReplayResponse]
    """

    kwargs = _get_kwargs(
        trace_id=trace_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    trace_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: TraceReplayBody | Unset = UNSET,
) -> TraceReplayResponse | None:
    """Replay a trace against current policy chain to detect decision drift

    Args:
        trace_id (UUID):
        body (TraceReplayBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        TraceReplayResponse
    """

    return sync_detailed(
        trace_id=trace_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    trace_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: TraceReplayBody | Unset = UNSET,
) -> Response[TraceReplayResponse]:
    """Replay a trace against current policy chain to detect decision drift

    Args:
        trace_id (UUID):
        body (TraceReplayBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[TraceReplayResponse]
    """

    kwargs = _get_kwargs(
        trace_id=trace_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    trace_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: TraceReplayBody | Unset = UNSET,
) -> TraceReplayResponse | None:
    """Replay a trace against current policy chain to detect decision drift

    Args:
        trace_id (UUID):
        body (TraceReplayBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        TraceReplayResponse
    """

    return (
        await asyncio_detailed(
            trace_id=trace_id,
            client=client,
            body=body,
        )
    ).parsed
