from __future__ import annotations

from typing import Any

from ...client import AuthenticatedClient, Client
from ...types import Response
from ._raw import build_response


def _get_kwargs(
    *,
    agents: Any | None = None,
    limit: Any | None = None,
    client: AuthenticatedClient | Client,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/a2a/trust-scores",
    }

    params: dict[str, Any] = {}
    if agents is not None:
        params["agents"] = agents
    if limit is not None:
        params["limit"] = limit
    if params:
        _kwargs["params"] = params

    return _kwargs


def sync_detailed(
    *,
    agents: Any | None = None,
    limit: Any | None = None,
    client: AuthenticatedClient | Client,
) -> Response[dict[str, Any]]:
    kwargs = _get_kwargs(
        agents=agents,
        limit=limit,
        client=client,
    )
    response = client.get_httpx_client().request(**kwargs)
    return build_response(client=client, response=response)


def sync(
    *,
    agents: Any | None = None,
    limit: Any | None = None,
    client: AuthenticatedClient | Client,
) -> dict[str, Any] | None:
    return sync_detailed(
        agents=agents,
        limit=limit,
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    agents: Any | None = None,
    limit: Any | None = None,
    client: AuthenticatedClient | Client,
) -> Response[dict[str, Any]]:
    kwargs = _get_kwargs(
        agents=agents,
        limit=limit,
        client=client,
    )
    response = await client.get_async_httpx_client().request(**kwargs)
    return build_response(client=client, response=response)


async def asyncio(
    *,
    agents: Any | None = None,
    limit: Any | None = None,
    client: AuthenticatedClient | Client,
) -> dict[str, Any] | None:
    return (
        await asyncio_detailed(
        agents=agents,
        limit=limit,
        client=client,
        )
    ).parsed
