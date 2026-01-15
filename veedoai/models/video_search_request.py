from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.video_search_request_search_filter_type_0 import VideoSearchRequestSearchFilterType0
from ..models.video_search_request_search_operator_type_0 import VideoSearchRequestSearchOperatorType0
from ..types import UNSET, Unset

T = TypeVar("T", bound="VideoSearchRequest")


@_attrs_define
class VideoSearchRequest:
    """Request model for searching within a single video

    Attributes:
        query (str):
        search_filter (None | Unset | VideoSearchRequestSearchFilterType0):  Default:
            VideoSearchRequestSearchFilterType0.ALL.
        search_operator (None | Unset | VideoSearchRequestSearchOperatorType0):  Default:
            VideoSearchRequestSearchOperatorType0.AND.
    """

    query: str
    search_filter: None | Unset | VideoSearchRequestSearchFilterType0 = VideoSearchRequestSearchFilterType0.ALL
    search_operator: None | Unset | VideoSearchRequestSearchOperatorType0 = VideoSearchRequestSearchOperatorType0.AND
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        query = self.query

        search_filter: None | str | Unset
        if isinstance(self.search_filter, Unset):
            search_filter = UNSET
        elif isinstance(self.search_filter, VideoSearchRequestSearchFilterType0):
            search_filter = self.search_filter.value
        else:
            search_filter = self.search_filter

        search_operator: None | str | Unset
        if isinstance(self.search_operator, Unset):
            search_operator = UNSET
        elif isinstance(self.search_operator, VideoSearchRequestSearchOperatorType0):
            search_operator = self.search_operator.value
        else:
            search_operator = self.search_operator

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "query": query,
            }
        )
        if search_filter is not UNSET:
            field_dict["search_filter"] = search_filter
        if search_operator is not UNSET:
            field_dict["search_operator"] = search_operator

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        query = d.pop("query")

        def _parse_search_filter(data: object) -> None | Unset | VideoSearchRequestSearchFilterType0:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                search_filter_type_0 = VideoSearchRequestSearchFilterType0(data)

                return search_filter_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | VideoSearchRequestSearchFilterType0, data)

        search_filter = _parse_search_filter(d.pop("search_filter", UNSET))

        def _parse_search_operator(data: object) -> None | Unset | VideoSearchRequestSearchOperatorType0:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                search_operator_type_0 = VideoSearchRequestSearchOperatorType0(data)

                return search_operator_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | VideoSearchRequestSearchOperatorType0, data)

        search_operator = _parse_search_operator(d.pop("search_operator", UNSET))

        video_search_request = cls(
            query=query,
            search_filter=search_filter,
            search_operator=search_operator,
        )

        video_search_request.additional_properties = d
        return video_search_request

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
