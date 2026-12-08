from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAwsKendraFrontendServiceThesaurusApi(str, Enum):
    """The current status of the thesaurus. When the value is ACTIVE, queries are able to use the thesaurus. If the
    Status field value is FAILED, the ErrorMessage field provides more information. If the status is
    ACTIVE_BUT_UPDATE_FAILED, it means that Amazon Kendra could not ingest the new thesaurus file. The old thesaurus
    file is still active."""

    CREATING = "CREATING"
    ACTIVE = "ACTIVE"
    DELETING = "DELETING"
    UPDATING = "UPDATING"
    ACTIVE_BUT_UPDATE_FAILED = "ACTIVE_BUT_UPDATE_FAILED"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusAwsKendraFrontendServiceThesaurusApiOrStr: TypeAlias = Annotated[
    StatusAwsKendraFrontendServiceThesaurusApi | str, open_enum_validator(StatusAwsKendraFrontendServiceThesaurusApi)
]
