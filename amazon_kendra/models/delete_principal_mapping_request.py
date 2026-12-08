from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeletePrincipalMappingRequest(SdkBaseModel):
    index_id: str = Field(alias="IndexId")
    """The identifier of the index you want to delete a group from."""

    data_source_id: Optional[str] = Field(default=UNSET, alias="DataSourceId")
    """The identifier of the data source you want to delete a group from. A group can be tied to multiple data sources.
    You can delete a group from accessing documents in a certain data source. For example, the groups "Research",
    "Engineering", and "Sales and Marketing" are all tied to the company's documents stored in the data sources
    Confluence and Salesforce. You want to delete "Research" and "Engineering" groups from Salesforce, so that these
    groups cannot access customer-related documents stored in Salesforce. Only "Sales and Marketing" should access
    documents in the Salesforce data source."""

    group_id: str = Field(alias="GroupId")
    """The identifier of the group you want to delete."""

    ordering_id: Optional[int] = Field(default=UNSET, alias="OrderingId")
    """The timestamp identifier you specify to ensure Amazon Kendra does not override the latest DELETE action with
    previous actions. The highest number ID, which is the ordering ID, is the latest action you want to process and
    apply on top of other actions with lower number IDs. This prevents previous actions with lower number IDs from
    possibly overriding the latest action. The ordering ID can be the Unix time of the last update you made to a group
    members list. You would then provide this list when calling PutPrincipalMapping. This ensures your DELETE action for
    that updated group with the latest m"""


class DeletePrincipalMappingRequestDict(TypedDict):
    index_id: str
    data_source_id: NotRequired[str]
    group_id: str
    ordering_id: NotRequired[int]
