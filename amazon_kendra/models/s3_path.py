from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class S3Path(SdkBaseModel):
    bucket: str = Field(alias="Bucket")
    """The name of the S3 bucket that contains the file."""

    key: str = Field(alias="Key")
    """The name of the file."""


class S3PathDict(TypedDict):
    bucket: str
    key: str
