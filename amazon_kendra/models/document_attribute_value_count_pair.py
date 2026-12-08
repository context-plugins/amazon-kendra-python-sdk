from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .document_attribute_value import DocumentAttributeValue, DocumentAttributeValueDict
from .facet_result import FacetResult, FacetResultDict


class DocumentAttributeValueCountPair(SdkBaseModel):
    document_attribute_value: Optional[DocumentAttributeValue] = Field(default=UNSET, alias="DocumentAttributeValue")
    count: Optional[int] = Field(default=UNSET, alias="Count")
    """The number of documents in the response that have the attribute/field value for the key."""

    facet_results: Optional[list[FacetResult]] = Field(default=UNSET, alias="FacetResults")
    """Contains the results of a document attribute/field that is a nested facet. A FacetResult contains the counts for
    each facet nested within a facet. For example, the document attribute or facet "Department" includes a value called
    "Engineering". In addition, the document attribute or facet "SubDepartment" includes the values "Frontend" and
    "Backend" for documents assigned to "Engineering". You can display nested facets in the search results so that
    documents can be searched not only by department but also by a sub department within a department. The counts for
    documents that belong to "Frontend"
    """


class DocumentAttributeValueCountPairDict(TypedDict):
    document_attribute_value: NotRequired[DocumentAttributeValueDict]
    count: NotRequired[int]
    facet_results: NotRequired[list[FacetResultDict]]
