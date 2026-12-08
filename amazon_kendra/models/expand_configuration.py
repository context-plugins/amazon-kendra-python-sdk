from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ExpandConfiguration(SdkBaseModel):
    max_result_items_to_expand: Optional[int] = Field(default=UNSET, alias="MaxResultItemsToExpand")
    """The number of collapsed search result groups to expand. If you set this value to 10, for example, only the first
    10 out of 100 result groups will have expand functionality."""

    max_expanded_results_per_item: Optional[int] = Field(default=UNSET, alias="MaxExpandedResultsPerItem")
    """The number of expanded results to show per collapsed primary document. For instance, if you set this value to 3,
    then at most 3 results per collapsed group will be displayed."""


class ExpandConfigurationDict(TypedDict):
    max_result_items_to_expand: NotRequired[int]
    max_expanded_results_per_item: NotRequired[int]
