from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.video_search_result_payload import VideoSearchResultPayload


T = TypeVar("T", bound="VideoSearchResult")


@_attrs_define
class VideoSearchResult:
    """Single video search result

    Attributes:
        id (str):
        video_id (str):
        text (str):
        start (float):
        end (float):
        duration (float):
        payload (VideoSearchResultPayload):
        src (None | str | Unset):
    """

    id: str
    video_id: str
    text: str
    start: float
    end: float
    duration: float
    payload: VideoSearchResultPayload
    src: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        video_id = self.video_id

        text = self.text

        start = self.start

        end = self.end

        duration = self.duration

        payload = self.payload.to_dict()

        src: None | str | Unset
        if isinstance(self.src, Unset):
            src = UNSET
        else:
            src = self.src

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "videoId": video_id,
                "text": text,
                "start": start,
                "end": end,
                "duration": duration,
                "payload": payload,
            }
        )
        if src is not UNSET:
            field_dict["src"] = src

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.video_search_result_payload import VideoSearchResultPayload

        d = dict(src_dict)
        id = d.pop("id")

        video_id = d.pop("videoId")

        text = d.pop("text")

        start = d.pop("start")

        end = d.pop("end")

        duration = d.pop("duration")

        payload = VideoSearchResultPayload.from_dict(d.pop("payload"))

        def _parse_src(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        src = _parse_src(d.pop("src", UNSET))

        video_search_result = cls(
            id=id,
            video_id=video_id,
            text=text,
            start=start,
            end=end,
            duration=duration,
            payload=payload,
            src=src,
        )

        video_search_result.additional_properties = d
        return video_search_result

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
