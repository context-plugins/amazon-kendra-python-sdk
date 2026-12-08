from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.rank_order import RankOrderOrStr


class Relevance(SdkBaseModel):
    freshness: Optional[bool] = Field(default=UNSET, alias="Freshness")
    """Indicates that this field determines how "fresh" a document is. For example, if document 1 was created on
    November 5, and document 2 was created on October 31, document 1 is "fresher" than document 2. Only applies to DATE
    fields."""

    importance: Optional[int] = Field(default=UNSET, alias="Importance")
    """The relative importance of the field in the search. Larger numbers provide more of a boost than smaller
    numbers."""

    duration: Optional[str] = Field(default=UNSET, alias="Duration")
    """Specifies the time period that the boost applies to. For example, to make the boost apply to documents with the
    field value within the last month, you would use "2628000s". Once the field value is beyond the specified range, the
    effect of the boost drops off. The higher the importance, the faster the effect drops off. If you don't specify a
    value, the default is 3 months. The value of the field is a numeric string followed by the character "s", for
    example "86400s" for one day, or "604800s" for one week. Only applies to DATE fields."""

    rank_order: Optional[RankOrderOrStr] = Field(default=UNSET, alias="RankOrder")
    """Determines how values should be interpreted. When the RankOrder field is ASCENDING, higher numbers are better.
    For example, a document with a rating score of 10 is higher ranking than a document with a rating score of 1. When
    the RankOrder field is DESCENDING, lower numbers are better. For example, in a task tracking application, a priority
    1 task is more important than a priority 5 task. Only applies to LONG fields."""

    value_importance_map: Optional[dict[str, int]] = Field(default=UNSET, alias="ValueImportanceMap")
    """A list of values that should be given a different boost when they appear in the result list. For example, if you
    are boosting a field called "department", query terms that match the department field are boosted in the result.
    However, you can add entries from the department field to boost documents with those values higher. For example, you
    can add entries to the map with names of departments. If you add "HR",5 and "Legal",3 those departments are given
    special attention when they appear in the metadata of a document. When those terms appear they are given the
    specified importance instead of th"""


class RelevanceDict(TypedDict):
    freshness: NotRequired[bool]
    importance: NotRequired[int]
    duration: NotRequired[str]
    rank_order: NotRequired[RankOrderOrStr]
    value_importance_map: NotRequired[dict[str, int]]
