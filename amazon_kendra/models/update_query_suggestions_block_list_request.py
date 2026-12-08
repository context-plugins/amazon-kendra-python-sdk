from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .s3_path import S3Path, S3PathDict


class UpdateQuerySuggestionsBlockListRequest(SdkBaseModel):
    index_id: str = Field(alias="IndexId")
    """The identifier of the index for the block list."""

    id: str = Field(alias="Id")
    """The identifier of the block list you want to update."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """A new name for the block list."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A new description for the block list."""

    source_s3_path: Optional[S3Path] = Field(default=UNSET, alias="SourceS3Path")
    role_arn: Optional[str] = Field(default=UNSET, alias="RoleArn")
    """The IAM (Identity and Access Management) role used to access the block list text file in S3."""


class UpdateQuerySuggestionsBlockListRequestDict(TypedDict):
    index_id: str
    id: str
    name: NotRequired[str]
    description: NotRequired[str]
    source_s3_path: NotRequired[S3PathDict]
    role_arn: NotRequired[str]
