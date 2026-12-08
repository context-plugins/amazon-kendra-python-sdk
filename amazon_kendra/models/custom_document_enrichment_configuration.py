from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .hook_configuration import HookConfiguration, HookConfigurationDict
from .inline_custom_document_enrichment_configuration import (
    InlineCustomDocumentEnrichmentConfiguration,
    InlineCustomDocumentEnrichmentConfigurationDict,
)


class CustomDocumentEnrichmentConfiguration(SdkBaseModel):
    inline_configurations: Optional[list[InlineCustomDocumentEnrichmentConfiguration]] = Field(
        default=UNSET, alias="InlineConfigurations"
    )
    """Configuration information to alter document attributes or metadata fields and content when ingesting documents
    into Amazon Kendra."""

    pre_extraction_hook_configuration: Optional[HookConfiguration] = Field(
        default=UNSET, alias="PreExtractionHookConfiguration"
    )
    post_extraction_hook_configuration: Optional[HookConfiguration] = Field(
        default=UNSET, alias="PostExtractionHookConfiguration"
    )
    role_arn: Optional[str] = Field(default=UNSET, alias="RoleArn")
    """The Amazon Resource Name (ARN) of an IAM role with permission to run PreExtractionHookConfiguration and
    PostExtractionHookConfiguration for altering document metadata and content during the document ingestion process.
    For more information, see an IAM roles for Amazon Kendra."""


class CustomDocumentEnrichmentConfigurationDict(TypedDict):
    inline_configurations: NotRequired[list[InlineCustomDocumentEnrichmentConfigurationDict]]
    pre_extraction_hook_configuration: NotRequired[HookConfigurationDict]
    post_extraction_hook_configuration: NotRequired[HookConfigurationDict]
    role_arn: NotRequired[str]
