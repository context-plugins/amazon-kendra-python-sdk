from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class ClickFeedback(SdkBaseModel):
    result_id: str = Field(alias="ResultId")
    """The identifier of the search result that was clicked."""

    click_time: RFC3339DateTime = Field(alias="ClickTime")
    """The Unix timestamp when the result was clicked."""


class ClickFeedbackDict(TypedDict):
    result_id: str
    click_time: RFC3339DateTime
