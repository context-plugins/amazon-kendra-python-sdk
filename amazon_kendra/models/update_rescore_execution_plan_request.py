from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .kendra_ranking_capacity_units_configuration import (
    KendraRankingCapacityUnitsConfiguration,
    KendraRankingCapacityUnitsConfigurationDict,
)


class UpdateRescoreExecutionPlanRequest(SdkBaseModel):
    id: str = Field(alias="Id")
    """The identifier of the rescore execution plan that you want to update."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """A new name for the rescore execution plan."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A new description for the rescore execution plan."""

    capacity_units: Optional[KendraRankingCapacityUnitsConfiguration] = Field(default=UNSET, alias="CapacityUnits")


class UpdateRescoreExecutionPlanRequestDict(TypedDict):
    id: str
    name: NotRequired[str]
    description: NotRequired[str]
    capacity_units: NotRequired[KendraRankingCapacityUnitsConfigurationDict]
