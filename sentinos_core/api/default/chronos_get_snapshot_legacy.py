import datetime
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.chronos_snapshot_schema import ChronosSnapshotSchema
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    anchor: str,
    ts: datetime.datetime | Unset = UNSET,
    depth: int | Unset = UNSET,
    include_decision_traces: bool | Unset = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    params["anchor"] = anchor

    json_ts: str | Unset = UNSET
    if not isinstance(ts, Unset):
        json_ts = ts.isoformat()
    params["ts"] = json_ts

    params["depth"] = depth

    params["include_decision_traces"] = include_decision_traces

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/chronos/snapshot",
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> ChronosSnapshotSchema | None:
    if response.status_code == 200:
        response_200 = ChronosSnapshotSchema.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ChronosSnapshotSchema]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    anchor: str,
    ts: datetime.datetime | Unset = UNSET,
    depth: int | Unset = UNSET,
    include_decision_traces: bool | Unset = UNSET,
) -> Response[ChronosSnapshotSchema]:
    """Legacy snapshot API (query params)

    Args:
        anchor (str):
        ts (datetime.datetime | Unset):
        depth (int | Unset):
        include_decision_traces (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ChronosSnapshotSchema]
    """

    kwargs = _get_kwargs(
        anchor=anchor,
        ts=ts,
        depth=depth,
        include_decision_traces=include_decision_traces,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    anchor: str,
    ts: datetime.datetime | Unset = UNSET,
    depth: int | Unset = UNSET,
    include_decision_traces: bool | Unset = UNSET,
) -> ChronosSnapshotSchema | None:
    """Legacy snapshot API (query params)

    Args:
        anchor (str):
        ts (datetime.datetime | Unset):
        depth (int | Unset):
        include_decision_traces (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ChronosSnapshotSchema
    """

    return sync_detailed(
        client=client,
        anchor=anchor,
        ts=ts,
        depth=depth,
        include_decision_traces=include_decision_traces,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    anchor: str,
    ts: datetime.datetime | Unset = UNSET,
    depth: int | Unset = UNSET,
    include_decision_traces: bool | Unset = UNSET,
) -> Response[ChronosSnapshotSchema]:
    """Legacy snapshot API (query params)

    Args:
        anchor (str):
        ts (datetime.datetime | Unset):
        depth (int | Unset):
        include_decision_traces (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ChronosSnapshotSchema]
    """

    kwargs = _get_kwargs(
        anchor=anchor,
        ts=ts,
        depth=depth,
        include_decision_traces=include_decision_traces,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    anchor: str,
    ts: datetime.datetime | Unset = UNSET,
    depth: int | Unset = UNSET,
    include_decision_traces: bool | Unset = UNSET,
) -> ChronosSnapshotSchema | None:
    """Legacy snapshot API (query params)

    Args:
        anchor (str):
        ts (datetime.datetime | Unset):
        depth (int | Unset):
        include_decision_traces (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ChronosSnapshotSchema
    """

    return (
        await asyncio_detailed(
            client=client,
            anchor=anchor,
            ts=ts,
            depth=depth,
            include_decision_traces=include_decision_traces,
        )
    ).parsed
