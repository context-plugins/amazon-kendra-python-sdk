from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ServerSideEncryptionConfiguration(SdkBaseModel):
    kms_key_id: Optional[str] = Field(default=UNSET, alias="KmsKeyId")
    """The identifier of the KMS key. Amazon Kendra doesn't support asymmetric keys."""


class ServerSideEncryptionConfigurationDict(TypedDict):
    kms_key_id: NotRequired[str]
