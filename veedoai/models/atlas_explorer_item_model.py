from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.meta_model import MetaModel
    from ..models.video_attr_analysis_model import VideoAttrAnalysisModel


T = TypeVar("T", bound="AtlasExplorerItemModel")


@_attrs_define
class AtlasExplorerItemModel:
    """
    Attributes:
        id (str):
        start (float):
        end (float):
        summary (str):
        video_analysis (list[VideoAttrAnalysisModel]):
        meta (MetaModel):
        classification (None | str | Unset):
        topics (list[str] | None | Unset):
    """

    id: str
    start: float
    end: float
    summary: str
    video_analysis: list[VideoAttrAnalysisModel]
    meta: MetaModel
    classification: None | str | Unset = UNSET
    topics: list[str] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        start = self.start

        end = self.end

        summary = self.summary

        video_analysis = []
        for video_analysis_item_data in self.video_analysis:
            video_analysis_item = video_analysis_item_data.to_dict()
            video_analysis.append(video_analysis_item)

        meta = self.meta.to_dict()

        classification: None | str | Unset
        if isinstance(self.classification, Unset):
            classification = UNSET
        else:
            classification = self.classification

        topics: list[str] | None | Unset
        if isinstance(self.topics, Unset):
            topics = UNSET
        elif isinstance(self.topics, list):
            topics = self.topics

        else:
            topics = self.topics

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "start": start,
                "end": end,
                "summary": summary,
                "video_analysis": video_analysis,
                "meta": meta,
            }
        )
        if classification is not UNSET:
            field_dict["classification"] = classification
        if topics is not UNSET:
            field_dict["topics"] = topics

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.meta_model import MetaModel
        from ..models.video_attr_analysis_model import VideoAttrAnalysisModel

        d = dict(src_dict)
        id = d.pop("id")

        start = d.pop("start")

        end = d.pop("end")

        summary = d.pop("summary")

        video_analysis = []
        _video_analysis = d.pop("video_analysis")
        for video_analysis_item_data in _video_analysis:
            video_analysis_item = VideoAttrAnalysisModel.from_dict(video_analysis_item_data)

            video_analysis.append(video_analysis_item)

        meta = MetaModel.from_dict(d.pop("meta"))

        def _parse_classification(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        classification = _parse_classification(d.pop("classification", UNSET))

        def _parse_topics(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                topics_type_0 = cast(list[str], data)

                return topics_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        topics = _parse_topics(d.pop("topics", UNSET))

        atlas_explorer_item_model = cls(
            id=id,
            start=start,
            end=end,
            summary=summary,
            video_analysis=video_analysis,
            meta=meta,
            classification=classification,
            topics=topics,
        )

        atlas_explorer_item_model.additional_properties = d
        return atlas_explorer_item_model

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
