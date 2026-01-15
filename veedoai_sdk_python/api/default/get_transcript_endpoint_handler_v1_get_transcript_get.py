from http import HTTPStatus
from typing import Any, cast

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_transcript_endpoint_handler_v1_get_transcript_get_return_value import (
    GetTranscriptEndpointHandlerV1GetTranscriptGetReturnValue,
)
from ...models.http_validation_error import HTTPValidationError
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    return_value: GetTranscriptEndpointHandlerV1GetTranscriptGetReturnValue
    | Unset = GetTranscriptEndpointHandlerV1GetTranscriptGetReturnValue.VTT,
    video_id: str,
    x_api_key: None | str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_api_key, Unset):
        headers["X-API-KEY"] = x_api_key

    params: dict[str, Any] = {}

    json_return_value: str | Unset = UNSET
    if not isinstance(return_value, Unset):
        json_return_value = return_value.value

    params["return_value"] = json_return_value

    params["video_id"] = video_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/get-transcript",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> HTTPValidationError | str | None:
    if response.status_code == 200:
        response_200 = cast(str, response.json())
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
) -> Response[HTTPValidationError | str]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    return_value: GetTranscriptEndpointHandlerV1GetTranscriptGetReturnValue
    | Unset = GetTranscriptEndpointHandlerV1GetTranscriptGetReturnValue.VTT,
    video_id: str,
    x_api_key: None | str | Unset = UNSET,
) -> Response[HTTPValidationError | str]:
    """Get Transcript Endpoint Handler

     Get Video Transcript

    Args:
        return_value (GetTranscriptEndpointHandlerV1GetTranscriptGetReturnValue | Unset):
            Default: GetTranscriptEndpointHandlerV1GetTranscriptGetReturnValue.VTT.
        video_id (str):
        x_api_key (None | str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | str]
    """

    kwargs = _get_kwargs(
        return_value=return_value,
        video_id=video_id,
        x_api_key=x_api_key,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    return_value: GetTranscriptEndpointHandlerV1GetTranscriptGetReturnValue
    | Unset = GetTranscriptEndpointHandlerV1GetTranscriptGetReturnValue.VTT,
    video_id: str,
    x_api_key: None | str | Unset = UNSET,
) -> HTTPValidationError | str | None:
    """Get Transcript Endpoint Handler

     Get Video Transcript

    Args:
        return_value (GetTranscriptEndpointHandlerV1GetTranscriptGetReturnValue | Unset):
            Default: GetTranscriptEndpointHandlerV1GetTranscriptGetReturnValue.VTT.
        video_id (str):
        x_api_key (None | str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | str
    """

    return sync_detailed(
        client=client,
        return_value=return_value,
        video_id=video_id,
        x_api_key=x_api_key,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    return_value: GetTranscriptEndpointHandlerV1GetTranscriptGetReturnValue
    | Unset = GetTranscriptEndpointHandlerV1GetTranscriptGetReturnValue.VTT,
    video_id: str,
    x_api_key: None | str | Unset = UNSET,
) -> Response[HTTPValidationError | str]:
    """Get Transcript Endpoint Handler

     Get Video Transcript

    Args:
        return_value (GetTranscriptEndpointHandlerV1GetTranscriptGetReturnValue | Unset):
            Default: GetTranscriptEndpointHandlerV1GetTranscriptGetReturnValue.VTT.
        video_id (str):
        x_api_key (None | str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | str]
    """

    kwargs = _get_kwargs(
        return_value=return_value,
        video_id=video_id,
        x_api_key=x_api_key,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    return_value: GetTranscriptEndpointHandlerV1GetTranscriptGetReturnValue
    | Unset = GetTranscriptEndpointHandlerV1GetTranscriptGetReturnValue.VTT,
    video_id: str,
    x_api_key: None | str | Unset = UNSET,
) -> HTTPValidationError | str | None:
    """Get Transcript Endpoint Handler

     Get Video Transcript

    Args:
        return_value (GetTranscriptEndpointHandlerV1GetTranscriptGetReturnValue | Unset):
            Default: GetTranscriptEndpointHandlerV1GetTranscriptGetReturnValue.VTT.
        video_id (str):
        x_api_key (None | str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | str
    """

    return (
        await asyncio_detailed(
            client=client,
            return_value=return_value,
            video_id=video_id,
            x_api_key=x_api_key,
        )
    ).parsed
