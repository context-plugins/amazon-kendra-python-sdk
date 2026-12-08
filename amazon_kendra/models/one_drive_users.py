from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .s3_path import S3Path, S3PathDict


class OneDriveUsers(SdkBaseModel):
    one_drive_user_list: Optional[list[str]] = Field(default=UNSET, alias="OneDriveUserList")
    """A list of users whose documents should be indexed. Specify the user names in email format, for example,
    username@tenantdomain. If you need to index the documents of more than 10 users, use the OneDriveUserS3Path field to
    specify the location of a file containing a list of users."""

    one_drive_user_s3_path: Optional[S3Path] = Field(default=UNSET, alias="OneDriveUserS3Path")


class OneDriveUsersDict(TypedDict):
    one_drive_user_list: NotRequired[list[str]]
    one_drive_user_s3_path: NotRequired[S3PathDict]
