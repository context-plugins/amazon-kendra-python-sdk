from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .member_group import MemberGroup, MemberGroupDict
from .member_user import MemberUser, MemberUserDict
from .s3_path import S3Path, S3PathDict


class GroupMembers(SdkBaseModel):
    member_groups: Optional[list[MemberGroup]] = Field(default=UNSET, alias="MemberGroups")
    """A list of users that belong to a group. This can also include sub groups. For example, the sub groups "Research",
    "Engineering", and "Sales and Marketing" all belong to the group "Company A"."""

    member_users: Optional[list[MemberUser]] = Field(default=UNSET, alias="MemberUsers")
    """A list of users that belong to a group. For example, a list of interns all belong to the "Interns" group."""

    s3_pathfor_group_members: Optional[S3Path] = Field(default=UNSET, alias="S3PathforGroupMembers")


class GroupMembersDict(TypedDict):
    member_groups: NotRequired[list[MemberGroupDict]]
    member_users: NotRequired[list[MemberUserDict]]
    s3_pathfor_group_members: NotRequired[S3PathDict]
