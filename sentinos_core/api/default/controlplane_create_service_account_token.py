from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.controlplane_create_service_account_token_body import ControlplaneCreateServiceAccountTokenBody
from ...models.service_account_token_issue_response import ServiceAccountTokenIssueResponse
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    service_account_id: UUID,
    *,
    body: ControlplaneCreateServiceAccountTokenBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/orgs/{org_id}/service-accounts/{service_account_id}/tokens".format(
            org_id=quote(str(org_id), safe=""),
            service_account_id=quote(str(service_account_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ServiceAccountTokenIssueResponse | None:
    if response.status_code == 200:
        response_200 = ServiceAccountTokenIssueResponse.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ServiceAccountTokenIssueResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org_id: UUID,
    service_account_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: ControlplaneCreateServiceAccountTokenBody,
) -> Response[ServiceAccountTokenIssueResponse]:
    """Issue service account token

    Args:
        org_id (UUID):
        service_account_id (UUID):
        body (ControlplaneCreateServiceAccountTokenBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ServiceAccountTokenIssueResponse]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        service_account_id=service_account_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: UUID,
    service_account_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: ControlplaneCreateServiceAccountTokenBody,
) -> ServiceAccountTokenIssueResponse | None:
    """Issue service account token

    Args:
        org_id (UUID):
        service_account_id (UUID):
        body (ControlplaneCreateServiceAccountTokenBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ServiceAccountTokenIssueResponse
    """

    return sync_detailed(
        org_id=org_id,
        service_account_id=service_account_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    service_account_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: ControlplaneCreateServiceAccountTokenBody,
) -> Response[ServiceAccountTokenIssueResponse]:
    """Issue service account token

    Args:
        org_id (UUID):
        service_account_id (UUID):
        body (ControlplaneCreateServiceAccountTokenBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ServiceAccountTokenIssueResponse]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        service_account_id=service_account_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    service_account_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: ControlplaneCreateServiceAccountTokenBody,
) -> ServiceAccountTokenIssueResponse | None:
    """Issue service account token

    Args:
        org_id (UUID):
        service_account_id (UUID):
        body (ControlplaneCreateServiceAccountTokenBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ServiceAccountTokenIssueResponse
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            service_account_id=service_account_id,
            client=client,
            body=body,
        )
    ).parsed
