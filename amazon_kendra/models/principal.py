from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.access import AccessOrStr
from .enums.type import TypeOrStr


class Principal(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the user or group."""

    type_: TypeOrStr = Field(alias="Type")
    """The type of principal."""

    access: AccessOrStr = Field(alias="Access")
    """Whether to allow or deny document access to the principal."""

    data_source_id: Optional[str] = Field(default=UNSET, alias="DataSourceId")
    """The identifier of the data source the principal should access documents from."""


class PrincipalDict(TypedDict):
    name: str
    type_: TypeOrStr
    access: AccessOrStr
    data_source_id: NotRequired[str]
