from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeRescoreExecutionPlanRequest(SdkBaseModel):
    id: str = Field(alias="Id")
    """The identifier of the rescore execution plan that you want to get information on."""


class DescribeRescoreExecutionPlanRequestDict(TypedDict):
    id: str
