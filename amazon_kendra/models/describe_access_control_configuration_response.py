from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .hierarchical_principal import HierarchicalPrincipal, HierarchicalPrincipalDict
from .principal import Principal, PrincipalDict


class DescribeAccessControlConfigurationResponse(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name for the access control configuration."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description for the access control configuration."""

    error_message: Optional[str] = Field(default=UNSET, alias="ErrorMessage")
    """The error message containing details if there are issues processing the access control configuration."""

    access_control_list: Optional[list[Principal]] = Field(default=UNSET, alias="AccessControlList")
    """Information on principals (users and/or groups) and which documents they should have access to. This is useful
    for user context filtering, where search results are filtered based on the user or their group access to
    documents."""

    hierarchical_access_control_list: Optional[list[HierarchicalPrincipal]] = Field(
        default=UNSET, alias="HierarchicalAccessControlList"
    )
    """The list of principal lists that define the hierarchy for which documents users should have access to."""


class DescribeAccessControlConfigurationResponseDict(TypedDict):
    name: str
    description: NotRequired[str]
    error_message: NotRequired[str]
    access_control_list: NotRequired[list[PrincipalDict]]
    hierarchical_access_control_list: NotRequired[list[HierarchicalPrincipalDict]]
