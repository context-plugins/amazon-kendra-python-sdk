from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Search(SdkBaseModel):
    facetable: Optional[bool] = Field(default=UNSET, alias="Facetable")
    """Indicates that the field can be used to create search facets, a count of results for each value in the field. The
    default is false ."""

    searchable: Optional[bool] = Field(default=UNSET, alias="Searchable")
    """Determines whether the field is used in the search. If the Searchable field is true, you can use relevance tuning
    to manually tune how Amazon Kendra weights the field in the search. The default is true for string fields and false
    for number and date fields."""

    displayable: Optional[bool] = Field(default=UNSET, alias="Displayable")
    """Determines whether the field is returned in the query response. The default is true."""

    sortable: Optional[bool] = Field(default=UNSET, alias="Sortable")
    """Determines whether the field can be used to sort the results of a query. If you specify sorting on a field that
    does not have Sortable set to true, Amazon Kendra returns an exception. The default is false."""


class SearchDict(TypedDict):
    facetable: NotRequired[bool]
    searchable: NotRequired[bool]
    displayable: NotRequired[bool]
    sortable: NotRequired[bool]
