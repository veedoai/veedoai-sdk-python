from enum import Enum


class VideoSearchRequestSearchFilterType0(str, Enum):
    ALL = "all"
    ANALYSIS = "analysis"
    FLASHCARDS = "flashcards"
    SCENES = "scenes"
    SLIDES = "slides"

    def __str__(self) -> str:
        return str(self.value)
