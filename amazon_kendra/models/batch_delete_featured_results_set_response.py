from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .batch_delete_featured_results_set_error import (
    BatchDeleteFeaturedResultsSetError,
    BatchDeleteFeaturedResultsSetErrorDict,
)


class BatchDeleteFeaturedResultsSetResponse(SdkBaseModel):
    errors: list[BatchDeleteFeaturedResultsSetError] = Field(alias="Errors")
    """The list of errors for the featured results set IDs, explaining why they couldn't be removed from the index."""


class BatchDeleteFeaturedResultsSetResponseDict(TypedDict):
    errors: list[BatchDeleteFeaturedResultsSetErrorDict]
