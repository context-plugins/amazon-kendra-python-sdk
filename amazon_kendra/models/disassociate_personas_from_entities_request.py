from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DisassociatePersonasFromEntitiesRequest(SdkBaseModel):
    id: str = Field(alias="Id")
    """The identifier of your Amazon Kendra experience."""

    index_id: str = Field(alias="IndexId")
    """The identifier of the index for your Amazon Kendra experience."""

    entity_ids: list[str] = Field(alias="EntityIds")
    """The identifiers of users or groups in your IAM Identity Center identity source. For example, user IDs could be
    user emails."""


class DisassociatePersonasFromEntitiesRequestDict(TypedDict):
    id: str
    index_id: str
    entity_ids: list[str]
