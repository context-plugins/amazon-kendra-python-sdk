from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .attribute_suggestions_describe_config import (
    AttributeSuggestionsDescribeConfig,
    AttributeSuggestionsDescribeConfigDict,
)
from .enums.mode import ModeOrStr
from .enums.status_describe_query_suggestions_config_response import StatusDescribeQuerySuggestionsConfigResponseOrStr


class DescribeQuerySuggestionsConfigResponse(SdkBaseModel):
    mode: Optional[ModeOrStr] = Field(default=UNSET, alias="Mode")
    """Whether query suggestions are currently in ENABLED mode or LEARN_ONLY mode. By default, Amazon Kendra enables
    query suggestions.LEARN_ONLY turns off query suggestions for your users. You can change the mode using the
    UpdateQuerySuggestionsConfig API."""

    status: Optional[StatusDescribeQuerySuggestionsConfigResponseOrStr] = Field(default=UNSET, alias="Status")
    """Whether the status of query suggestions settings is currently ACTIVE or UPDATING. Active means the current
    settings apply and Updating means your changed settings are in the process of applying."""

    query_log_look_back_window_in_days: Optional[int] = Field(default=UNSET, alias="QueryLogLookBackWindowInDays")
    """How recent your queries are in your query log time window (in days)."""

    include_queries_without_user_information: Optional[bool] = Field(
        default=UNSET, alias="IncludeQueriesWithoutUserInformation"
    )
    """TRUE to use all queries, otherwise use only queries that include user information to generate the query
    suggestions."""

    minimum_number_of_querying_users: Optional[int] = Field(default=UNSET, alias="MinimumNumberOfQueryingUsers")
    """The minimum number of unique users who must search a query in order for the query to be eligible to suggest to
    your users."""

    minimum_query_count: Optional[int] = Field(default=UNSET, alias="MinimumQueryCount")
    """The minimum number of times a query must be searched in order for the query to be eligible to suggest to your
    users."""

    last_suggestions_build_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastSuggestionsBuildTime")
    """The Unix timestamp when query suggestions for an index was last updated. Amazon Kendra automatically updates
    suggestions every 24 hours, after you change a setting or after you apply a block list."""

    last_clear_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastClearTime")
    """The Unix timestamp when query suggestions for an index was last cleared. After you clear suggestions, Amazon
    Kendra learns new suggestions based on new queries added to the query log from the time you cleared suggestions.
    Amazon Kendra only considers re-occurences of a query from the time you cleared suggestions."""

    total_suggestions_count: Optional[int] = Field(default=UNSET, alias="TotalSuggestionsCount")
    """The current total count of query suggestions for an index. This count can change when you update your query
    suggestions settings, if you filter out certain queries from suggestions using a block list, and as the query log
    accumulates more queries for Amazon Kendra to learn from. If the count is much lower than you expected, it could be
    because Amazon Kendra needs more queries in the query history to learn from or your current query suggestions
    settings are too strict."""

    attribute_suggestions_config: Optional[AttributeSuggestionsDescribeConfig] = Field(
        default=UNSET, alias="AttributeSuggestionsConfig"
    )


class DescribeQuerySuggestionsConfigResponseDict(TypedDict):
    mode: NotRequired[ModeOrStr]
    status: NotRequired[StatusDescribeQuerySuggestionsConfigResponseOrStr]
    query_log_look_back_window_in_days: NotRequired[int]
    include_queries_without_user_information: NotRequired[bool]
    minimum_number_of_querying_users: NotRequired[int]
    minimum_query_count: NotRequired[int]
    last_suggestions_build_time: NotRequired[RFC3339DateTime]
    last_clear_time: NotRequired[RFC3339DateTime]
    total_suggestions_count: NotRequired[int]
    attribute_suggestions_config: NotRequired[AttributeSuggestionsDescribeConfigDict]
