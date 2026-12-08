from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ContentSourceConfiguration(SdkBaseModel):
    data_source_ids: Optional[list[str]] = Field(default=UNSET, alias="DataSourceIds")
    """The identifier of the data sources you want to use for your Amazon Kendra experience."""

    faq_ids: Optional[list[str]] = Field(default=UNSET, alias="FaqIds")
    """The identifier of the FAQs that you want to use for your Amazon Kendra experience."""

    direct_put_content: Optional[bool] = Field(default=UNSET, alias="DirectPutContent")
    """TRUE to use documents you indexed directly using the BatchPutDocument API."""


class ContentSourceConfigurationDict(TypedDict):
    data_source_ids: NotRequired[list[str]]
    faq_ids: NotRequired[list[str]]
    direct_put_content: NotRequired[bool]
