from __future__ import annotations

from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...types import Response


def parse_json_dict(*, client: AuthenticatedClient | Client, response: httpx.Response) -> dict[str, Any] | None:
    if 200 <= response.status_code < 300:
        data = response.json()
        if isinstance(data, dict):
            return data
        return {"data": data}
    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    return None


def build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[dict[str, Any]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=parse_json_dict(client=client, response=response),
    )
