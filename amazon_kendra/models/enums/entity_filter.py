from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EntityFilter(str, Enum):
    WIKI = "wiki"
    BLOG = "blog"
    DOCUMENT_LIBRARY = "documentLibrary"

    __str__ = str.__str__


EntityFilterOrStr: TypeAlias = Annotated[EntityFilter | str, open_enum_validator(EntityFilter)]
