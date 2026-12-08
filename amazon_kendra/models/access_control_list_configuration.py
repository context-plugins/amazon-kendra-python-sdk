from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AccessControlListConfiguration(SdkBaseModel):
    key_path: Optional[str] = Field(default=UNSET, alias="KeyPath")
    """Path to the Amazon S3 bucket that contains the ACL files."""


class AccessControlListConfigurationDict(TypedDict):
    key_path: NotRequired[str]
