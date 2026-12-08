from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FeaturedDocumentMissing(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The identifier of the document that doesn't exist but you have specified as a featured document."""


class FeaturedDocumentMissingDict(TypedDict):
    id: NotRequired[str]
