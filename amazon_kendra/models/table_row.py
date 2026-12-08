from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .table_cell import TableCell, TableCellDict


class TableRow(SdkBaseModel):
    cells: Optional[list[TableCell]] = Field(default=UNSET, alias="Cells")
    """A list of table cells in a row."""


class TableRowDict(TypedDict):
    cells: NotRequired[list[TableCellDict]]
