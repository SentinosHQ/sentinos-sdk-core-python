import datetime
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.chronos_observability_traces_response_200 import ChronosObservabilityTracesResponse200
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    from_: datetime.datetime | Unset = UNSET,
    to: datetime.datetime | Unset = UNSET,
    tool: str | Unset = UNSET,
    decision: str | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    json_from_: str | Unset = UNSET
    if not isinstance(from_, Unset):
        json_from_ = from_.isoformat()
    params["from"] = json_from_

    json_to: str | Unset = UNSET
    if not isinstance(to, Unset):
        json_to = to.isoformat()
    params["to"] = json_to

    params["tool"] = tool

    params["decision"] = decision

    params["limit"] = limit

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/chronos/observability/traces",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ChronosObservabilityTracesResponse200 | None:
    if response.status_code == 200:
        response_200 = ChronosObservabilityTracesResponse200.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ChronosObservabilityTracesResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    from_: datetime.datetime | Unset = UNSET,
    to: datetime.datetime | Unset = UNSET,
    tool: str | Unset = UNSET,
    decision: str | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> Response[ChronosObservabilityTracesResponse200]:
    """Query Chronos observability traces

    Args:
        from_ (datetime.datetime | Unset):
        to (datetime.datetime | Unset):
        tool (str | Unset):
        decision (str | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ChronosObservabilityTracesResponse200]
    """

    kwargs = _get_kwargs(
        from_=from_,
        to=to,
        tool=tool,
        decision=decision,
        limit=limit,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    from_: datetime.datetime | Unset = UNSET,
    to: datetime.datetime | Unset = UNSET,
    tool: str | Unset = UNSET,
    decision: str | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> ChronosObservabilityTracesResponse200 | None:
    """Query Chronos observability traces

    Args:
        from_ (datetime.datetime | Unset):
        to (datetime.datetime | Unset):
        tool (str | Unset):
        decision (str | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ChronosObservabilityTracesResponse200
    """

    return sync_detailed(
        client=client,
        from_=from_,
        to=to,
        tool=tool,
        decision=decision,
        limit=limit,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    from_: datetime.datetime | Unset = UNSET,
    to: datetime.datetime | Unset = UNSET,
    tool: str | Unset = UNSET,
    decision: str | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> Response[ChronosObservabilityTracesResponse200]:
    """Query Chronos observability traces

    Args:
        from_ (datetime.datetime | Unset):
        to (datetime.datetime | Unset):
        tool (str | Unset):
        decision (str | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ChronosObservabilityTracesResponse200]
    """

    kwargs = _get_kwargs(
        from_=from_,
        to=to,
        tool=tool,
        decision=decision,
        limit=limit,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    from_: datetime.datetime | Unset = UNSET,
    to: datetime.datetime | Unset = UNSET,
    tool: str | Unset = UNSET,
    decision: str | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> ChronosObservabilityTracesResponse200 | None:
    """Query Chronos observability traces

    Args:
        from_ (datetime.datetime | Unset):
        to (datetime.datetime | Unset):
        tool (str | Unset):
        decision (str | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ChronosObservabilityTracesResponse200
    """

    return (
        await asyncio_detailed(
            client=client,
            from_=from_,
            to=to,
            tool=tool,
            decision=decision,
            limit=limit,
        )
    ).parsed
