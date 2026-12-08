from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.persona import PersonaOrStr


class EntityPersonaConfiguration(SdkBaseModel):
    entity_id: str = Field(alias="EntityId")
    """The identifier of a user or group in your IAM Identity Center identity source. For example, a user ID could be an
    email."""

    persona: PersonaOrStr = Field(alias="Persona")
    """The persona that defines the specific permissions of the user or group in your IAM Identity Center identity
    source. The available personas or access roles are Owner and Viewer. For more information on these personas, see
    Providing access to your search page."""


class EntityPersonaConfigurationDict(TypedDict):
    entity_id: str
    persona: PersonaOrStr
