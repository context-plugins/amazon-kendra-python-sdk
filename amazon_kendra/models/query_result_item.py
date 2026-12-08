from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .additional_result_attribute import AdditionalResultAttribute, AdditionalResultAttributeDict
from .collapsed_result_detail import CollapsedResultDetail, CollapsedResultDetailDict
from .document_attribute import DocumentAttribute, DocumentAttributeDict
from .enums.format import FormatOrStr
from .enums.type_query_result_item import TypeQueryResultItemOrStr
from .score_attributes import ScoreAttributes, ScoreAttributesDict
from .table_excerpt import TableExcerpt, TableExcerptDict
from .text_with_highlights import TextWithHighlights, TextWithHighlightsDict


class QueryResultItem(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The unique identifier for the query result item id (Id) and the query result item document id (DocumentId)
    combined. The value of this field changes with every request, even when you have the same documents."""

    type_: Optional[TypeQueryResultItemOrStr] = Field(default=UNSET, alias="Type")
    """The type of document within the response. For example, a response could include a question-answer that's relevant
    to the query."""

    format: Optional[FormatOrStr] = Field(default=UNSET, alias="Format")
    """If the Type of document within the response is ANSWER, then it is either a TABLE answer or TEXT answer. If it's a
    table answer, a table excerpt is returned in TableExcerpt. If it's a text answer, a text excerpt is returned in
    DocumentExcerpt."""

    additional_attributes: Optional[list[AdditionalResultAttribute]] = Field(
        default=UNSET, alias="AdditionalAttributes"
    )
    """One or more additional fields/attributes associated with the query result."""

    document_id: Optional[str] = Field(default=UNSET, alias="DocumentId")
    """The identifier for the document."""

    document_title: Optional[TextWithHighlights] = Field(default=UNSET, alias="DocumentTitle")
    document_excerpt: Optional[TextWithHighlights] = Field(default=UNSET, alias="DocumentExcerpt")
    document_uri: Optional[str] = Field(default=UNSET, alias="DocumentURI")
    """The URI of the original location of the document."""

    document_attributes: Optional[list[DocumentAttribute]] = Field(default=UNSET, alias="DocumentAttributes")
    """An array of document fields/attributes assigned to a document in the search results. For example, the document
    author (_author) or the source URI (_source_uri) of the document."""

    score_attributes: Optional[ScoreAttributes] = Field(default=UNSET, alias="ScoreAttributes")
    feedback_token: Optional[str] = Field(default=UNSET, alias="FeedbackToken")
    """A token that identifies a particular result from a particular query. Use this token to provide click-through
    feedback for the result. For more information, see Submitting feedback."""

    table_excerpt: Optional[TableExcerpt] = Field(default=UNSET, alias="TableExcerpt")
    collapsed_result_detail: Optional[CollapsedResultDetail] = Field(default=UNSET, alias="CollapsedResultDetail")


class QueryResultItemDict(TypedDict):
    id: NotRequired[str]
    type_: NotRequired[TypeQueryResultItemOrStr]
    format: NotRequired[FormatOrStr]
    additional_attributes: NotRequired[list[AdditionalResultAttributeDict]]
    document_id: NotRequired[str]
    document_title: NotRequired[TextWithHighlightsDict]
    document_excerpt: NotRequired[TextWithHighlightsDict]
    document_uri: NotRequired[str]
    document_attributes: NotRequired[list[DocumentAttributeDict]]
    score_attributes: NotRequired[ScoreAttributesDict]
    feedback_token: NotRequired[str]
    table_excerpt: NotRequired[TableExcerptDict]
    collapsed_result_detail: NotRequired[CollapsedResultDetailDict]
