from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .s3_path import S3Path, S3PathDict


class OnPremiseConfiguration(SdkBaseModel):
    host_url: str = Field(alias="HostUrl")
    """The GitHub host URL or API endpoint URL. For example, https://on-prem-host-url/api/v3/"""

    organization_name: str = Field(alias="OrganizationName")
    """The name of the organization of the GitHub Enterprise Server (on-premises) account you want to connect to. You
    can find your organization name by logging into GitHub desktop and selecting Your organizations under your profile
    picture dropdown."""

    ssl_certificate_s3_path: S3Path = Field(alias="SslCertificateS3Path")


class OnPremiseConfigurationDict(TypedDict):
    host_url: str
    organization_name: str
    ssl_certificate_s3_path: S3PathDict
