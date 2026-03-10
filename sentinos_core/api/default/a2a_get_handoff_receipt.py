from __future__ import annotations

from typing import Any
from urllib.parse import quote

from ...client import AuthenticatedClient, Client
from ...types import Response
from ._raw import build_response


def _get_kwargs(
    handoff_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/a2a/handoffs/{handoff_id}/receipt".format(
            handoff_id=quote(str(handoff_id), safe=""),
        ),
    }

    return _kwargs


def sync_detailed(
    handoff_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[dict[str, Any]]:
    kwargs = _get_kwargs(
        handoff_id=handoff_id,
        client=client,
    )
    response = client.get_httpx_client().request(**kwargs)
    return build_response(client=client, response=response)


def sync(
    handoff_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> dict[str, Any] | None:
    return sync_detailed(
        handoff_id=handoff_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    handoff_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[dict[str, Any]]:
    kwargs = _get_kwargs(
        handoff_id=handoff_id,
        client=client,
    )
    response = await client.get_async_httpx_client().request(**kwargs)
    return build_response(client=client, response=response)


async def asyncio(
    handoff_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> dict[str, Any] | None:
    return (
        await asyncio_detailed(
        handoff_id=handoff_id,
        client=client,
        )
    ).parsed
