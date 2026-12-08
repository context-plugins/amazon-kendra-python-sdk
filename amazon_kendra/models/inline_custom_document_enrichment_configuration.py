from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .document_attribute_condition import DocumentAttributeCondition, DocumentAttributeConditionDict
from .document_attribute_target import DocumentAttributeTarget, DocumentAttributeTargetDict


class InlineCustomDocumentEnrichmentConfiguration(SdkBaseModel):
    condition: Optional[DocumentAttributeCondition] = Field(default=UNSET, alias="Condition")
    target: Optional[DocumentAttributeTarget] = Field(default=UNSET, alias="Target")
    document_content_deletion: Optional[bool] = Field(default=UNSET, alias="DocumentContentDeletion")
    """TRUE to delete content if the condition used for the target attribute is met."""


class InlineCustomDocumentEnrichmentConfigurationDict(TypedDict):
    condition: NotRequired[DocumentAttributeConditionDict]
    target: NotRequired[DocumentAttributeTargetDict]
    document_content_deletion: NotRequired[bool]
