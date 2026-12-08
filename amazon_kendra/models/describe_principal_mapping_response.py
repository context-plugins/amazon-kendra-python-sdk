from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .group_ordering_id_summary import GroupOrderingIdSummary, GroupOrderingIdSummaryDict


class DescribePrincipalMappingResponse(SdkBaseModel):
    index_id: Optional[str] = Field(default=UNSET, alias="IndexId")
    """Shows the identifier of the index to see information on the processing of PUT and DELETE actions for mapping
    users to their groups."""

    data_source_id: Optional[str] = Field(default=UNSET, alias="DataSourceId")
    """Shows the identifier of the data source to see information on the processing of PUT and DELETE actions for
    mapping users to their groups."""

    group_id: Optional[str] = Field(default=UNSET, alias="GroupId")
    """Shows the identifier of the group to see information on the processing of PUT and DELETE actions for mapping
    users to their groups."""

    group_ordering_id_summaries: Optional[list[GroupOrderingIdSummary]] = Field(
        default=UNSET, alias="GroupOrderingIdSummaries"
    )
    """Shows the following information on the processing of PUT and DELETE actions for mapping users to their groups:
    Status—the status can be either PROCESSING, SUCCEEDED, DELETING, DELETED, or FAILED. Last updated—the last date-time
    an action was updated. Received—the last date-time an action was received or submitted. Ordering ID—the latest
    action that should process and apply after other actions. Failure reason—the reason an action could not be
    processed."""


class DescribePrincipalMappingResponseDict(TypedDict):
    index_id: NotRequired[str]
    data_source_id: NotRequired[str]
    group_id: NotRequired[str]
    group_ordering_id_summaries: NotRequired[list[GroupOrderingIdSummaryDict]]
