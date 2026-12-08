from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .additional_result_attribute import AdditionalResultAttribute, AdditionalResultAttributeDict
from .document_attribute import DocumentAttribute, DocumentAttributeDict
from .enums.type_featured_results_item import TypeFeaturedResultsItemOrStr
from .text_with_highlights import TextWithHighlights, TextWithHighlightsDict


class FeaturedResultsItem(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The identifier of the featured result."""

    type_: Optional[TypeFeaturedResultsItemOrStr] = Field(default=UNSET, alias="Type")
    """The type of document within the featured result response. For example, a response could include a question-answer
    type that's relevant to the query."""

    additional_attributes: Optional[list[AdditionalResultAttribute]] = Field(
        default=UNSET, alias="AdditionalAttributes"
    )
    """One or more additional attributes associated with the featured result."""

    document_id: Optional[str] = Field(default=UNSET, alias="DocumentId")
    """The identifier of the featured document."""

    document_title: Optional[TextWithHighlights] = Field(default=UNSET, alias="DocumentTitle")
    document_excerpt: Optional[TextWithHighlights] = Field(default=UNSET, alias="DocumentExcerpt")
    document_uri: Optional[str] = Field(default=UNSET, alias="DocumentURI")
    """The source URI location of the featured document."""

    document_attributes: Optional[list[DocumentAttribute]] = Field(default=UNSET, alias="DocumentAttributes")
    """An array of document attributes assigned to a featured document in the search results. For example, the document
    author (_author) or the source URI (_source_uri) of the document."""

    feedback_token: Optional[str] = Field(default=UNSET, alias="FeedbackToken")
    """A token that identifies a particular featured result from a particular query. Use this token to provide
    click-through feedback for the result. For more information, see Submitting feedback."""


class FeaturedResultsItemDict(TypedDict):
    id: NotRequired[str]
    type_: NotRequired[TypeFeaturedResultsItemOrStr]
    additional_attributes: NotRequired[list[AdditionalResultAttributeDict]]
    document_id: NotRequired[str]
    document_title: NotRequired[TextWithHighlightsDict]
    document_excerpt: NotRequired[TextWithHighlightsDict]
    document_uri: NotRequired[str]
    document_attributes: NotRequired[list[DocumentAttributeDict]]
    feedback_token: NotRequired[str]
