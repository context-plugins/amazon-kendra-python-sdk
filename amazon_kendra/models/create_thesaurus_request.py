from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .s3_path import S3Path, S3PathDict
from .tag_model import TagModel, TagModelDict


class CreateThesaurusRequest(SdkBaseModel):
    index_id: str = Field(alias="IndexId")
    """The identifier of the index for the thesaurus."""

    name: str = Field(alias="Name")
    """A name for the thesaurus."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description for the thesaurus."""

    role_arn: str = Field(alias="RoleArn")
    """The Amazon Resource Name (ARN) of an IAM role with permission to access your S3 bucket that contains the
    thesaurus file. For more information, see IAM access roles for Amazon Kendra."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """A list of key-value pairs that identify or categorize the thesaurus. You can also use tags to help control access
    to the thesaurus. Tag keys and values can consist of Unicode letters, digits, white space, and any of the following
    symbols: _ . : / = + - @."""

    source_s3_path: S3Path = Field(alias="SourceS3Path")
    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A token that you provide to identify the request to create a thesaurus. Multiple calls to the CreateThesaurus API
    with the same client token will create only one thesaurus."""


class CreateThesaurusRequestDict(TypedDict):
    index_id: str
    name: str
    description: NotRequired[str]
    role_arn: str
    tags: NotRequired[list[TagModelDict]]
    source_s3_path: S3PathDict
    client_token: NotRequired[str]
