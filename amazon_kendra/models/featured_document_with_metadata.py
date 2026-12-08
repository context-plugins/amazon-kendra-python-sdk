from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FeaturedDocumentWithMetadata(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The identifier of the featured document with its metadata. You can use the Query API to search for specific
    documents with their document IDs included in the result items, or you can use the console."""

    title: Optional[str] = Field(default=UNSET, alias="Title")
    """The main title of the featured document."""

    uri: Optional[str] = Field(default=UNSET, alias="URI")
    """The source URI location of the featured document."""


class FeaturedDocumentWithMetadataDict(TypedDict):
    id: NotRequired[str]
    title: NotRequired[str]
    uri: NotRequired[str]
