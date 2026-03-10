from __future__ import annotations

from typing import Any
from urllib.parse import quote

from ...client import AuthenticatedClient, Client
from ...types import Response
from ._raw import build_response


def _get_kwargs(
    org_id: str,
    *,
    from_: Any | None = None,
    to: Any | None = None,
    q: Any | None = None,
    category: Any | None = None,
    action: Any | None = None,
    actor: Any | None = None,
    resource_type: Any | None = None,
    outcome: Any | None = None,
    source_service: Any | None = None,
    tags: Any | None = None,
    limit: Any | None = None,
    cursor: Any | None = None,
    client: AuthenticatedClient | Client,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/orgs/{org_id}/audit/events".format(
                    org_id=quote(str(org_id), safe=""),
                ),
    }

    params: dict[str, Any] = {}
    if from_ is not None:
        params["from"] = from_
    if to is not None:
        params["to"] = to
    if q is not None:
        params["q"] = q
    if category is not None:
        params["category"] = category
    if action is not None:
        params["action"] = action
    if actor is not None:
        params["actor"] = actor
    if resource_type is not None:
        params["resource_type"] = resource_type
    if outcome is not None:
        params["outcome"] = outcome
    if source_service is not None:
        params["source_service"] = source_service
    if tags is not None:
        params["tags"] = tags
    if limit is not None:
        params["limit"] = limit
    if cursor is not None:
        params["cursor"] = cursor
    if params:
        _kwargs["params"] = params

    return _kwargs


def sync_detailed(
    org_id: str,
    *,
    from_: Any | None = None,
    to: Any | None = None,
    q: Any | None = None,
    category: Any | None = None,
    action: Any | None = None,
    actor: Any | None = None,
    resource_type: Any | None = None,
    outcome: Any | None = None,
    source_service: Any | None = None,
    tags: Any | None = None,
    limit: Any | None = None,
    cursor: Any | None = None,
    client: AuthenticatedClient | Client,
) -> Response[dict[str, Any]]:
    kwargs = _get_kwargs(
        org_id=org_id,
        from_=from_,
        to=to,
        q=q,
        category=category,
        action=action,
        actor=actor,
        resource_type=resource_type,
        outcome=outcome,
        source_service=source_service,
        tags=tags,
        limit=limit,
        cursor=cursor,
        client=client,
    )
    response = client.get_httpx_client().request(**kwargs)
    return build_response(client=client, response=response)


def sync(
    org_id: str,
    *,
    from_: Any | None = None,
    to: Any | None = None,
    q: Any | None = None,
    category: Any | None = None,
    action: Any | None = None,
    actor: Any | None = None,
    resource_type: Any | None = None,
    outcome: Any | None = None,
    source_service: Any | None = None,
    tags: Any | None = None,
    limit: Any | None = None,
    cursor: Any | None = None,
    client: AuthenticatedClient | Client,
) -> dict[str, Any] | None:
    return sync_detailed(
        org_id=org_id,
        from_=from_,
        to=to,
        q=q,
        category=category,
        action=action,
        actor=actor,
        resource_type=resource_type,
        outcome=outcome,
        source_service=source_service,
        tags=tags,
        limit=limit,
        cursor=cursor,
        client=client,
    ).parsed


async def asyncio_detailed(
    org_id: str,
    *,
    from_: Any | None = None,
    to: Any | None = None,
    q: Any | None = None,
    category: Any | None = None,
    action: Any | None = None,
    actor: Any | None = None,
    resource_type: Any | None = None,
    outcome: Any | None = None,
    source_service: Any | None = None,
    tags: Any | None = None,
    limit: Any | None = None,
    cursor: Any | None = None,
    client: AuthenticatedClient | Client,
) -> Response[dict[str, Any]]:
    kwargs = _get_kwargs(
        org_id=org_id,
        from_=from_,
        to=to,
        q=q,
        category=category,
        action=action,
        actor=actor,
        resource_type=resource_type,
        outcome=outcome,
        source_service=source_service,
        tags=tags,
        limit=limit,
        cursor=cursor,
        client=client,
    )
    response = await client.get_async_httpx_client().request(**kwargs)
    return build_response(client=client, response=response)


async def asyncio(
    org_id: str,
    *,
    from_: Any | None = None,
    to: Any | None = None,
    q: Any | None = None,
    category: Any | None = None,
    action: Any | None = None,
    actor: Any | None = None,
    resource_type: Any | None = None,
    outcome: Any | None = None,
    source_service: Any | None = None,
    tags: Any | None = None,
    limit: Any | None = None,
    cursor: Any | None = None,
    client: AuthenticatedClient | Client,
) -> dict[str, Any] | None:
    return (
        await asyncio_detailed(
        org_id=org_id,
        from_=from_,
        to=to,
        q=q,
        category=category,
        action=action,
        actor=actor,
        resource_type=resource_type,
        outcome=outcome,
        source_service=source_service,
        tags=tags,
        limit=limit,
        cursor=cursor,
        client=client,
        )
    ).parsed
