from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.controlplane_get_role_permissions_response_200 import ControlplaneGetRolePermissionsResponse200
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    role_id: UUID,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/orgs/{org_id}/roles/{role_id}/permissions".format(
            org_id=quote(str(org_id), safe=""),
            role_id=quote(str(role_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ControlplaneGetRolePermissionsResponse200 | None:
    if response.status_code == 200:
        response_200 = ControlplaneGetRolePermissionsResponse200.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ControlplaneGetRolePermissionsResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org_id: UUID,
    role_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Response[ControlplaneGetRolePermissionsResponse200]:
    """Get role permissions

    Args:
        org_id (UUID):
        role_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ControlplaneGetRolePermissionsResponse200]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        role_id=role_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: UUID,
    role_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> ControlplaneGetRolePermissionsResponse200 | None:
    """Get role permissions

    Args:
        org_id (UUID):
        role_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ControlplaneGetRolePermissionsResponse200
    """

    return sync_detailed(
        org_id=org_id,
        role_id=role_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    role_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Response[ControlplaneGetRolePermissionsResponse200]:
    """Get role permissions

    Args:
        org_id (UUID):
        role_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ControlplaneGetRolePermissionsResponse200]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        role_id=role_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    role_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> ControlplaneGetRolePermissionsResponse200 | None:
    """Get role permissions

    Args:
        org_id (UUID):
        role_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ControlplaneGetRolePermissionsResponse200
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            role_id=role_id,
            client=client,
        )
    ).parsed
