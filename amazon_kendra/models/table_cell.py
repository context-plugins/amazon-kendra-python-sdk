from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TableCell(SdkBaseModel):
    value: Optional[str] = Field(default=UNSET, alias="Value")
    """The actual value or content within a table cell. A table cell could contain a date value of a year, or a string
    value of text, for example."""

    top_answer: Optional[bool] = Field(default=UNSET, alias="TopAnswer")
    """TRUE if the response of the table cell is the top answer. This is the cell value or content with the highest
    confidence score or is the most relevant to the query."""

    highlighted: Optional[bool] = Field(default=UNSET, alias="Highlighted")
    """TRUE means that the table cell has a high enough confidence and is relevant to the query, so the value or content
    should be highlighted."""

    header: Optional[bool] = Field(default=UNSET, alias="Header")
    """TRUE means that the table cell should be treated as a header."""


class TableCellDict(TypedDict):
    value: NotRequired[str]
    top_answer: NotRequired[bool]
    highlighted: NotRequired[bool]
    header: NotRequired[bool]
