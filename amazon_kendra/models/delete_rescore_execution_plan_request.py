from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteRescoreExecutionPlanRequest(SdkBaseModel):
    id: str = Field(alias="Id")
    """The identifier of the rescore execution plan that you want to delete."""


class DeleteRescoreExecutionPlanRequestDict(TypedDict):
    id: str
