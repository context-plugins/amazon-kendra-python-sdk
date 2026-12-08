from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .access_control_configuration_summary import (
    AccessControlConfigurationSummary,
    AccessControlConfigurationSummaryDict,
)


class ListAccessControlConfigurationsResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If the response is truncated, Amazon Kendra returns this token, which you can use in the subsequent request to
    retrieve the next set of access control configurations."""

    access_control_configurations: list[AccessControlConfigurationSummary] = Field(alias="AccessControlConfigurations")
    """The details of your access control configurations."""


class ListAccessControlConfigurationsResponseDict(TypedDict):
    next_token: NotRequired[str]
    access_control_configurations: list[AccessControlConfigurationSummaryDict]
