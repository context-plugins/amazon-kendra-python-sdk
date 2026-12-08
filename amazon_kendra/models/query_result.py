from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .facet_result import FacetResult, FacetResultDict
from .featured_results_item import FeaturedResultsItem, FeaturedResultsItemDict
from .query_result_item import QueryResultItem, QueryResultItemDict
from .spell_corrected_query import SpellCorrectedQuery, SpellCorrectedQueryDict
from .warning_model import WarningModel, WarningModelDict


class QueryResult(SdkBaseModel):
    query_id: Optional[str] = Field(default=UNSET, alias="QueryId")
    """The identifier for the search. You also use QueryId to identify the search when using the SubmitFeedback API."""

    result_items: Optional[list[QueryResultItem]] = Field(default=UNSET, alias="ResultItems")
    """The results of the search."""

    facet_results: Optional[list[FacetResult]] = Field(default=UNSET, alias="FacetResults")
    """Contains the facet results. A FacetResult contains the counts for each field/attribute key that was specified in
    the Facets input parameter."""

    total_number_of_results: Optional[int] = Field(default=UNSET, alias="TotalNumberOfResults")
    """The total number of items found by the search. However, you can only retrieve up to 100 items. For example, if
    the search found 192 items, you can only retrieve the first 100 of the items."""

    warnings: Optional[list[WarningModel]] = Field(default=UNSET, alias="Warnings")
    """A list of warning codes and their messages on problems with your query. Amazon Kendra currently only supports one
    type of warning, which is a warning on invalid syntax used in the query. For examples of invalid query syntax, see
    Searching with advanced query syntax."""

    spell_corrected_queries: Optional[list[SpellCorrectedQuery]] = Field(default=UNSET, alias="SpellCorrectedQueries")
    """A list of information related to suggested spell corrections for a query."""

    featured_results_items: Optional[list[FeaturedResultsItem]] = Field(default=UNSET, alias="FeaturedResultsItems")
    """The list of featured result items. Featured results are displayed at the top of the search results page, placed
    above all other results for certain queries. If there's an exact match of a query, then certain documents are
    featured in the search results."""


class QueryResultDict(TypedDict):
    query_id: NotRequired[str]
    result_items: NotRequired[list[QueryResultItemDict]]
    facet_results: NotRequired[list[FacetResultDict]]
    total_number_of_results: NotRequired[int]
    warnings: NotRequired[list[WarningModelDict]]
    spell_corrected_queries: NotRequired[list[SpellCorrectedQueryDict]]
    featured_results_items: NotRequired[list[FeaturedResultsItemDict]]
