from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.marketplace_install_pack_body import MarketplaceInstallPackBody
from ...models.marketplace_install_pack_response_200 import MarketplaceInstallPackResponse200
from ...types import Response


def _get_kwargs(
    pack_id: str,
    *,
    body: MarketplaceInstallPackBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/marketplace/packs/{pack_id}/install".format(
            pack_id=quote(str(pack_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> MarketplaceInstallPackResponse200 | None:
    if response.status_code == 200:
        response_200 = MarketplaceInstallPackResponse200.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[MarketplaceInstallPackResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    pack_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: MarketplaceInstallPackBody,
) -> Response[MarketplaceInstallPackResponse200]:
    """Install a pack into a tenant (simulate + promote)

    Args:
        pack_id (str):
        body (MarketplaceInstallPackBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[MarketplaceInstallPackResponse200]
    """

    kwargs = _get_kwargs(
        pack_id=pack_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    pack_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: MarketplaceInstallPackBody,
) -> MarketplaceInstallPackResponse200 | None:
    """Install a pack into a tenant (simulate + promote)

    Args:
        pack_id (str):
        body (MarketplaceInstallPackBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        MarketplaceInstallPackResponse200
    """

    return sync_detailed(
        pack_id=pack_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    pack_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: MarketplaceInstallPackBody,
) -> Response[MarketplaceInstallPackResponse200]:
    """Install a pack into a tenant (simulate + promote)

    Args:
        pack_id (str):
        body (MarketplaceInstallPackBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[MarketplaceInstallPackResponse200]
    """

    kwargs = _get_kwargs(
        pack_id=pack_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    pack_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: MarketplaceInstallPackBody,
) -> MarketplaceInstallPackResponse200 | None:
    """Install a pack into a tenant (simulate + promote)

    Args:
        pack_id (str):
        body (MarketplaceInstallPackBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        MarketplaceInstallPackResponse200
    """

    return (
        await asyncio_detailed(
            pack_id=pack_id,
            client=client,
            body=body,
        )
    ).parsed
