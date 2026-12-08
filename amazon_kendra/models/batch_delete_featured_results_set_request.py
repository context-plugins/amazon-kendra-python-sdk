from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BatchDeleteFeaturedResultsSetRequest(SdkBaseModel):
    index_id: str = Field(alias="IndexId")
    """The identifier of the index used for featuring results."""

    featured_results_set_ids: list[str] = Field(alias="FeaturedResultsSetIds")
    """The identifiers of the featured results sets that you want to delete."""


class BatchDeleteFeaturedResultsSetRequestDict(TypedDict):
    index_id: str
    featured_results_set_ids: list[str]
