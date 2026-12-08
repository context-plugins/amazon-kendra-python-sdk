from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.file_format_faq_summary import FileFormatFaqSummaryOrStr
from .enums.status_faq_summary import StatusFaqSummaryOrStr


class FaqSummary(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The identifier of the FAQ."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name that you assigned the FAQ when you created or updated the FAQ."""

    status: Optional[StatusFaqSummaryOrStr] = Field(default=UNSET, alias="Status")
    """The current status of the FAQ. When the status is ACTIVE the FAQ is ready for use."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedAt")
    """The Unix timestamp when the FAQ was created."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="UpdatedAt")
    """The Unix timestamp when the FAQ was last updated."""

    file_format: Optional[FileFormatFaqSummaryOrStr] = Field(default=UNSET, alias="FileFormat")
    """The file type used to create the FAQ."""

    language_code: Optional[str] = Field(default=UNSET, alias="LanguageCode")
    """The code for a language. This shows a supported language for the FAQ document as part of the summary information
    for FAQs. English is supported by default. For more information on supported languages, including their codes, see
    Adding documents in languages other than English."""


class FaqSummaryDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
    status: NotRequired[StatusFaqSummaryOrStr]
    created_at: NotRequired[RFC3339DateTime]
    updated_at: NotRequired[RFC3339DateTime]
    file_format: NotRequired[FileFormatFaqSummaryOrStr]
    language_code: NotRequired[str]
