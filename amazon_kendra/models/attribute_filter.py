from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .document_attribute import DocumentAttribute, DocumentAttributeDict


class AttributeFilter(SdkBaseModel):
    and_all_filters: Optional[list[AttributeFilter]] = Field(default=UNSET, alias="AndAllFilters")
    """Performs a logical AND operation on all filters that you specify."""

    or_all_filters: Optional[list[AttributeFilter]] = Field(default=UNSET, alias="OrAllFilters")
    """Performs a logical OR operation on all filters that you specify."""

    not_filter: Optional[AttributeFilter] = Field(default=UNSET, alias="NotFilter")
    equals_to: Optional[DocumentAttribute] = Field(default=UNSET, alias="EqualsTo")
    contains_all: Optional[DocumentAttribute] = Field(default=UNSET, alias="ContainsAll")
    contains_any: Optional[DocumentAttribute] = Field(default=UNSET, alias="ContainsAny")
    greater_than: Optional[DocumentAttribute] = Field(default=UNSET, alias="GreaterThan")
    greater_than_or_equals: Optional[DocumentAttribute] = Field(default=UNSET, alias="GreaterThanOrEquals")
    less_than: Optional[DocumentAttribute] = Field(default=UNSET, alias="LessThan")
    less_than_or_equals: Optional[DocumentAttribute] = Field(default=UNSET, alias="LessThanOrEquals")


class AttributeFilterDict(TypedDict):
    and_all_filters: NotRequired[list[AttributeFilterDict]]
    or_all_filters: NotRequired[list[AttributeFilterDict]]
    not_filter: NotRequired[AttributeFilterDict]
    equals_to: NotRequired[DocumentAttributeDict]
    contains_all: NotRequired[DocumentAttributeDict]
    contains_any: NotRequired[DocumentAttributeDict]
    greater_than: NotRequired[DocumentAttributeDict]
    greater_than_or_equals: NotRequired[DocumentAttributeDict]
    less_than: NotRequired[DocumentAttributeDict]
    less_than_or_equals: NotRequired[DocumentAttributeDict]
