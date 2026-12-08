from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_aws_kendra_frontend_service_rescore_execution_plan_api import (
    StatusAwsKendraFrontendServiceRescoreExecutionPlanApiOrStr,
)
from .kendra_ranking_capacity_units_configuration import (
    KendraRankingCapacityUnitsConfiguration,
    KendraRankingCapacityUnitsConfigurationDict,
)


class DescribeRescoreExecutionPlanResponse(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The identifier of the rescore execution plan."""

    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) of the rescore execution plan."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name for the rescore execution plan."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description for the rescore execution plan."""

    capacity_units: Optional[KendraRankingCapacityUnitsConfiguration] = Field(default=UNSET, alias="CapacityUnits")
    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedAt")
    """The Unix timestamp of when the rescore execution plan was created."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="UpdatedAt")
    """The Unix timestamp of when the rescore execution plan was last updated."""

    status: Optional[StatusAwsKendraFrontendServiceRescoreExecutionPlanApiOrStr] = Field(default=UNSET, alias="Status")
    """The current status of the rescore execution plan. When the value is ACTIVE, the rescore execution plan is ready
    for use. If the Status field value is FAILED, the ErrorMessage field contains a message that explains why."""

    error_message: Optional[str] = Field(default=UNSET, alias="ErrorMessage")
    """When the Status field value is FAILED, the ErrorMessage field contains a message that explains why."""


class DescribeRescoreExecutionPlanResponseDict(TypedDict):
    id: NotRequired[str]
    arn: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    capacity_units: NotRequired[KendraRankingCapacityUnitsConfigurationDict]
    created_at: NotRequired[RFC3339DateTime]
    updated_at: NotRequired[RFC3339DateTime]
    status: NotRequired[StatusAwsKendraFrontendServiceRescoreExecutionPlanApiOrStr]
    error_message: NotRequired[str]
