from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.persona import PersonaOrStr


class PersonasSummary(SdkBaseModel):
    entity_id: Optional[str] = Field(default=UNSET, alias="EntityId")
    """The identifier of a user or group in your IAM Identity Center identity source. For example, a user ID could be an
    email."""

    persona: Optional[PersonaOrStr] = Field(default=UNSET, alias="Persona")
    """The persona that defines the specific permissions of the user or group in your IAM Identity Center identity
    source. The available personas or access roles are Owner and Viewer. For more information on these personas, see
    Providing access to your search page."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedAt")
    """The Unix timestamp when the summary information was created."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="UpdatedAt")
    """The Unix timestamp when the summary information was last updated."""


class PersonasSummaryDict(TypedDict):
    entity_id: NotRequired[str]
    persona: NotRequired[PersonaOrStr]
    created_at: NotRequired[RFC3339DateTime]
    updated_at: NotRequired[RFC3339DateTime]
