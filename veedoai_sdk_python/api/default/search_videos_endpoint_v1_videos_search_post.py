from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.http_validation_error import HTTPValidationError
from ...models.video_search_result import VideoSearchResult
from ...models.videos_search_request import VideosSearchRequest
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: VideosSearchRequest,
    x_api_key: None | str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_api_key, Unset):
        headers["X-API-KEY"] = x_api_key

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/videos/search",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> HTTPValidationError | list[VideoSearchResult] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = VideoSearchResult.from_dict(response_200_item_data)

            response_200.append(response_200_item)

        return response_200

    if response.status_code == 422:
        response_422 = HTTPValidationError.from_dict(response.json())

        return response_422

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[HTTPValidationError | list[VideoSearchResult]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: VideosSearchRequest,
    x_api_key: None | str | Unset = UNSET,
) -> Response[HTTPValidationError | list[VideoSearchResult]]:
    """Search Videos Endpoint

     Search across all videos belonging to a user.

    Args:
        x_api_key (None | str | Unset):
        body (VideosSearchRequest): Request model for searching across all user videos

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | list[VideoSearchResult]]
    """

    kwargs = _get_kwargs(
        body=body,
        x_api_key=x_api_key,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    body: VideosSearchRequest,
    x_api_key: None | str | Unset = UNSET,
) -> HTTPValidationError | list[VideoSearchResult] | None:
    """Search Videos Endpoint

     Search across all videos belonging to a user.

    Args:
        x_api_key (None | str | Unset):
        body (VideosSearchRequest): Request model for searching across all user videos

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | list[VideoSearchResult]
    """

    return sync_detailed(
        client=client,
        body=body,
        x_api_key=x_api_key,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: VideosSearchRequest,
    x_api_key: None | str | Unset = UNSET,
) -> Response[HTTPValidationError | list[VideoSearchResult]]:
    """Search Videos Endpoint

     Search across all videos belonging to a user.

    Args:
        x_api_key (None | str | Unset):
        body (VideosSearchRequest): Request model for searching across all user videos

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | list[VideoSearchResult]]
    """

    kwargs = _get_kwargs(
        body=body,
        x_api_key=x_api_key,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: VideosSearchRequest,
    x_api_key: None | str | Unset = UNSET,
) -> HTTPValidationError | list[VideoSearchResult] | None:
    """Search Videos Endpoint

     Search across all videos belonging to a user.

    Args:
        x_api_key (None | str | Unset):
        body (VideosSearchRequest): Request model for searching across all user videos

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | list[VideoSearchResult]
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            x_api_key=x_api_key,
        )
    ).parsed
