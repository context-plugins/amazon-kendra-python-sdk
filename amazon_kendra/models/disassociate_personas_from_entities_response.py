from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .failed_entity import FailedEntity, FailedEntityDict


class DisassociatePersonasFromEntitiesResponse(SdkBaseModel):
    failed_entity_list: Optional[list[FailedEntity]] = Field(default=UNSET, alias="FailedEntityList")
    """Lists the users or groups in your IAM Identity Center identity source that failed to properly remove access to
    your Amazon Kendra experience."""


class DisassociatePersonasFromEntitiesResponseDict(TypedDict):
    failed_entity_list: NotRequired[list[FailedEntityDict]]
