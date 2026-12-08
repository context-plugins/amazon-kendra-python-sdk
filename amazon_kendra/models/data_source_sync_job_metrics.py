from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DataSourceSyncJobMetrics(SdkBaseModel):
    documents_added: Optional[str] = Field(default=UNSET, alias="DocumentsAdded")
    """The number of documents added from the data source up to now in the data source sync."""

    documents_modified: Optional[str] = Field(default=UNSET, alias="DocumentsModified")
    """The number of documents modified in the data source up to now in the data source sync run."""

    documents_deleted: Optional[str] = Field(default=UNSET, alias="DocumentsDeleted")
    """The number of documents deleted from the data source up to now in the data source sync run."""

    documents_failed: Optional[str] = Field(default=UNSET, alias="DocumentsFailed")
    """The number of documents that failed to sync from the data source up to now in the data source sync run."""

    documents_scanned: Optional[str] = Field(default=UNSET, alias="DocumentsScanned")
    """The current number of documents crawled by the current sync job in the data source."""


class DataSourceSyncJobMetricsDict(TypedDict):
    documents_added: NotRequired[str]
    documents_modified: NotRequired[str]
    documents_deleted: NotRequired[str]
    documents_failed: NotRequired[str]
    documents_scanned: NotRequired[str]
