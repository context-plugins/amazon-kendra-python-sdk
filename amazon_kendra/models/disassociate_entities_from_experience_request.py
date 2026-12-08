from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .entity_configuration import EntityConfiguration, EntityConfigurationDict


class DisassociateEntitiesFromExperienceRequest(SdkBaseModel):
    id: str = Field(alias="Id")
    """The identifier of your Amazon Kendra experience."""

    index_id: str = Field(alias="IndexId")
    """The identifier of the index for your Amazon Kendra experience."""

    entity_list: list[EntityConfiguration] = Field(alias="EntityList")
    """Lists users or groups in your IAM Identity Center identity source."""


class DisassociateEntitiesFromExperienceRequestDict(TypedDict):
    id: str
    index_id: str
    entity_list: list[EntityConfigurationDict]
