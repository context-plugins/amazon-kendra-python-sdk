from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.missing_attribute_key_strategy import MissingAttributeKeyStrategyOrStr
from .expand_configuration import ExpandConfiguration, ExpandConfigurationDict
from .sorting_configuration import SortingConfiguration, SortingConfigurationDict


class CollapseConfiguration(SdkBaseModel):
    document_attribute_key: str = Field(alias="DocumentAttributeKey")
    """The document attribute used to group search results. You can use any attribute that has the Sortable flag set to
    true. You can also sort by any of the following built-in attributes:"_category","_created_at", "_last_updated_at",
    "_version", "_view_count"."""

    sorting_configurations: Optional[list[SortingConfiguration]] = Field(default=UNSET, alias="SortingConfigurations")
    """A prioritized list of document attributes/fields that determine the primary document among those in a collapsed
    group."""

    missing_attribute_key_strategy: Optional[MissingAttributeKeyStrategyOrStr] = Field(
        default=UNSET, alias="MissingAttributeKeyStrategy"
    )
    """Specifies the behavior for documents without a value for the collapse attribute. Amazon Kendra offers three
    customization options: Choose to COLLAPSE all documents with null or missing values in one group. This is the
    default configuration. Choose to IGNORE documents with null or missing values. Ignored documents will not appear in
    query results. Choose to EXPAND each document with a null or missing value into a group of its own."""

    expand: Optional[bool] = Field(default=UNSET, alias="Expand")
    """Specifies whether to expand the collapsed results."""

    expand_configuration: Optional[ExpandConfiguration] = Field(default=UNSET, alias="ExpandConfiguration")


class CollapseConfigurationDict(TypedDict):
    document_attribute_key: str
    sorting_configurations: NotRequired[list[SortingConfigurationDict]]
    missing_attribute_key_strategy: NotRequired[MissingAttributeKeyStrategyOrStr]
    expand: NotRequired[bool]
    expand_configuration: NotRequired[ExpandConfigurationDict]
