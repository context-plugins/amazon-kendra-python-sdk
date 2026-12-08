from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .hierarchical_principal import HierarchicalPrincipal, HierarchicalPrincipalDict
from .principal import Principal, PrincipalDict


class CreateAccessControlConfigurationRequest(SdkBaseModel):
    index_id: str = Field(alias="IndexId")
    """The identifier of the index to create an access control configuration for your documents."""

    name: str = Field(alias="Name")
    """A name for the access control configuration."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description for the access control configuration."""

    access_control_list: Optional[list[Principal]] = Field(default=UNSET, alias="AccessControlList")
    """Information on principals (users and/or groups) and which documents they should have access to. This is useful
    for user context filtering, where search results are filtered based on the user or their group access to
    documents."""

    hierarchical_access_control_list: Optional[list[HierarchicalPrincipal]] = Field(
        default=UNSET, alias="HierarchicalAccessControlList"
    )
    """The list of principal lists that define the hierarchy for which documents users should have access to."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A token that you provide to identify the request to create an access control configuration. Multiple calls to the
    CreateAccessControlConfiguration API with the same client token will create only one access control
    configuration."""


class CreateAccessControlConfigurationRequestDict(TypedDict):
    index_id: str
    name: str
    description: NotRequired[str]
    access_control_list: NotRequired[list[PrincipalDict]]
    hierarchical_access_control_list: NotRequired[list[HierarchicalPrincipalDict]]
    client_token: NotRequired[str]
