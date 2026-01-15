from http import HTTPStatus
from typing import Any, cast

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.atlas_explorer_flashcard_model import AtlasExplorerFlashcardModel
from ...models.http_validation_error import HTTPValidationError
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    video_id: str,
    x_api_key: None | str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_api_key, Unset):
        headers["X-API-KEY"] = x_api_key

    params: dict[str, Any] = {}

    params["video_id"] = video_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/get-flashcards",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> HTTPValidationError | list[AtlasExplorerFlashcardModel] | str | None:
    if response.status_code == 200:

        def _parse_response_200(data: object) -> list[AtlasExplorerFlashcardModel] | str:
            try:
                if not isinstance(data, list):
                    raise TypeError()
                response_200_type_0 = []
                _response_200_type_0 = data
                for response_200_type_0_item_data in _response_200_type_0:
                    response_200_type_0_item = AtlasExplorerFlashcardModel.from_dict(response_200_type_0_item_data)

                    response_200_type_0.append(response_200_type_0_item)

                return response_200_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[AtlasExplorerFlashcardModel] | str, data)

        response_200 = _parse_response_200(response.json())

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
) -> Response[HTTPValidationError | list[AtlasExplorerFlashcardModel] | str]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    video_id: str,
    x_api_key: None | str | Unset = UNSET,
) -> Response[HTTPValidationError | list[AtlasExplorerFlashcardModel] | str]:
    """Get Flashcards Endpoint Handler

     Get Atlas Video Flashcards

    Args:
        video_id (str):
        x_api_key (None | str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | list[AtlasExplorerFlashcardModel] | str]
    """

    kwargs = _get_kwargs(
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
    video_id: str,
    x_api_key: None | str | Unset = UNSET,
) -> HTTPValidationError | list[AtlasExplorerFlashcardModel] | str | None:
    """Get Flashcards Endpoint Handler

     Get Atlas Video Flashcards

    Args:
        video_id (str):
        x_api_key (None | str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | list[AtlasExplorerFlashcardModel] | str
    """

    return sync_detailed(
        client=client,
        video_id=video_id,
        x_api_key=x_api_key,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    video_id: str,
    x_api_key: None | str | Unset = UNSET,
) -> Response[HTTPValidationError | list[AtlasExplorerFlashcardModel] | str]:
    """Get Flashcards Endpoint Handler

     Get Atlas Video Flashcards

    Args:
        video_id (str):
        x_api_key (None | str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | list[AtlasExplorerFlashcardModel] | str]
    """

    kwargs = _get_kwargs(
        video_id=video_id,
        x_api_key=x_api_key,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    video_id: str,
    x_api_key: None | str | Unset = UNSET,
) -> HTTPValidationError | list[AtlasExplorerFlashcardModel] | str | None:
    """Get Flashcards Endpoint Handler

     Get Atlas Video Flashcards

    Args:
        video_id (str):
        x_api_key (None | str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | list[AtlasExplorerFlashcardModel] | str
    """

    return (
        await asyncio_detailed(
            client=client,
            video_id=video_id,
            x_api_key=x_api_key,
        )
    ).parsed
