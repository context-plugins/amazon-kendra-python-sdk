from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.error_code_aws_kendra_frontend_service_featured_results_set_api import (
    ErrorCodeAwsKendraFrontendServiceFeaturedResultsSetApiOrStr,
)


class BatchDeleteFeaturedResultsSetError(SdkBaseModel):
    id: str = Field(alias="Id")
    """The identifier of the set of featured results that couldn't be removed from the index."""

    error_code: ErrorCodeAwsKendraFrontendServiceFeaturedResultsSetApiOrStr = Field(alias="ErrorCode")
    """The error code for why the set of featured results couldn't be removed from the index."""

    error_message: str = Field(alias="ErrorMessage")
    """An explanation for why the set of featured results couldn't be removed from the index."""


class BatchDeleteFeaturedResultsSetErrorDict(TypedDict):
    id: str
    error_code: ErrorCodeAwsKendraFrontendServiceFeaturedResultsSetApiOrStr
    error_message: str
