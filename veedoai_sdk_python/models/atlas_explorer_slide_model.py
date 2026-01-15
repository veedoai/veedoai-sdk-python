from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.meta_model import MetaModel


T = TypeVar("T", bound="AtlasExplorerSlideModel")


@_attrs_define
class AtlasExplorerSlideModel:
    """
    Attributes:
        id (str):
        src (str):
        title (str):
        summary (str):
        start (float):
        end (float):
        order (int):
        key_moments (list[str]):
        status (str):
        meta (MetaModel):
        poster (None | str | Unset):
    """

    id: str
    src: str
    title: str
    summary: str
    start: float
    end: float
    order: int
    key_moments: list[str]
    status: str
    meta: MetaModel
    poster: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        src = self.src

        title = self.title

        summary = self.summary

        start = self.start

        end = self.end

        order = self.order

        key_moments = self.key_moments

        status = self.status

        meta = self.meta.to_dict()

        poster: None | str | Unset
        if isinstance(self.poster, Unset):
            poster = UNSET
        else:
            poster = self.poster

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "src": src,
                "title": title,
                "summary": summary,
                "start": start,
                "end": end,
                "order": order,
                "keyMoments": key_moments,
                "status": status,
                "meta": meta,
            }
        )
        if poster is not UNSET:
            field_dict["poster"] = poster

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.meta_model import MetaModel

        d = dict(src_dict)
        id = d.pop("id")

        src = d.pop("src")

        title = d.pop("title")

        summary = d.pop("summary")

        start = d.pop("start")

        end = d.pop("end")

        order = d.pop("order")

        key_moments = cast(list[str], d.pop("keyMoments"))

        status = d.pop("status")

        meta = MetaModel.from_dict(d.pop("meta"))

        def _parse_poster(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        poster = _parse_poster(d.pop("poster", UNSET))

        atlas_explorer_slide_model = cls(
            id=id,
            src=src,
            title=title,
            summary=summary,
            start=start,
            end=end,
            order=order,
            key_moments=key_moments,
            status=status,
            meta=meta,
            poster=poster,
        )

        atlas_explorer_slide_model.additional_properties = d
        return atlas_explorer_slide_model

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
