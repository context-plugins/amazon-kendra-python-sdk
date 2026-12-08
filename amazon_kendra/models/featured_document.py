from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FeaturedDocument(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The identifier of the document to feature in the search results. You can use the Query API to search for specific
    documents with their document IDs included in the result items, or you can use the console."""


class FeaturedDocumentDict(TypedDict):
    id: NotRequired[str]
