from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribute_suggestions_update_config import AttributeSuggestionsUpdateConfig, AttributeSuggestionsUpdateConfigDict
from .enums.mode_update_query_suggestions_config_request import ModeUpdateQuerySuggestionsConfigRequestOrStr


class UpdateQuerySuggestionsConfigRequest(SdkBaseModel):
    index_id: str = Field(alias="IndexId")
    """The identifier of the index with query suggestions you want to update."""

    mode: Optional[ModeUpdateQuerySuggestionsConfigRequestOrStr] = Field(default=UNSET, alias="Mode")
    """Set the mode to ENABLED or LEARN_ONLY. By default, Amazon Kendra enables query suggestions. LEARN_ONLY mode
    allows you to turn off query suggestions. You can to update this at any time. In LEARN_ONLY mode, Amazon Kendra
    continues to learn from new queries to keep suggestions up to date for when you are ready to switch to ENABLED mode
    again."""

    query_log_look_back_window_in_days: Optional[int] = Field(default=UNSET, alias="QueryLogLookBackWindowInDays")
    """How recent your queries are in your query log time window. The time window is the number of days from current day
    to past days. By default, Amazon Kendra sets this to 180."""

    include_queries_without_user_information: Optional[bool] = Field(
        default=UNSET, alias="IncludeQueriesWithoutUserInformation"
    )
    """TRUE to include queries without user information (i.e. all queries, irrespective of the user), otherwise FALSE to
    only include queries with user information. If you pass user information to Amazon Kendra along with the queries,
    you can set this flag to FALSE and instruct Amazon Kendra to only consider queries with user information. If you set
    to FALSE, Amazon Kendra only considers queries searched at least MinimumQueryCount times across
    MinimumNumberOfQueryingUsers unique users for suggestions. If you set to TRUE, Amazon Kendra ignores all user
    information and learns from all queries."""

    minimum_number_of_querying_users: Optional[int] = Field(default=UNSET, alias="MinimumNumberOfQueryingUsers")
    """The minimum number of unique users who must search a query in order for the query to be eligible to suggest to
    your users. Increasing this number might decrease the number of suggestions. However, this ensures a query is
    searched by many users and is truly popular to suggest to users. How you tune this setting depends on your specific
    needs."""

    minimum_query_count: Optional[int] = Field(default=UNSET, alias="MinimumQueryCount")
    """The the minimum number of times a query must be searched in order to be eligible to suggest to your users.
    Decreasing this number increases the number of suggestions. However, this affects the quality of suggestions as it
    sets a low bar for a query to be considered popular to suggest to users. How you tune this setting depends on your
    specific needs."""

    attribute_suggestions_config: Optional[AttributeSuggestionsUpdateConfig] = Field(
        default=UNSET, alias="AttributeSuggestionsConfig"
    )


class UpdateQuerySuggestionsConfigRequestDict(TypedDict):
    index_id: str
    mode: NotRequired[ModeUpdateQuerySuggestionsConfigRequestOrStr]
    query_log_look_back_window_in_days: NotRequired[int]
    include_queries_without_user_information: NotRequired[bool]
    minimum_number_of_querying_users: NotRequired[int]
    minimum_query_count: NotRequired[int]
    attribute_suggestions_config: NotRequired[AttributeSuggestionsUpdateConfigDict]
