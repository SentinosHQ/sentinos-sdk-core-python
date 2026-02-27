from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.controlplane_list_team_memberships_response_200 import ControlplaneListTeamMembershipsResponse200
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    team_id: UUID,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/orgs/{org_id}/teams/{team_id}/memberships".format(
            org_id=quote(str(org_id), safe=""),
            team_id=quote(str(team_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ControlplaneListTeamMembershipsResponse200 | None:
    if response.status_code == 200:
        response_200 = ControlplaneListTeamMembershipsResponse200.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ControlplaneListTeamMembershipsResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org_id: UUID,
    team_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Response[ControlplaneListTeamMembershipsResponse200]:
    """List team memberships

    Args:
        org_id (UUID):
        team_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ControlplaneListTeamMembershipsResponse200]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        team_id=team_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: UUID,
    team_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> ControlplaneListTeamMembershipsResponse200 | None:
    """List team memberships

    Args:
        org_id (UUID):
        team_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ControlplaneListTeamMembershipsResponse200
    """

    return sync_detailed(
        org_id=org_id,
        team_id=team_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    team_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Response[ControlplaneListTeamMembershipsResponse200]:
    """List team memberships

    Args:
        org_id (UUID):
        team_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ControlplaneListTeamMembershipsResponse200]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        team_id=team_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    team_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> ControlplaneListTeamMembershipsResponse200 | None:
    """List team memberships

    Args:
        org_id (UUID):
        team_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ControlplaneListTeamMembershipsResponse200
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            team_id=team_id,
            client=client,
        )
    ).parsed
