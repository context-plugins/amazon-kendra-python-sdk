from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .featured_results_set import FeaturedResultsSet, FeaturedResultsSetDict


class CreateFeaturedResultsSetResponse(SdkBaseModel):
    featured_results_set: Optional[FeaturedResultsSet] = Field(default=UNSET, alias="FeaturedResultsSet")


class CreateFeaturedResultsSetResponseDict(TypedDict):
    featured_results_set: NotRequired[FeaturedResultsSetDict]
