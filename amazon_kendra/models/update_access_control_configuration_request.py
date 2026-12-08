from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .hierarchical_principal import HierarchicalPrincipal, HierarchicalPrincipalDict
from .principal import Principal, PrincipalDict


class UpdateAccessControlConfigurationRequest(SdkBaseModel):
    index_id: str = Field(alias="IndexId")
    """The identifier of the index for an access control configuration."""

    id: str = Field(alias="Id")
    """The identifier of the access control configuration you want to update."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """A new name for the access control configuration."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A new description for the access control configuration."""

    access_control_list: Optional[list[Principal]] = Field(default=UNSET, alias="AccessControlList")
    """Information you want to update on principals (users and/or groups) and which documents they should have access
    to. This is useful for user context filtering, where search results are filtered based on the user or their group
    access to documents."""

    hierarchical_access_control_list: Optional[list[HierarchicalPrincipal]] = Field(
        default=UNSET, alias="HierarchicalAccessControlList"
    )
    """The updated list of principal lists that define the hierarchy for which documents users should have access to."""


class UpdateAccessControlConfigurationRequestDict(TypedDict):
    index_id: str
    id: str
    name: NotRequired[str]
    description: NotRequired[str]
    access_control_list: NotRequired[list[PrincipalDict]]
    hierarchical_access_control_list: NotRequired[list[HierarchicalPrincipalDict]]
