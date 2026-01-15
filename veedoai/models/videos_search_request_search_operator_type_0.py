from enum import Enum


class VideosSearchRequestSearchOperatorType0(str, Enum):
    AND = "AND"
    OR = "OR"

    def __str__(self) -> str:
        return str(self.value)
