from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UntagResourceRequest(SdkBaseModel):
    resource_arn: str = Field(alias="ResourceARN")
    """The Amazon Resource Name (ARN) of the index, FAQ, data source, or other resource to remove a tag. For example,
    the ARN of an index is constructed as follows: arn:aws:kendra:your-region:your-account-id:index/index-id For
    information on how to construct an ARN for all types of Amazon Kendra resources, see Resource types."""

    tag_keys: list[str] = Field(alias="TagKeys")
    """A list of tag keys to remove from the index, FAQ, data source, or other resource. If a tag key doesn't exist for
    the resource, it is ignored."""


class UntagResourceRequestDict(TypedDict):
    resource_arn: str
    tag_keys: list[str]
