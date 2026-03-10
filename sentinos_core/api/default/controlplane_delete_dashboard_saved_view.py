from __future__ import annotations

from typing import Any
from urllib.parse import quote

from ...client import AuthenticatedClient, Client
from ...types import Response
from ._raw import build_response


def _get_kwargs(
    org_id: str,
    dashboard_id: str,
    view_id: str,
    client: AuthenticatedClient | Client,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/v1/orgs/{org_id}/dashboards/{dashboard_id}/saved-views/{view_id}".format(
                    org_id=quote(str(org_id), safe=""),
                    dashboard_id=quote(str(dashboard_id), safe=""),
                    view_id=quote(str(view_id), safe=""),
                ),
    }

    return _kwargs


def sync_detailed(
    org_id: str,
    dashboard_id: str,
    view_id: str,
    client: AuthenticatedClient | Client,
) -> Response[dict[str, Any]]:
    kwargs = _get_kwargs(
        org_id=org_id,
        dashboard_id=dashboard_id,
        view_id=view_id,
        client=client,
    )
    response = client.get_httpx_client().request(**kwargs)
    return build_response(client=client, response=response)


def sync(
    org_id: str,
    dashboard_id: str,
    view_id: str,
    client: AuthenticatedClient | Client,
) -> dict[str, Any] | None:
    return sync_detailed(
        org_id=org_id,
        dashboard_id=dashboard_id,
        view_id=view_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    org_id: str,
    dashboard_id: str,
    view_id: str,
    client: AuthenticatedClient | Client,
) -> Response[dict[str, Any]]:
    kwargs = _get_kwargs(
        org_id=org_id,
        dashboard_id=dashboard_id,
        view_id=view_id,
        client=client,
    )
    response = await client.get_async_httpx_client().request(**kwargs)
    return build_response(client=client, response=response)


async def asyncio(
    org_id: str,
    dashboard_id: str,
    view_id: str,
    client: AuthenticatedClient | Client,
) -> dict[str, Any] | None:
    return (
        await asyncio_detailed(
        org_id=org_id,
        dashboard_id=dashboard_id,
        view_id=view_id,
        client=client,
        )
    ).parsed
