from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeFeaturedResultsSetRequest(SdkBaseModel):
    index_id: str = Field(alias="IndexId")
    """The identifier of the index used for featuring results."""

    featured_results_set_id: str = Field(alias="FeaturedResultsSetId")
    """The identifier of the set of featured results that you want to get information on."""


class DescribeFeaturedResultsSetRequestDict(TypedDict):
    index_id: str
    featured_results_set_id: str
