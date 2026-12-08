from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_aws_kendra_frontend_service_operations_api import TypeAwsKendraFrontendServiceOperationsApiOrStr


class Highlight(SdkBaseModel):
    begin_offset: int = Field(alias="BeginOffset")
    """The zero-based location in the response string where the highlight starts."""

    end_offset: int = Field(alias="EndOffset")
    """The zero-based location in the response string where the highlight ends."""

    top_answer: Optional[bool] = Field(default=UNSET, alias="TopAnswer")
    """Indicates whether the response is the best response. True if this is the best response; otherwise, false."""

    type_: Optional[TypeAwsKendraFrontendServiceOperationsApiOrStr] = Field(default=UNSET, alias="Type")
    """The highlight type."""


class HighlightDict(TypedDict):
    begin_offset: int
    end_offset: int
    top_answer: NotRequired[bool]
    type_: NotRequired[TypeAwsKendraFrontendServiceOperationsApiOrStr]
