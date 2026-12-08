from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class DocumentAttributeValue(SdkBaseModel):
    string_value: Optional[str] = Field(default=UNSET, alias="StringValue")
    """A string, such as "department"."""

    string_list_value: Optional[list[str]] = Field(default=UNSET, alias="StringListValue")
    """A list of strings. The default maximum length or number of strings is 10."""

    long_value: Optional[int] = Field(default=UNSET, alias="LongValue")
    """A long integer value."""

    date_value: Optional[RFC3339DateTime] = Field(default=UNSET, alias="DateValue")
    """A date expressed as an ISO 8601 string. It is important for the time zone to be included in the ISO 8601
    date-time format. For example, 2012-03-25T12:30:10+01:00 is the ISO 8601 date-time format for March 25th 2012 at
    12:30PM (plus 10 seconds) in Central European Time."""


class DocumentAttributeValueDict(TypedDict):
    string_value: NotRequired[str]
    string_list_value: NotRequired[list[str]]
    long_value: NotRequired[int]
    date_value: NotRequired[RFC3339DateTime]
