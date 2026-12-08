from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .table_row import TableRow, TableRowDict


class TableExcerpt(SdkBaseModel):
    rows: Optional[list[TableRow]] = Field(default=UNSET, alias="Rows")
    """A list of rows in the table excerpt."""

    total_number_of_rows: Optional[int] = Field(default=UNSET, alias="TotalNumberOfRows")
    """A count of the number of rows in the original table within the document."""


class TableExcerptDict(TypedDict):
    rows: NotRequired[list[TableRowDict]]
    total_number_of_rows: NotRequired[int]
