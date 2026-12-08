from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Correction(SdkBaseModel):
    begin_offset: Optional[int] = Field(default=UNSET, alias="BeginOffset")
    """The zero-based location in the response string or text where the corrected word starts."""

    end_offset: Optional[int] = Field(default=UNSET, alias="EndOffset")
    """The zero-based location in the response string or text where the corrected word ends."""

    term: Optional[str] = Field(default=UNSET, alias="Term")
    """The string or text of a misspelled word in a query."""

    corrected_term: Optional[str] = Field(default=UNSET, alias="CorrectedTerm")
    """The string or text of a corrected misspelled word in a query."""


class CorrectionDict(TypedDict):
    begin_offset: NotRequired[int]
    end_offset: NotRequired[int]
    term: NotRequired[str]
    corrected_term: NotRequired[str]
