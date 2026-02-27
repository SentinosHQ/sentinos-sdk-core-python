from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.kernel_execute_allow_response import KernelExecuteAllowResponse
from ...models.kernel_execute_deny_response import KernelExecuteDenyResponse
from ...models.kernel_execute_escalate_response import KernelExecuteEscalateResponse
from ...models.kernel_execute_request import KernelExecuteRequest
from ...models.kernel_execute_shadow_response import KernelExecuteShadowResponse
from ...types import Response


def _get_kwargs(
    *,
    body: KernelExecuteRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/kernel/execute",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> (
    KernelExecuteAllowResponse
    | KernelExecuteDenyResponse
    | KernelExecuteEscalateResponse
    | KernelExecuteShadowResponse
    | None
):
    if response.status_code == 200:

        def _parse_response_200(
            data: object,
        ) -> (
            KernelExecuteAllowResponse
            | KernelExecuteDenyResponse
            | KernelExecuteEscalateResponse
            | KernelExecuteShadowResponse
        ):
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_kernel_execute_response_type_0 = KernelExecuteAllowResponse.from_dict(data)

                return componentsschemas_kernel_execute_response_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_kernel_execute_response_type_1 = KernelExecuteDenyResponse.from_dict(data)

                return componentsschemas_kernel_execute_response_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_kernel_execute_response_type_2 = KernelExecuteEscalateResponse.from_dict(data)

                return componentsschemas_kernel_execute_response_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            componentsschemas_kernel_execute_response_type_3 = KernelExecuteShadowResponse.from_dict(data)

            return componentsschemas_kernel_execute_response_type_3

        response_200 = _parse_response_200(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[
    KernelExecuteAllowResponse | KernelExecuteDenyResponse | KernelExecuteEscalateResponse | KernelExecuteShadowResponse
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: KernelExecuteRequest,
) -> Response[
    KernelExecuteAllowResponse | KernelExecuteDenyResponse | KernelExecuteEscalateResponse | KernelExecuteShadowResponse
]:
    """Execute an agent tool call through the Kernel

    Args:
        body (KernelExecuteRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[KernelExecuteAllowResponse | KernelExecuteDenyResponse | KernelExecuteEscalateResponse | KernelExecuteShadowResponse]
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
    body: KernelExecuteRequest,
) -> (
    KernelExecuteAllowResponse
    | KernelExecuteDenyResponse
    | KernelExecuteEscalateResponse
    | KernelExecuteShadowResponse
    | None
):
    """Execute an agent tool call through the Kernel

    Args:
        body (KernelExecuteRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        KernelExecuteAllowResponse | KernelExecuteDenyResponse | KernelExecuteEscalateResponse | KernelExecuteShadowResponse
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: KernelExecuteRequest,
) -> Response[
    KernelExecuteAllowResponse | KernelExecuteDenyResponse | KernelExecuteEscalateResponse | KernelExecuteShadowResponse
]:
    """Execute an agent tool call through the Kernel

    Args:
        body (KernelExecuteRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[KernelExecuteAllowResponse | KernelExecuteDenyResponse | KernelExecuteEscalateResponse | KernelExecuteShadowResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: KernelExecuteRequest,
) -> (
    KernelExecuteAllowResponse
    | KernelExecuteDenyResponse
    | KernelExecuteEscalateResponse
    | KernelExecuteShadowResponse
    | None
):
    """Execute an agent tool call through the Kernel

    Args:
        body (KernelExecuteRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        KernelExecuteAllowResponse | KernelExecuteDenyResponse | KernelExecuteEscalateResponse | KernelExecuteShadowResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
