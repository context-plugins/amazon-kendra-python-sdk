from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_aws_kendra_frontend_service_indexes_api import TypeAwsKendraFrontendServiceIndexesApiOrStr
from .relevance import Relevance, RelevanceDict
from .search import Search, SearchDict


class DocumentMetadataConfiguration(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the index field."""

    type_: TypeAwsKendraFrontendServiceIndexesApiOrStr = Field(alias="Type")
    """The data type of the index field."""

    relevance: Optional[Relevance] = Field(default=UNSET, alias="Relevance")
    search: Optional[Search] = Field(default=UNSET, alias="Search")


class DocumentMetadataConfigurationDict(TypedDict):
    name: str
    type_: TypeAwsKendraFrontendServiceIndexesApiOrStr
    relevance: NotRequired[RelevanceDict]
    search: NotRequired[SearchDict]
