from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribePrincipalMappingRequest(SdkBaseModel):
    index_id: str = Field(alias="IndexId")
    """The identifier of the index required to check the processing of PUT and DELETE actions for mapping users to their
    groups."""

    data_source_id: Optional[str] = Field(default=UNSET, alias="DataSourceId")
    """The identifier of the data source to check the processing of PUT and DELETE actions for mapping users to their
    groups."""

    group_id: str = Field(alias="GroupId")
    """The identifier of the group required to check the processing of PUT and DELETE actions for mapping users to their
    groups."""


class DescribePrincipalMappingRequestDict(TypedDict):
    index_id: str
    data_source_id: NotRequired[str]
    group_id: str
