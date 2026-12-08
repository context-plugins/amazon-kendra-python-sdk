from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .document_attribute_value import DocumentAttributeValue, DocumentAttributeValueDict


class DocumentAttribute(SdkBaseModel):
    key: str = Field(alias="Key")
    """The identifier for the attribute."""

    value: DocumentAttributeValue = Field(alias="Value")


class DocumentAttributeDict(TypedDict):
    key: str
    value: DocumentAttributeValueDict
