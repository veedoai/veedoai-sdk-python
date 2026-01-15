from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.atlas_chat_item_request_metadata import AtlasChatItemRequestMetadata


T = TypeVar("T", bound="AtlasChatItemRequest")


@_attrs_define
class AtlasChatItemRequest:
    """
    Attributes:
        id (str):
        video_id (str):
        conversation_id (str):
        text (str):
        metadata (AtlasChatItemRequestMetadata):
    """

    id: str
    video_id: str
    conversation_id: str
    text: str
    metadata: AtlasChatItemRequestMetadata
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        video_id = self.video_id

        conversation_id = self.conversation_id

        text = self.text

        metadata = self.metadata.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "video_id": video_id,
                "conversation_id": conversation_id,
                "text": text,
                "metadata": metadata,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.atlas_chat_item_request_metadata import AtlasChatItemRequestMetadata

        d = dict(src_dict)
        id = d.pop("id")

        video_id = d.pop("video_id")

        conversation_id = d.pop("conversation_id")

        text = d.pop("text")

        metadata = AtlasChatItemRequestMetadata.from_dict(d.pop("metadata"))

        atlas_chat_item_request = cls(
            id=id,
            video_id=video_id,
            conversation_id=conversation_id,
            text=text,
            metadata=metadata,
        )

        atlas_chat_item_request.additional_properties = d
        return atlas_chat_item_request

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
