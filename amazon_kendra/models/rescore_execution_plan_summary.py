from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_rescore_execution_plan_summary import StatusRescoreExecutionPlanSummaryOrStr


class RescoreExecutionPlanSummary(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the rescore execution plan."""

    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The identifier of the rescore execution plan."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedAt")
    """The Unix timestamp when the rescore execution plan was created."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="UpdatedAt")
    """The Unix timestamp when the rescore execution plan was last updated."""

    status: Optional[StatusRescoreExecutionPlanSummaryOrStr] = Field(default=UNSET, alias="Status")
    """The current status of the rescore execution plan. When the value is ACTIVE, the rescore execution plan is ready
    for use."""


class RescoreExecutionPlanSummaryDict(TypedDict):
    name: NotRequired[str]
    id: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    updated_at: NotRequired[RFC3339DateTime]
    status: NotRequired[StatusRescoreExecutionPlanSummaryOrStr]
