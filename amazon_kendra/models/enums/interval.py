from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Interval(str, Enum):
    """The time interval or time window to get search metrics data. The time interval uses the time zone of your index.
    You can view data in the following time windows: THIS_WEEK: The current week, starting on the Sunday and ending on
    the day before the current date. ONE_WEEK_AGO: The previous week, starting on the Sunday and ending on the following
    Saturday. TWO_WEEKS_AGO: The week before the previous week, starting on the Sunday and ending on the following
    Saturday. THIS_MONTH: The current month, starting on the first day of the month and ending on the day before the
    current date. ONE_MONTH_AGO: Th"""

    THIS_MONTH = "THIS_MONTH"
    THIS_WEEK = "THIS_WEEK"
    ONE_WEEK_AGO = "ONE_WEEK_AGO"
    TWO_WEEKS_AGO = "TWO_WEEKS_AGO"
    ONE_MONTH_AGO = "ONE_MONTH_AGO"
    TWO_MONTHS_AGO = "TWO_MONTHS_AGO"

    __str__ = str.__str__


IntervalOrStr: TypeAlias = Annotated[Interval | str, open_enum_validator(Interval)]
