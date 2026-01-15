from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.meta_model import MetaModel


T = TypeVar("T", bound="AtlasExplorerSceneModel")


@_attrs_define
class AtlasExplorerSceneModel:
    """
    Attributes:
        id (str):
        src (str):
        end (float):
        start (float):
        description (str):
        poster (str):
        status (str):
        meta (MetaModel):
        classification (None | str | Unset):
        topics (list[str] | None | Unset):
        title (None | str | Unset):
        sentiment (None | str | Unset):
        emotions (list[str] | None | Unset):
        keywords (list[str] | None | Unset):
    """

    id: str
    src: str
    end: float
    start: float
    description: str
    poster: str
    status: str
    meta: MetaModel
    classification: None | str | Unset = UNSET
    topics: list[str] | None | Unset = UNSET
    title: None | str | Unset = UNSET
    sentiment: None | str | Unset = UNSET
    emotions: list[str] | None | Unset = UNSET
    keywords: list[str] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        src = self.src

        end = self.end

        start = self.start

        description = self.description

        poster = self.poster

        status = self.status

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

        title: None | str | Unset
        if isinstance(self.title, Unset):
            title = UNSET
        else:
            title = self.title

        sentiment: None | str | Unset
        if isinstance(self.sentiment, Unset):
            sentiment = UNSET
        else:
            sentiment = self.sentiment

        emotions: list[str] | None | Unset
        if isinstance(self.emotions, Unset):
            emotions = UNSET
        elif isinstance(self.emotions, list):
            emotions = self.emotions

        else:
            emotions = self.emotions

        keywords: list[str] | None | Unset
        if isinstance(self.keywords, Unset):
            keywords = UNSET
        elif isinstance(self.keywords, list):
            keywords = self.keywords

        else:
            keywords = self.keywords

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "src": src,
                "end": end,
                "start": start,
                "description": description,
                "poster": poster,
                "status": status,
                "meta": meta,
            }
        )
        if classification is not UNSET:
            field_dict["classification"] = classification
        if topics is not UNSET:
            field_dict["topics"] = topics
        if title is not UNSET:
            field_dict["title"] = title
        if sentiment is not UNSET:
            field_dict["sentiment"] = sentiment
        if emotions is not UNSET:
            field_dict["emotions"] = emotions
        if keywords is not UNSET:
            field_dict["keywords"] = keywords

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.meta_model import MetaModel

        d = dict(src_dict)
        id = d.pop("id")

        src = d.pop("src")

        end = d.pop("end")

        start = d.pop("start")

        description = d.pop("description")

        poster = d.pop("poster")

        status = d.pop("status")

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

        def _parse_title(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        title = _parse_title(d.pop("title", UNSET))

        def _parse_sentiment(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sentiment = _parse_sentiment(d.pop("sentiment", UNSET))

        def _parse_emotions(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                emotions_type_0 = cast(list[str], data)

                return emotions_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        emotions = _parse_emotions(d.pop("emotions", UNSET))

        def _parse_keywords(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                keywords_type_0 = cast(list[str], data)

                return keywords_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        keywords = _parse_keywords(d.pop("keywords", UNSET))

        atlas_explorer_scene_model = cls(
            id=id,
            src=src,
            end=end,
            start=start,
            description=description,
            poster=poster,
            status=status,
            meta=meta,
            classification=classification,
            topics=topics,
            title=title,
            sentiment=sentiment,
            emotions=emotions,
            keywords=keywords,
        )

        atlas_explorer_scene_model.additional_properties = d
        return atlas_explorer_scene_model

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
