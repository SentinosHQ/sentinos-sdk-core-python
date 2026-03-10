from __future__ import annotations

from typing import Any
from urllib.parse import quote

from ...client import AuthenticatedClient, Client
from ...types import Response
from ._raw import build_response


def _get_kwargs(
    org_id: str,
    *,
    limit: Any | None = None,
    client: AuthenticatedClient | Client,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/orgs/{org_id}/audit/notable-events".format(
                    org_id=quote(str(org_id), safe=""),
                ),
    }

    params: dict[str, Any] = {}
    if limit is not None:
        params["limit"] = limit
    if params:
        _kwargs["params"] = params

    return _kwargs


def sync_detailed(
    org_id: str,
    *,
    limit: Any | None = None,
    client: AuthenticatedClient | Client,
) -> Response[dict[str, Any]]:
    kwargs = _get_kwargs(
        org_id=org_id,
        limit=limit,
        client=client,
    )
    response = client.get_httpx_client().request(**kwargs)
    return build_response(client=client, response=response)


def sync(
    org_id: str,
    *,
    limit: Any | None = None,
    client: AuthenticatedClient | Client,
) -> dict[str, Any] | None:
    return sync_detailed(
        org_id=org_id,
        limit=limit,
        client=client,
    ).parsed


async def asyncio_detailed(
    org_id: str,
    *,
    limit: Any | None = None,
    client: AuthenticatedClient | Client,
) -> Response[dict[str, Any]]:
    kwargs = _get_kwargs(
        org_id=org_id,
        limit=limit,
        client=client,
    )
    response = await client.get_async_httpx_client().request(**kwargs)
    return build_response(client=client, response=response)


async def asyncio(
    org_id: str,
    *,
    limit: Any | None = None,
    client: AuthenticatedClient | Client,
) -> dict[str, Any] | None:
    return (
        await asyncio_detailed(
        org_id=org_id,
        limit=limit,
        client=client,
        )
    ).parsed
