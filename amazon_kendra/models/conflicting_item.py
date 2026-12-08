from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ConflictingItem(SdkBaseModel):
    query_text: Optional[str] = Field(default=UNSET, alias="QueryText")
    """The text of the conflicting query."""

    set_name: Optional[str] = Field(default=UNSET, alias="SetName")
    """The name for the set of featured results that the conflicting query belongs to."""

    set_id: Optional[str] = Field(default=UNSET, alias="SetId")
    """The identifier of the set of featured results that the conflicting query belongs to."""


class ConflictingItemDict(TypedDict):
    query_text: NotRequired[str]
    set_name: NotRequired[str]
    set_id: NotRequired[str]
