from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.sort_order import SortOrderOrStr


class SortingConfiguration(SdkBaseModel):
    document_attribute_key: str = Field(alias="DocumentAttributeKey")
    """The name of the document attribute used to sort the response. You can use any field that has the Sortable flag
    set to true. You can also sort by any of the following built-in attributes: _category _created_at _last_updated_at
    _version _view_count"""

    sort_order: SortOrderOrStr = Field(alias="SortOrder")
    """The order that the results should be returned in. In case of ties, the relevance assigned to the result by Amazon
    Kendra is used as the tie-breaker."""


class SortingConfigurationDict(TypedDict):
    document_attribute_key: str
    sort_order: SortOrderOrStr
