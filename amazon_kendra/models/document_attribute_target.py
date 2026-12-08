from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .document_attribute_value import DocumentAttributeValue, DocumentAttributeValueDict


class DocumentAttributeTarget(SdkBaseModel):
    target_document_attribute_key: Optional[str] = Field(default=UNSET, alias="TargetDocumentAttributeKey")
    """The identifier of the target document attribute or metadata field. For example, 'Department' could be an
    identifier for the target attribute or metadata field that includes the department names associated with the
    documents."""

    target_document_attribute_value_deletion: Optional[bool] = Field(
        default=UNSET, alias="TargetDocumentAttributeValueDeletion"
    )
    """TRUE to delete the existing target value for your specified target attribute key. You cannot create a target
    value and set this to TRUE. To create a target value (TargetDocumentAttributeValue), set this to FALSE."""

    target_document_attribute_value: Optional[DocumentAttributeValue] = Field(
        default=UNSET, alias="TargetDocumentAttributeValue"
    )


class DocumentAttributeTargetDict(TypedDict):
    target_document_attribute_key: NotRequired[str]
    target_document_attribute_value_deletion: NotRequired[bool]
    target_document_attribute_value: NotRequired[DocumentAttributeValueDict]
