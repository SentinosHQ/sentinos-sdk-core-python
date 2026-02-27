from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.a2a_handoff_receipt import A2AHandoffReceipt
from ...types import Response


def _get_kwargs(
    handoff_id: str,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/a2a/handoffs/{handoff_id}/receipt".format(
            handoff_id=quote(str(handoff_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> A2AHandoffReceipt | None:
    if response.status_code == 200:
        response_200 = A2AHandoffReceipt.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[A2AHandoffReceipt]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    handoff_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[A2AHandoffReceipt]:
    """Fetch signed receipt for an A2A handoff

    Args:
        handoff_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[A2AHandoffReceipt]
    """

    kwargs = _get_kwargs(
        handoff_id=handoff_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    handoff_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> A2AHandoffReceipt | None:
    """Fetch signed receipt for an A2A handoff

    Args:
        handoff_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        A2AHandoffReceipt
    """

    return sync_detailed(
        handoff_id=handoff_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    handoff_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[A2AHandoffReceipt]:
    """Fetch signed receipt for an A2A handoff

    Args:
        handoff_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[A2AHandoffReceipt]
    """

    kwargs = _get_kwargs(
        handoff_id=handoff_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    handoff_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> A2AHandoffReceipt | None:
    """Fetch signed receipt for an A2A handoff

    Args:
        handoff_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        A2AHandoffReceipt
    """

    return (
        await asyncio_detailed(
            handoff_id=handoff_id,
            client=client,
        )
    ).parsed
