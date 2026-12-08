from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteThesaurusRequest(SdkBaseModel):
    id: str = Field(alias="Id")
    """The identifier of the thesaurus you want to delete."""

    index_id: str = Field(alias="IndexId")
    """The identifier of the index for the thesaurus."""


class DeleteThesaurusRequestDict(TypedDict):
    id: str
    index_id: str
