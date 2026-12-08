from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DataSourceVpcConfiguration(SdkBaseModel):
    subnet_ids: list[str] = Field(alias="SubnetIds")
    """A list of identifiers for subnets within your Amazon VPC. The subnets should be able to connect to each other in
    the VPC, and they should have outgoing access to the Internet through a NAT device."""

    security_group_ids: list[str] = Field(alias="SecurityGroupIds")
    """A list of identifiers of security groups within your Amazon VPC. The security groups should enable Amazon Kendra
    to connect to the data source."""


class DataSourceVpcConfigurationDict(TypedDict):
    subnet_ids: list[str]
    security_group_ids: list[str]
