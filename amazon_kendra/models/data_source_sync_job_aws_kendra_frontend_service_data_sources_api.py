from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .data_source_sync_job_metrics import DataSourceSyncJobMetrics, DataSourceSyncJobMetricsDict
from .enums.error_code import ErrorCodeOrStr
from .enums.status_data_source_sync_job import StatusDataSourceSyncJobOrStr


class DataSourceSyncJobAwsKendraFrontendServiceDataSourcesApi(SdkBaseModel):
    execution_id: Optional[str] = Field(default=UNSET, alias="ExecutionId")
    """A identifier for the synchronization job."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartTime")
    """The Unix timestamp when the synchronization job started."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EndTime")
    """The Unix timestamp when the synchronization job completed."""

    status: Optional[StatusDataSourceSyncJobOrStr] = Field(default=UNSET, alias="Status")
    """The execution status of the synchronization job. When the Status field is set to SUCCEEDED, the synchronization
    job is done. If the status code is set to FAILED, the ErrorCode and ErrorMessage fields give you the reason for the
    failure."""

    error_message: Optional[str] = Field(default=UNSET, alias="ErrorMessage")
    """If the Status field is set to ERROR, the ErrorMessage field contains a description of the error that caused the
    synchronization to fail."""

    error_code: Optional[ErrorCodeOrStr] = Field(default=UNSET, alias="ErrorCode")
    """If the Status field is set to FAILED, the ErrorCode field indicates the reason the synchronization failed."""

    data_source_error_code: Optional[str] = Field(default=UNSET, alias="DataSourceErrorCode")
    """If the reason that the synchronization failed is due to an error with the underlying data source, this field
    contains a code that identifies the error."""

    metrics: Optional[DataSourceSyncJobMetrics] = Field(default=UNSET, alias="Metrics")


class DataSourceSyncJobAwsKendraFrontendServiceDataSourcesApiDict(TypedDict):
    execution_id: NotRequired[str]
    start_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]
    status: NotRequired[StatusDataSourceSyncJobOrStr]
    error_message: NotRequired[str]
    error_code: NotRequired[ErrorCodeOrStr]
    data_source_error_code: NotRequired[str]
    metrics: NotRequired[DataSourceSyncJobMetricsDict]
