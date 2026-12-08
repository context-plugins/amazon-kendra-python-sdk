from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.included_state import IncludedStateOrStr
from .salesforce_custom_knowledge_article_type_configuration import (
    SalesforceCustomKnowledgeArticleTypeConfiguration,
    SalesforceCustomKnowledgeArticleTypeConfigurationDict,
)
from .salesforce_standard_knowledge_article_type_configuration import (
    SalesforceStandardKnowledgeArticleTypeConfiguration,
    SalesforceStandardKnowledgeArticleTypeConfigurationDict,
)


class SalesforceKnowledgeArticleConfiguration(SdkBaseModel):
    included_states: list[IncludedStateOrStr] = Field(alias="IncludedStates")
    """Specifies the document states that should be included when Amazon Kendra indexes knowledge articles. You must
    specify at least one state."""

    standard_knowledge_article_type_configuration: Optional[
        SalesforceStandardKnowledgeArticleTypeConfiguration
    ] = Field(default=UNSET, alias="StandardKnowledgeArticleTypeConfiguration")
    custom_knowledge_article_type_configurations: Optional[
        list[SalesforceCustomKnowledgeArticleTypeConfiguration]
    ] = Field(default=UNSET, alias="CustomKnowledgeArticleTypeConfigurations")
    """Configuration information for custom Salesforce knowledge articles."""


class SalesforceKnowledgeArticleConfigurationDict(TypedDict):
    included_states: list[IncludedStateOrStr]
    standard_knowledge_article_type_configuration: NotRequired[SalesforceStandardKnowledgeArticleTypeConfigurationDict]
    custom_knowledge_article_type_configurations: NotRequired[
        list[SalesforceCustomKnowledgeArticleTypeConfigurationDict]
    ]
