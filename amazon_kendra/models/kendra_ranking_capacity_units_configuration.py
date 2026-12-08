from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class KendraRankingCapacityUnitsConfiguration(SdkBaseModel):
    rescore_capacity_units: int = Field(alias="RescoreCapacityUnits")
    """The amount of extra capacity for your rescore execution plan. A single extra capacity unit for a rescore
    execution plan provides 0.01 rescore requests per second. You can add up to 1000 extra capacity units."""


class KendraRankingCapacityUnitsConfigurationDict(TypedDict):
    rescore_capacity_units: int
