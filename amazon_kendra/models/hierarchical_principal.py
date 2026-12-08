from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .principal import Principal, PrincipalDict


class HierarchicalPrincipal(SdkBaseModel):
    principal_list: list[Principal] = Field(alias="PrincipalList")
    """A list of principal lists that define the hierarchy for which documents users should have access to. Each
    hierarchical list specifies which user or group has allow or deny access for each document."""


class HierarchicalPrincipalDict(TypedDict):
    principal_list: list[PrincipalDict]
