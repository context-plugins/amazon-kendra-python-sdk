from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .rescore_result_item import RescoreResultItem, RescoreResultItemDict


class RescoreResult(SdkBaseModel):
    rescore_id: Optional[str] = Field(default=UNSET, alias="RescoreId")
    """The identifier associated with the scores that Amazon Kendra Intelligent Ranking gives to the results. Amazon
    Kendra Intelligent Ranking rescores or re-ranks the results for the search service."""

    result_items: Optional[list[RescoreResultItem]] = Field(default=UNSET, alias="ResultItems")
    """A list of result items for documents with new relevancy scores. The results are in descending order."""


class RescoreResultDict(TypedDict):
    rescore_id: NotRequired[str]
    result_items: NotRequired[list[RescoreResultItemDict]]
