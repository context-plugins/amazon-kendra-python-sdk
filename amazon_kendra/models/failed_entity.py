from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FailedEntity(SdkBaseModel):
    entity_id: Optional[str] = Field(default=UNSET, alias="EntityId")
    """The identifier of the user or group in your IAM Identity Center identity source. For example, a user ID could be
    an email."""

    error_message: Optional[str] = Field(default=UNSET, alias="ErrorMessage")
    """The reason the user or group in your IAM Identity Center identity source failed to properly configure with your
    Amazon Kendra experience."""


class FailedEntityDict(TypedDict):
    entity_id: NotRequired[str]
    error_message: NotRequired[str]
