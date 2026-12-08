from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.file_format import FileFormatOrStr
from .s3_path import S3Path, S3PathDict
from .tag_model import TagModel, TagModelDict


class CreateFaqRequest(SdkBaseModel):
    index_id: str = Field(alias="IndexId")
    """The identifier of the index for the FAQ."""

    name: str = Field(alias="Name")
    """A name for the FAQ."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description for the FAQ."""

    s3_path: S3Path = Field(alias="S3Path")
    role_arn: str = Field(alias="RoleArn")
    """The Amazon Resource Name (ARN) of an IAM role with permission to access the S3 bucket that contains the FAQ file.
    For more information, see IAM access roles for Amazon Kendra."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """A list of key-value pairs that identify the FAQ. You can use the tags to identify and organize your resources and
    to control access to resources."""

    file_format: Optional[FileFormatOrStr] = Field(default=UNSET, alias="FileFormat")
    """The format of the FAQ input file. You can choose between a basic CSV format, a CSV format that includes customs
    attributes in a header, and a JSON format that includes custom attributes. The default format is CSV. The format
    must match the format of the file stored in the S3 bucket identified in the S3Path parameter. For more information,
    see Adding questions and answers."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A token that you provide to identify the request to create a FAQ. Multiple calls to the CreateFaqRequest API with
    the same client token will create only one FAQ."""

    language_code: Optional[str] = Field(default=UNSET, alias="LanguageCode")
    """The code for a language. This allows you to support a language for the FAQ document. English is supported by
    default. For more information on supported languages, including their codes, see Adding documents in languages other
    than English."""


class CreateFaqRequestDict(TypedDict):
    index_id: str
    name: str
    description: NotRequired[str]
    s3_path: S3PathDict
    role_arn: str
    tags: NotRequired[list[TagModelDict]]
    file_format: NotRequired[FileFormatOrStr]
    client_token: NotRequired[str]
    language_code: NotRequired[str]
