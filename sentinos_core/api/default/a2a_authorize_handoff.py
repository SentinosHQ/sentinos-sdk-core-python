from __future__ import annotations

from typing import Any

from ...client import AuthenticatedClient, Client
from ...types import Response
from ._raw import build_response


def _get_kwargs(
    *,
    client: AuthenticatedClient | Client,
    body: dict[str, Any],
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/a2a/handoffs/authorize",
    }

    _kwargs["json"] = body
    _kwargs["headers"] = {"Content-Type": "application/json"}

    return _kwargs


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: dict[str, Any],
) -> Response[dict[str, Any]]:
    kwargs = _get_kwargs(
        client=client,
        body=body,
    )
    response = client.get_httpx_client().request(**kwargs)
    return build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: dict[str, Any],
) -> dict[str, Any] | None:
    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: dict[str, Any],
) -> Response[dict[str, Any]]:
    kwargs = _get_kwargs(
        client=client,
        body=body,
    )
    response = await client.get_async_httpx_client().request(**kwargs)
    return build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: dict[str, Any],
) -> dict[str, Any] | None:
    return (
        await asyncio_detailed(
        client=client,
        body=body,
        )
    ).parsed
