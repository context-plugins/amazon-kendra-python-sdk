from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListGroupsOlderThanOrderingIdRequest(SdkBaseModel):
    index_id: str = Field(alias="IndexId")
    """The identifier of the index for getting a list of groups mapped to users before a given ordering or timestamp
    identifier."""

    data_source_id: Optional[str] = Field(default=UNSET, alias="DataSourceId")
    """The identifier of the data source for getting a list of groups mapped to users before a given ordering timestamp
    identifier."""

    ordering_id: int = Field(alias="OrderingId")
    """The timestamp identifier used for the latest PUT or DELETE action for mapping users to their groups."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If the previous response was incomplete (because there is more data to retrieve), Amazon Kendra returns a
    pagination token in the response. You can use this pagination token to retrieve the next set of groups that are
    mapped to users before a given ordering or timestamp identifier."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of returned groups that are mapped to users before a given ordering or timestamp
    identifier."""


class ListGroupsOlderThanOrderingIdRequestDict(TypedDict):
    index_id: str
    data_source_id: NotRequired[str]
    ordering_id: int
    next_token: NotRequired[str]
    max_results: NotRequired[int]
