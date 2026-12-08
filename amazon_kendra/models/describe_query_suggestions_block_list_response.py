from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_aws_kendra_frontend_service_query_suggestions_block_list_api import (
    StatusAwsKendraFrontendServiceQuerySuggestionsBlockListApiOrStr,
)
from .s3_path import S3Path, S3PathDict


class DescribeQuerySuggestionsBlockListResponse(SdkBaseModel):
    index_id: Optional[str] = Field(default=UNSET, alias="IndexId")
    """The identifier of the index for the block list."""

    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The identifier of the block list."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the block list."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description for the block list."""

    status: Optional[StatusAwsKendraFrontendServiceQuerySuggestionsBlockListApiOrStr] = Field(
        default=UNSET, alias="Status"
    )
    """The current status of the block list. When the value is ACTIVE, the block list is ready for use."""

    error_message: Optional[str] = Field(default=UNSET, alias="ErrorMessage")
    """The error message containing details if there are issues processing the block list."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedAt")
    """The Unix timestamp when a block list for query suggestions was created."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="UpdatedAt")
    """The Unix timestamp when a block list for query suggestions was last updated."""

    source_s3_path: Optional[S3Path] = Field(default=UNSET, alias="SourceS3Path")
    item_count: Optional[int] = Field(default=UNSET, alias="ItemCount")
    """The current number of valid, non-empty words or phrases in the block list text file."""

    file_size_bytes: Optional[int] = Field(default=UNSET, alias="FileSizeBytes")
    """The current size of the block list text file in S3."""

    role_arn: Optional[str] = Field(default=UNSET, alias="RoleArn")
    """The IAM (Identity and Access Management) role used by Amazon Kendra to access the block list text file in S3. The
    role needs S3 read permissions to your file in S3 and needs to give STS (Security Token Service) assume role
    permissions to Amazon Kendra."""


class DescribeQuerySuggestionsBlockListResponseDict(TypedDict):
    index_id: NotRequired[str]
    id: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    status: NotRequired[StatusAwsKendraFrontendServiceQuerySuggestionsBlockListApiOrStr]
    error_message: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    updated_at: NotRequired[RFC3339DateTime]
    source_s3_path: NotRequired[S3PathDict]
    item_count: NotRequired[int]
    file_size_bytes: NotRequired[int]
    role_arn: NotRequired[str]
