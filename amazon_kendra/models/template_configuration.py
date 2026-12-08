from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TemplateConfiguration(SdkBaseModel):
    template: Optional[dict[str, Any]] = Field(default=UNSET, alias="Template")
    """The template schema used for the data source, where templates schemas are supported. See Data source template
    schemas."""


class TemplateConfigurationDict(TypedDict):
    template: NotRequired[dict[str, Any]]
