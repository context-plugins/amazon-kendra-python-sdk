from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SpellCorrectionConfiguration(SdkBaseModel):
    include_query_spell_check_suggestions: bool = Field(alias="IncludeQuerySpellCheckSuggestions")
    """TRUE to suggest spell corrections for queries."""


class SpellCorrectionConfigurationDict(TypedDict):
    include_query_spell_check_suggestions: bool
