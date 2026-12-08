from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .retrieve_result_item import RetrieveResultItem, RetrieveResultItemDict


class RetrieveResult(SdkBaseModel):
    query_id: Optional[str] = Field(default=UNSET, alias="QueryId")
    """The identifier of query used for the search. You also use QueryId to identify the search when using the
    Submitfeedback API."""

    result_items: Optional[list[RetrieveResultItem]] = Field(default=UNSET, alias="ResultItems")
    """The results of the retrieved relevant passages for the search."""


class RetrieveResultDict(TypedDict):
    query_id: NotRequired[str]
    result_items: NotRequired[list[RetrieveResultItemDict]]
