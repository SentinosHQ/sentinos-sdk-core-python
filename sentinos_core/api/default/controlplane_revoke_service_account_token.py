from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.ok_response import OkResponse
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    service_account_id: UUID,
    token_id: UUID,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/orgs/{org_id}/service-accounts/{service_account_id}/tokens/{token_id}/revoke".format(
            org_id=quote(str(org_id), safe=""),
            service_account_id=quote(str(service_account_id), safe=""),
            token_id=quote(str(token_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> OkResponse | None:
    if response.status_code == 200:
        response_200 = OkResponse.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[OkResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org_id: UUID,
    service_account_id: UUID,
    token_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Response[OkResponse]:
    """Revoke service account token

    Args:
        org_id (UUID):
        service_account_id (UUID):
        token_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[OkResponse]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        service_account_id=service_account_id,
        token_id=token_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: UUID,
    service_account_id: UUID,
    token_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> OkResponse | None:
    """Revoke service account token

    Args:
        org_id (UUID):
        service_account_id (UUID):
        token_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        OkResponse
    """

    return sync_detailed(
        org_id=org_id,
        service_account_id=service_account_id,
        token_id=token_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    service_account_id: UUID,
    token_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Response[OkResponse]:
    """Revoke service account token

    Args:
        org_id (UUID):
        service_account_id (UUID):
        token_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[OkResponse]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        service_account_id=service_account_id,
        token_id=token_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    service_account_id: UUID,
    token_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> OkResponse | None:
    """Revoke service account token

    Args:
        org_id (UUID):
        service_account_id (UUID):
        token_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        OkResponse
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            service_account_id=service_account_id,
            token_id=token_id,
            client=client,
        )
    ).parsed
