from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_source_sync_job_metric_target import DataSourceSyncJobMetricTarget, DataSourceSyncJobMetricTargetDict


class BatchDeleteDocumentRequest(SdkBaseModel):
    index_id: str = Field(alias="IndexId")
    """The identifier of the index that contains the documents to delete."""

    document_id_list: list[str] = Field(alias="DocumentIdList")
    """One or more identifiers for documents to delete from the index."""

    data_source_sync_job_metric_target: Optional[DataSourceSyncJobMetricTarget] = Field(
        default=UNSET, alias="DataSourceSyncJobMetricTarget"
    )


class BatchDeleteDocumentRequestDict(TypedDict):
    index_id: str
    document_id_list: list[str]
    data_source_sync_job_metric_target: NotRequired[DataSourceSyncJobMetricTargetDict]
