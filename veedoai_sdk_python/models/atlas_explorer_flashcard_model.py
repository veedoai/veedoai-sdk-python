from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.meta_model import MetaModel


T = TypeVar("T", bound="AtlasExplorerFlashcardModel")


@_attrs_define
class AtlasExplorerFlashcardModel:
    """
    Attributes:
        id (str):
        order (int):
        start (float):
        end (float):
        question (str):
        answer (str):
        meta (MetaModel):
    """

    id: str
    order: int
    start: float
    end: float
    question: str
    answer: str
    meta: MetaModel
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        order = self.order

        start = self.start

        end = self.end

        question = self.question

        answer = self.answer

        meta = self.meta.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "order": order,
                "start": start,
                "end": end,
                "question": question,
                "answer": answer,
                "meta": meta,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.meta_model import MetaModel

        d = dict(src_dict)
        id = d.pop("id")

        order = d.pop("order")

        start = d.pop("start")

        end = d.pop("end")

        question = d.pop("question")

        answer = d.pop("answer")

        meta = MetaModel.from_dict(d.pop("meta"))

        atlas_explorer_flashcard_model = cls(
            id=id,
            order=order,
            start=start,
            end=end,
            question=question,
            answer=answer,
            meta=meta,
        )

        atlas_explorer_flashcard_model.additional_properties = d
        return atlas_explorer_flashcard_model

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
