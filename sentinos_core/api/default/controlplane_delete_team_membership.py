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
    team_id: UUID,
    team_membership_id: UUID,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/v1/orgs/{org_id}/teams/{team_id}/memberships/{team_membership_id}".format(
            org_id=quote(str(org_id), safe=""),
            team_id=quote(str(team_id), safe=""),
            team_membership_id=quote(str(team_membership_id), safe=""),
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
    team_id: UUID,
    team_membership_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Response[OkResponse]:
    """Remove team membership

    Args:
        org_id (UUID):
        team_id (UUID):
        team_membership_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[OkResponse]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        team_id=team_id,
        team_membership_id=team_membership_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: UUID,
    team_id: UUID,
    team_membership_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> OkResponse | None:
    """Remove team membership

    Args:
        org_id (UUID):
        team_id (UUID):
        team_membership_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        OkResponse
    """

    return sync_detailed(
        org_id=org_id,
        team_id=team_id,
        team_membership_id=team_membership_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    team_id: UUID,
    team_membership_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Response[OkResponse]:
    """Remove team membership

    Args:
        org_id (UUID):
        team_id (UUID):
        team_membership_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[OkResponse]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        team_id=team_id,
        team_membership_id=team_membership_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    team_id: UUID,
    team_membership_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> OkResponse | None:
    """Remove team membership

    Args:
        org_id (UUID):
        team_id (UUID):
        team_membership_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        OkResponse
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            team_id=team_id,
            team_membership_id=team_membership_id,
            client=client,
        )
    ).parsed
