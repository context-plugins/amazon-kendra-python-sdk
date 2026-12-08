from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .kendra_ranking_capacity_units_configuration import (
    KendraRankingCapacityUnitsConfiguration,
    KendraRankingCapacityUnitsConfigurationDict,
)
from .kendra_ranking_tag import KendraRankingTag, KendraRankingTagDict


class CreateRescoreExecutionPlanRequest(SdkBaseModel):
    name: str = Field(alias="Name")
    """A name for the rescore execution plan."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description for the rescore execution plan."""

    capacity_units: Optional[KendraRankingCapacityUnitsConfiguration] = Field(default=UNSET, alias="CapacityUnits")
    tags: Optional[list[KendraRankingTag]] = Field(default=UNSET, alias="Tags")
    """A list of key-value pairs that identify or categorize your rescore execution plan. You can also use tags to help
    control access to the rescore execution plan. Tag keys and values can consist of Unicode letters, digits, white
    space, and any of the following symbols: _ . : / = + - @."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A token that you provide to identify the request to create a rescore execution plan. Multiple calls to the
    CreateRescoreExecutionPlanRequest API with the same client token will create only one rescore execution plan."""


class CreateRescoreExecutionPlanRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    capacity_units: NotRequired[KendraRankingCapacityUnitsConfigurationDict]
    tags: NotRequired[list[KendraRankingTagDict]]
    client_token: NotRequired[str]
