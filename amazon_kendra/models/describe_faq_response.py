from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.file_format_describe_faq_response import FileFormatDescribeFaqResponseOrStr
from .enums.status_aws_kendra_frontend_service_faqs_api import StatusAwsKendraFrontendServiceFaqsApiOrStr
from .s3_path import S3Path, S3PathDict


class DescribeFaqResponse(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The identifier of the FAQ."""

    index_id: Optional[str] = Field(default=UNSET, alias="IndexId")
    """The identifier of the index for the FAQ."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name that you gave the FAQ when it was created."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the FAQ that you provided when it was created."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedAt")
    """The Unix timestamp when the FAQ was created."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="UpdatedAt")
    """The Unix timestamp when the FAQ was last updated."""

    s3_path: Optional[S3Path] = Field(default=UNSET, alias="S3Path")
    status: Optional[StatusAwsKendraFrontendServiceFaqsApiOrStr] = Field(default=UNSET, alias="Status")
    """The status of the FAQ. It is ready to use when the status is ACTIVE."""

    role_arn: Optional[str] = Field(default=UNSET, alias="RoleArn")
    """The Amazon Resource Name (ARN) of the IAM role that provides access to the S3 bucket containing the FAQ file."""

    error_message: Optional[str] = Field(default=UNSET, alias="ErrorMessage")
    """If the Status field is FAILED, the ErrorMessage field contains the reason why the FAQ failed."""

    file_format: Optional[FileFormatDescribeFaqResponseOrStr] = Field(default=UNSET, alias="FileFormat")
    """The file format used for the FAQ file."""

    language_code: Optional[str] = Field(default=UNSET, alias="LanguageCode")
    """The code for a language. This shows a supported language for the FAQ document. English is supported by default.
    For more information on supported languages, including their codes, see Adding documents in languages other than
    English."""


class DescribeFaqResponseDict(TypedDict):
    id: NotRequired[str]
    index_id: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    updated_at: NotRequired[RFC3339DateTime]
    s3_path: NotRequired[S3PathDict]
    status: NotRequired[StatusAwsKendraFrontendServiceFaqsApiOrStr]
    role_arn: NotRequired[str]
    error_message: NotRequired[str]
    file_format: NotRequired[FileFormatDescribeFaqResponseOrStr]
    language_code: NotRequired[str]
