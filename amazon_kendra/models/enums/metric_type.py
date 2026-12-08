from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MetricType(str, Enum):
    """The metric you want to retrieve. You can specify only one metric per call. For more information about the metrics
    you can view, see Gaining insights with search analytics."""

    QUERIES_BY_COUNT = "QUERIES_BY_COUNT"
    QUERIES_BY_ZERO_CLICK_RATE = "QUERIES_BY_ZERO_CLICK_RATE"
    QUERIES_BY_ZERO_RESULT_RATE = "QUERIES_BY_ZERO_RESULT_RATE"
    DOCS_BY_CLICK_COUNT = "DOCS_BY_CLICK_COUNT"
    AGG_QUERY_DOC_METRICS = "AGG_QUERY_DOC_METRICS"
    TREND_QUERY_DOC_METRICS = "TREND_QUERY_DOC_METRICS"

    __str__ = str.__str__


MetricTypeOrStr: TypeAlias = Annotated[MetricType | str, open_enum_validator(MetricType)]
