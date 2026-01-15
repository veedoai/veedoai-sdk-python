from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.single_video_search_result_payload import SingleVideoSearchResultPayload


T = TypeVar("T", bound="SingleVideoSearchResult")


@_attrs_define
class SingleVideoSearchResult:
    """Single video search result for searching within a video

    Attributes:
        id (str):
        video_id (str):
        text (str):
        start (float):
        end (float):
        duration (float):
        payload (SingleVideoSearchResultPayload):
    """

    id: str
    video_id: str
    text: str
    start: float
    end: float
    duration: float
    payload: SingleVideoSearchResultPayload
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        video_id = self.video_id

        text = self.text

        start = self.start

        end = self.end

        duration = self.duration

        payload = self.payload.to_dict()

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

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.single_video_search_result_payload import SingleVideoSearchResultPayload

        d = dict(src_dict)
        id = d.pop("id")

        video_id = d.pop("videoId")

        text = d.pop("text")

        start = d.pop("start")

        end = d.pop("end")

        duration = d.pop("duration")

        payload = SingleVideoSearchResultPayload.from_dict(d.pop("payload"))

        single_video_search_result = cls(
            id=id,
            video_id=video_id,
            text=text,
            start=start,
            end=end,
            duration=duration,
            payload=payload,
        )

        single_video_search_result.additional_properties = d
        return single_video_search_result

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
