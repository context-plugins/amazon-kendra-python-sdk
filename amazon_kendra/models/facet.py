from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Facet(SdkBaseModel):
    document_attribute_key: Optional[str] = Field(default=UNSET, alias="DocumentAttributeKey")
    """The unique key for the document attribute."""

    facets: Optional[list[Facet]] = Field(default=UNSET, alias="Facets")
    """An array of document attributes that are nested facets within a facet. For example, the document attribute or
    facet "Department" includes a value called "Engineering". In addition, the document attribute or facet
    "SubDepartment" includes the values "Frontend" and "Backend" for documents assigned to "Engineering". You can
    display nested facets in the search results so that documents can be searched not only by department but also by a
    sub department within a department. This helps your users further narrow their search. You can only have one nested
    facet within a facet. If you want to increase"""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """Maximum number of facet values per facet. The default is 10. You can use this to limit the number of facet values
    to less than 10. If you want to increase the default, contact Support."""


class FacetDict(TypedDict):
    document_attribute_key: NotRequired[str]
    facets: NotRequired[list[FacetDict]]
    max_results: NotRequired[int]
