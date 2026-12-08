from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .s3_path import S3Path, S3PathDict
from .tag_model import TagModel, TagModelDict


class CreateQuerySuggestionsBlockListRequest(SdkBaseModel):
    index_id: str = Field(alias="IndexId")
    """The identifier of the index you want to create a query suggestions block list for."""

    name: str = Field(alias="Name")
    """A name for the block list. For example, the name 'offensive-words', which includes all offensive words that could
    appear in user queries and need to be blocked from suggestions."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description for the block list. For example, the description "List of all offensive words that can appear in
    user queries and need to be blocked from suggestions."
    """

    source_s3_path: S3Path = Field(alias="SourceS3Path")
    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A token that you provide to identify the request to create a query suggestions block list."""

    role_arn: str = Field(alias="RoleArn")
    """The Amazon Resource Name (ARN) of an IAM role with permission to access your S3 bucket that contains the block
    list text file. For more information, see IAM access roles for Amazon Kendra."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """A list of key-value pairs that identify or categorize the block list. Tag keys and values can consist of Unicode
    letters, digits, white space, and any of the following symbols: _ . : / = + - @."""


class CreateQuerySuggestionsBlockListRequestDict(TypedDict):
    index_id: str
    name: str
    description: NotRequired[str]
    source_s3_path: S3PathDict
    client_token: NotRequired[str]
    role_arn: str
    tags: NotRequired[list[TagModelDict]]
