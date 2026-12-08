from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .conflicting_item import ConflictingItem, ConflictingItemDict


class FeaturedResultsConflictExceptionError(SdkBaseModel):
    message: Optional[str] = Field(default=UNSET, alias="Message")
    """An explanation for the conflicting queries."""

    conflicting_items: Optional[list[ConflictingItem]] = Field(default=UNSET, alias="ConflictingItems")
    """A list of the conflicting queries, including the query text, the name for the featured results set, and the
    identifier of the featured results set."""


class FeaturedResultsConflictExceptionErrorDict(TypedDict):
    message: NotRequired[str]
    conflicting_items: NotRequired[list[ConflictingItemDict]]
