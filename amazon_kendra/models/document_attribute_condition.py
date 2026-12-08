from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .document_attribute_value import DocumentAttributeValue, DocumentAttributeValueDict
from .enums.operator import OperatorOrStr


class DocumentAttributeCondition(SdkBaseModel):
    condition_document_attribute_key: str = Field(alias="ConditionDocumentAttributeKey")
    """The identifier of the document attribute used for the condition. For example, 'Source_URI' could be an identifier
    for the attribute or metadata field that contains source URIs associated with the documents. Amazon Kendra currently
    does not support _document_body as an attribute key used for the condition."""

    operator: OperatorOrStr = Field(alias="Operator")
    """The condition operator. For example, you can use 'Contains' to partially match a string."""

    condition_on_value: Optional[DocumentAttributeValue] = Field(default=UNSET, alias="ConditionOnValue")


class DocumentAttributeConditionDict(TypedDict):
    condition_document_attribute_key: str
    operator: OperatorOrStr
    condition_on_value: NotRequired[DocumentAttributeValueDict]
