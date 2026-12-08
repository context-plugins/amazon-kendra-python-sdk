from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DocumentsMetadataConfiguration(SdkBaseModel):
    s3_prefix: Optional[str] = Field(default=UNSET, alias="S3Prefix")
    """A prefix used to filter metadata configuration files in the Amazon Web Services S3 bucket. The S3 bucket might
    contain multiple metadata files. Use S3Prefix to include only the desired metadata files."""


class DocumentsMetadataConfigurationDict(TypedDict):
    s3_prefix: NotRequired[str]
