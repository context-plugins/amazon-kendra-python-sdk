from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .additional_result_attribute_value import AdditionalResultAttributeValue, AdditionalResultAttributeValueDict


class AdditionalResultAttribute(SdkBaseModel):
    key: str = Field(alias="Key")
    """The key that identifies the attribute."""

    value_type: Literal["TEXT_WITH_HIGHLIGHTS_VALUE"] = Field(default="TEXT_WITH_HIGHLIGHTS_VALUE", alias="ValueType")
    """The data type of the Value property."""

    value: AdditionalResultAttributeValue = Field(alias="Value")


class AdditionalResultAttributeDict(TypedDict):
    key: str
    value_type: Literal["TEXT_WITH_HIGHLIGHTS_VALUE"]
    value: AdditionalResultAttributeValueDict
