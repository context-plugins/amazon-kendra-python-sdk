from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .document_attribute_condition import DocumentAttributeCondition, DocumentAttributeConditionDict


class HookConfiguration(SdkBaseModel):
    invocation_condition: Optional[DocumentAttributeCondition] = Field(default=UNSET, alias="InvocationCondition")
    lambda_arn: str = Field(alias="LambdaArn")
    """The Amazon Resource Name (ARN) of an IAM role with permission to run a Lambda function during ingestion. For more
    information, see an IAM roles for Amazon Kendra."""

    s3_bucket: str = Field(alias="S3Bucket")
    """Stores the original, raw documents or the structured, parsed documents before and after altering them. For more
    information, see Data contracts for Lambda functions."""


class HookConfigurationDict(TypedDict):
    invocation_condition: NotRequired[DocumentAttributeConditionDict]
    lambda_arn: str
    s3_bucket: str
