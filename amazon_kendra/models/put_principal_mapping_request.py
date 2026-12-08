from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .group_members import GroupMembers, GroupMembersDict


class PutPrincipalMappingRequest(SdkBaseModel):
    index_id: str = Field(alias="IndexId")
    """The identifier of the index you want to map users to their groups."""

    data_source_id: Optional[str] = Field(default=UNSET, alias="DataSourceId")
    """The identifier of the data source you want to map users to their groups. This is useful if a group is tied to
    multiple data sources, but you only want the group to access documents of a certain data source. For example, the
    groups "Research", "Engineering", and "Sales and Marketing" are all tied to the company's documents stored in the
    data sources Confluence and Salesforce. However, "Sales and Marketing" team only needs access to customer-related
    documents stored in Salesforce."""

    group_id: str = Field(alias="GroupId")
    """The identifier of the group you want to map its users to."""

    group_members: GroupMembers = Field(alias="GroupMembers")
    ordering_id: Optional[int] = Field(default=UNSET, alias="OrderingId")
    """The timestamp identifier you specify to ensure Amazon Kendra doesn't override the latest PUT action with previous
    actions. The highest number ID, which is the ordering ID, is the latest action you want to process and apply on top
    of other actions with lower number IDs. This prevents previous actions with lower number IDs from possibly
    overriding the latest action. The ordering ID can be the Unix time of the last update you made to a group members
    list. You would then provide this list when calling PutPrincipalMapping. This ensures your PUT action for that
    updated group with the latest members"""

    role_arn: Optional[str] = Field(default=UNSET, alias="RoleArn")
    """The Amazon Resource Name (ARN) of an IAM role that has access to the S3 file that contains your list of users
    that belong to a group. For more information, see IAM roles for Amazon Kendra."""


class PutPrincipalMappingRequestDict(TypedDict):
    index_id: str
    data_source_id: NotRequired[str]
    group_id: str
    group_members: GroupMembersDict
    ordering_id: NotRequired[int]
    role_arn: NotRequired[str]
