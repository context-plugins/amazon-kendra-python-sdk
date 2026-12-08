from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ListTagsForResourceRequest(SdkBaseModel):
    resource_arn: str = Field(alias="ResourceARN")
    """The Amazon Resource Name (ARN) of the index, FAQ, data source, or other resource to get a list of tags for. For
    example, the ARN of an index is constructed as follows: arn:aws:kendra:your-region:your-account-id:index/index-id
    For information on how to construct an ARN for all types of Amazon Kendra resources, see Resource types."""


class ListTagsForResourceRequestDict(TypedDict):
    resource_arn: str
