from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .entity_persona_configuration import EntityPersonaConfiguration, EntityPersonaConfigurationDict


class AssociatePersonasToEntitiesRequest(SdkBaseModel):
    id: str = Field(alias="Id")
    """The identifier of your Amazon Kendra experience."""

    index_id: str = Field(alias="IndexId")
    """The identifier of the index for your Amazon Kendra experience."""

    personas: list[EntityPersonaConfiguration] = Field(alias="Personas")
    """The personas that define the specific permissions of users or groups in your IAM Identity Center identity source.
    The available personas or access roles are Owner and Viewer. For more information on these personas, see Providing
    access to your search page."""


class AssociatePersonasToEntitiesRequestDict(TypedDict):
    id: str
    index_id: str
    personas: list[EntityPersonaConfigurationDict]
