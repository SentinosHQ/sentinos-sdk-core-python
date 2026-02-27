from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.a2a_trust_scores_response import A2ATrustScoresResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    agents: str | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    params["agents"] = agents

    params["limit"] = limit

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/a2a/trust-scores",
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> A2ATrustScoresResponse | None:
    if response.status_code == 200:
        response_200 = A2ATrustScoresResponse.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[A2ATrustScoresResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    agents: str | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> Response[A2ATrustScoresResponse]:
    """List agent trust scores derived from handoff outcomes

    Args:
        agents (str | Unset): Comma-separated list of agent ids
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[A2ATrustScoresResponse]
    """

    kwargs = _get_kwargs(
        agents=agents,
        limit=limit,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    agents: str | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> A2ATrustScoresResponse | None:
    """List agent trust scores derived from handoff outcomes

    Args:
        agents (str | Unset): Comma-separated list of agent ids
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        A2ATrustScoresResponse
    """

    return sync_detailed(
        client=client,
        agents=agents,
        limit=limit,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    agents: str | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> Response[A2ATrustScoresResponse]:
    """List agent trust scores derived from handoff outcomes

    Args:
        agents (str | Unset): Comma-separated list of agent ids
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[A2ATrustScoresResponse]
    """

    kwargs = _get_kwargs(
        agents=agents,
        limit=limit,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    agents: str | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> A2ATrustScoresResponse | None:
    """List agent trust scores derived from handoff outcomes

    Args:
        agents (str | Unset): Comma-separated list of agent ids
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        A2ATrustScoresResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            agents=agents,
            limit=limit,
        )
    ).parsed
