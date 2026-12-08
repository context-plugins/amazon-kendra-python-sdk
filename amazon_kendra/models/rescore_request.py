from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .kendra_ranking_document import KendraRankingDocument, KendraRankingDocumentDict


class RescoreRequest(SdkBaseModel):
    rescore_execution_plan_id: str = Field(alias="RescoreExecutionPlanId")
    """The identifier of the rescore execution plan. A rescore execution plan is an Amazon Kendra Intelligent Ranking
    resource used for provisioning the Rescore API."""

    search_query: str = Field(alias="SearchQuery")
    """The input query from the search service."""

    documents: list[KendraRankingDocument] = Field(alias="Documents")
    """The list of documents for Amazon Kendra Intelligent Ranking to rescore or rank on."""


class RescoreRequestDict(TypedDict):
    rescore_execution_plan_id: str
    search_query: str
    documents: list[KendraRankingDocumentDict]
