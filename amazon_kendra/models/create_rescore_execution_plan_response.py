from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateRescoreExecutionPlanResponse(SdkBaseModel):
    id: str = Field(alias="Id")
    """The identifier of the rescore execution plan."""

    arn: str = Field(alias="Arn")
    """The Amazon Resource Name (ARN) of the rescore execution plan."""


class CreateRescoreExecutionPlanResponseDict(TypedDict):
    id: str
    arn: str
