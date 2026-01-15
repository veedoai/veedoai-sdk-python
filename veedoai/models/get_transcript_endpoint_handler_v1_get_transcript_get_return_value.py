from enum import Enum


class GetTranscriptEndpointHandlerV1GetTranscriptGetReturnValue(str, Enum):
    TEXT = "text"
    VTT = "vtt"

    def __str__(self) -> str:
        return str(self.value)
