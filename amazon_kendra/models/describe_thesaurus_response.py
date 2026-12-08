from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_aws_kendra_frontend_service_thesaurus_api import StatusAwsKendraFrontendServiceThesaurusApiOrStr
from .s3_path import S3Path, S3PathDict


class DescribeThesaurusResponse(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The identifier of the thesaurus."""

    index_id: Optional[str] = Field(default=UNSET, alias="IndexId")
    """The identifier of the index for the thesaurus."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The thesaurus name."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The thesaurus description."""

    status: Optional[StatusAwsKendraFrontendServiceThesaurusApiOrStr] = Field(default=UNSET, alias="Status")
    """The current status of the thesaurus. When the value is ACTIVE, queries are able to use the thesaurus. If the
    Status field value is FAILED, the ErrorMessage field provides more information. If the status is
    ACTIVE_BUT_UPDATE_FAILED, it means that Amazon Kendra could not ingest the new thesaurus file. The old thesaurus
    file is still active."""

    error_message: Optional[str] = Field(default=UNSET, alias="ErrorMessage")
    """When the Status field value is FAILED, the ErrorMessage field provides more information."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedAt")
    """The Unix timestamp when the thesaurus was created."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="UpdatedAt")
    """The Unix timestamp when the thesaurus was last updated."""

    role_arn: Optional[str] = Field(default=UNSET, alias="RoleArn")
    """An IAM role that gives Amazon Kendra permissions to access thesaurus file specified in SourceS3Path."""

    source_s3_path: Optional[S3Path] = Field(default=UNSET, alias="SourceS3Path")
    file_size_bytes: Optional[int] = Field(default=UNSET, alias="FileSizeBytes")
    """The size of the thesaurus file in bytes."""

    term_count: Optional[int] = Field(default=UNSET, alias="TermCount")
    """The number of unique terms in the thesaurus file. For example, the synonyms a,b,c and a=>d, the term count would
    be 4."""

    synonym_rule_count: Optional[int] = Field(default=UNSET, alias="SynonymRuleCount")
    """The number of synonym rules in the thesaurus file."""


class DescribeThesaurusResponseDict(TypedDict):
    id: NotRequired[str]
    index_id: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    status: NotRequired[StatusAwsKendraFrontendServiceThesaurusApiOrStr]
    error_message: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    updated_at: NotRequired[RFC3339DateTime]
    role_arn: NotRequired[str]
    source_s3_path: NotRequired[S3PathDict]
    file_size_bytes: NotRequired[int]
    term_count: NotRequired[int]
    synonym_rule_count: NotRequired[int]
