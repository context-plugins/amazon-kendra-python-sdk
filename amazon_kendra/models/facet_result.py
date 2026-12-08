from __future__ import annotations

from typing import TYPE_CHECKING

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.document_attribute_value_type import DocumentAttributeValueTypeOrStr

if TYPE_CHECKING:
    from .document_attribute_value_count_pair import (
        DocumentAttributeValueCountPair,
        DocumentAttributeValueCountPairDict,
    )


class FacetResult(SdkBaseModel):
    document_attribute_key: Optional[str] = Field(default=UNSET, alias="DocumentAttributeKey")
    """The key for the facet values. This is the same as the DocumentAttributeKey provided in the query."""

    document_attribute_value_type: Optional[DocumentAttributeValueTypeOrStr] = Field(
        default=UNSET, alias="DocumentAttributeValueType"
    )
    """The data type of the facet value. This is the same as the type defined for the index field when it was
    created."""

    document_attribute_value_count_pairs: Optional[list[DocumentAttributeValueCountPair]] = Field(
        default=UNSET, alias="DocumentAttributeValueCountPairs"
    )
    """An array of key/value pairs, where the key is the value of the attribute and the count is the number of documents
    that share the key value."""


class FacetResultDict(TypedDict):
    document_attribute_key: NotRequired[str]
    document_attribute_value_type: NotRequired[DocumentAttributeValueTypeOrStr]
    document_attribute_value_count_pairs: NotRequired[list[DocumentAttributeValueCountPairDict]]
