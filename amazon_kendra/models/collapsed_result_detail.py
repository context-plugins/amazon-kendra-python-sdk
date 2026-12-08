from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .document_attribute import DocumentAttribute, DocumentAttributeDict
from .expanded_result_item import ExpandedResultItem, ExpandedResultItemDict


class CollapsedResultDetail(SdkBaseModel):
    document_attribute: DocumentAttribute = Field(alias="DocumentAttribute")
    expanded_results: Optional[list[ExpandedResultItem]] = Field(default=UNSET, alias="ExpandedResults")
    """A list of results in the collapsed group."""


class CollapsedResultDetailDict(TypedDict):
    document_attribute: DocumentAttributeDict
    expanded_results: NotRequired[list[ExpandedResultItemDict]]
