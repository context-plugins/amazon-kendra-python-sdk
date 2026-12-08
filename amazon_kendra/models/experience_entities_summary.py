from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .entity_display_data import EntityDisplayData, EntityDisplayDataDict
from .enums.entity_type_experience_entities_summary import EntityTypeExperienceEntitiesSummaryOrStr


class ExperienceEntitiesSummary(SdkBaseModel):
    entity_id: Optional[str] = Field(default=UNSET, alias="EntityId")
    """The identifier of a user or group in your IAM Identity Center identity source. For example, a user ID could be an
    email."""

    entity_type: Optional[EntityTypeExperienceEntitiesSummaryOrStr] = Field(default=UNSET, alias="EntityType")
    """Shows the type as User or Group."""

    display_data: Optional[EntityDisplayData] = Field(default=UNSET, alias="DisplayData")


class ExperienceEntitiesSummaryDict(TypedDict):
    entity_id: NotRequired[str]
    entity_type: NotRequired[EntityTypeExperienceEntitiesSummaryOrStr]
    display_data: NotRequired[EntityDisplayDataDict]
