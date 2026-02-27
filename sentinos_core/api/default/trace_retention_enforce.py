from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.trace_retention_enforce_body import TraceRetentionEnforceBody
from ...models.trace_retention_enforcement_result import TraceRetentionEnforcementResult
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: TraceRetentionEnforceBody | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/trace/retention/enforce",
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> TraceRetentionEnforcementResult | None:
    if response.status_code == 200:
        response_200 = TraceRetentionEnforcementResult.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[TraceRetentionEnforcementResult]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: TraceRetentionEnforceBody | Unset = UNSET,
) -> Response[TraceRetentionEnforcementResult]:
    """Run retention enforcement (dry-run or apply)

    Args:
        body (TraceRetentionEnforceBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[TraceRetentionEnforcementResult]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: TraceRetentionEnforceBody | Unset = UNSET,
) -> TraceRetentionEnforcementResult | None:
    """Run retention enforcement (dry-run or apply)

    Args:
        body (TraceRetentionEnforceBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        TraceRetentionEnforcementResult
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: TraceRetentionEnforceBody | Unset = UNSET,
) -> Response[TraceRetentionEnforcementResult]:
    """Run retention enforcement (dry-run or apply)

    Args:
        body (TraceRetentionEnforceBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[TraceRetentionEnforcementResult]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: TraceRetentionEnforceBody | Unset = UNSET,
) -> TraceRetentionEnforcementResult | None:
    """Run retention enforcement (dry-run or apply)

    Args:
        body (TraceRetentionEnforceBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        TraceRetentionEnforcementResult
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
