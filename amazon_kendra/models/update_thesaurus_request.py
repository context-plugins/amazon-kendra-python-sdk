from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .s3_path import S3Path, S3PathDict


class UpdateThesaurusRequest(SdkBaseModel):
    id: str = Field(alias="Id")
    """The identifier of the thesaurus you want to update."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """A new name for the thesaurus."""

    index_id: str = Field(alias="IndexId")
    """The identifier of the index for the thesaurus."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A new description for the thesaurus."""

    role_arn: Optional[str] = Field(default=UNSET, alias="RoleArn")
    """An IAM role that gives Amazon Kendra permissions to access thesaurus file specified in SourceS3Path."""

    source_s3_path: Optional[S3Path] = Field(default=UNSET, alias="SourceS3Path")


class UpdateThesaurusRequestDict(TypedDict):
    id: str
    name: NotRequired[str]
    index_id: str
    description: NotRequired[str]
    role_arn: NotRequired[str]
    source_s3_path: NotRequired[S3PathDict]
