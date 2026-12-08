from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_thesaurus_summary import StatusThesaurusSummaryOrStr


class ThesaurusSummary(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The identifier of the thesaurus."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the thesaurus."""

    status: Optional[StatusThesaurusSummaryOrStr] = Field(default=UNSET, alias="Status")
    """The status of the thesaurus."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedAt")
    """The Unix timestamp when the thesaurus was created."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="UpdatedAt")
    """The Unix timestamp when the thesaurus was last updated."""


class ThesaurusSummaryDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
    status: NotRequired[StatusThesaurusSummaryOrStr]
    created_at: NotRequired[RFC3339DateTime]
    updated_at: NotRequired[RFC3339DateTime]
