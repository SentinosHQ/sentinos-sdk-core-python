from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.auth_n_mapping_patch_request import AuthNMappingPatchRequest
from ...models.auth_n_mapping_record import AuthNMappingRecord
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    mapping_id: UUID,
    *,
    body: AuthNMappingPatchRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/v1/orgs/{org_id}/authn-mappings/{mapping_id}".format(
            org_id=quote(str(org_id), safe=""),
            mapping_id=quote(str(mapping_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> AuthNMappingRecord | None:
    if response.status_code == 200:
        response_200 = AuthNMappingRecord.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[AuthNMappingRecord]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org_id: UUID,
    mapping_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: AuthNMappingPatchRequest,
) -> Response[AuthNMappingRecord]:
    """Update federated authn mapping

    Args:
        org_id (UUID):
        mapping_id (UUID):
        body (AuthNMappingPatchRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AuthNMappingRecord]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        mapping_id=mapping_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: UUID,
    mapping_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: AuthNMappingPatchRequest,
) -> AuthNMappingRecord | None:
    """Update federated authn mapping

    Args:
        org_id (UUID):
        mapping_id (UUID):
        body (AuthNMappingPatchRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AuthNMappingRecord
    """

    return sync_detailed(
        org_id=org_id,
        mapping_id=mapping_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    mapping_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: AuthNMappingPatchRequest,
) -> Response[AuthNMappingRecord]:
    """Update federated authn mapping

    Args:
        org_id (UUID):
        mapping_id (UUID):
        body (AuthNMappingPatchRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AuthNMappingRecord]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        mapping_id=mapping_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    mapping_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: AuthNMappingPatchRequest,
) -> AuthNMappingRecord | None:
    """Update federated authn mapping

    Args:
        org_id (UUID):
        mapping_id (UUID):
        body (AuthNMappingPatchRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AuthNMappingRecord
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            mapping_id=mapping_id,
            client=client,
            body=body,
        )
    ).parsed
