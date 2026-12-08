from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .tag_model import TagModel, TagModelDict


class TagResourceRequest(SdkBaseModel):
    resource_arn: str = Field(alias="ResourceARN")
    """The Amazon Resource Name (ARN) of the index, FAQ, data source, or other resource to add a tag. For example, the
    ARN of an index is constructed as follows: arn:aws:kendra:your-region:your-account-id:index/index-id For information
    on how to construct an ARN for all types of Amazon Kendra resources, see Resource types."""

    tags: list[TagModel] = Field(alias="Tags")
    """A list of tag keys to add to the index, FAQ, data source, or other resource. If a tag already exists, the
    existing value is replaced with the new value."""


class TagResourceRequestDict(TypedDict):
    resource_arn: str
    tags: list[TagModelDict]
