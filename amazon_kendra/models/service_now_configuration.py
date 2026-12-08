from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.authentication_type_service_now_configuration import AuthenticationTypeServiceNowConfigurationOrStr
from .enums.service_now_build_version import ServiceNowBuildVersionOrStr
from .service_now_knowledge_article_configuration import (
    ServiceNowKnowledgeArticleConfiguration,
    ServiceNowKnowledgeArticleConfigurationDict,
)
from .service_now_service_catalog_configuration import (
    ServiceNowServiceCatalogConfiguration,
    ServiceNowServiceCatalogConfigurationDict,
)


class ServiceNowConfiguration(SdkBaseModel):
    host_url: str = Field(alias="HostUrl")
    """The ServiceNow instance that the data source connects to. The host endpoint should look like the following:
    {instance}.service-now.com."""

    secret_arn: str = Field(alias="SecretArn")
    """The Amazon Resource Name (ARN) of the Secrets Manager secret that contains the user name and password required to
    connect to the ServiceNow instance. You can also provide OAuth authentication credentials of user name, password,
    client ID, and client secret. For more information, see Using a ServiceNow data source."""

    service_now_build_version: ServiceNowBuildVersionOrStr = Field(alias="ServiceNowBuildVersion")
    """The identifier of the release that the ServiceNow host is running. If the host is not running the LONDON release,
    use OTHERS."""

    knowledge_article_configuration: Optional[ServiceNowKnowledgeArticleConfiguration] = Field(
        default=UNSET, alias="KnowledgeArticleConfiguration"
    )
    service_catalog_configuration: Optional[ServiceNowServiceCatalogConfiguration] = Field(
        default=UNSET, alias="ServiceCatalogConfiguration"
    )
    authentication_type: Optional[AuthenticationTypeServiceNowConfigurationOrStr] = Field(
        default=UNSET, alias="AuthenticationType"
    )
    """The type of authentication used to connect to the ServiceNow instance. If you choose HTTP_BASIC, Amazon Kendra is
    authenticated using the user name and password provided in the Secrets Manager secret in the SecretArn field. If you
    choose OAUTH2, Amazon Kendra is authenticated using the credentials of client ID, client secret, user name and
    password. When you use OAUTH2 authentication, you must generate a token and a client secret using the ServiceNow
    console. For more information, see Using a ServiceNow data source."""


class ServiceNowConfigurationDict(TypedDict):
    host_url: str
    secret_arn: str
    service_now_build_version: ServiceNowBuildVersionOrStr
    knowledge_article_configuration: NotRequired[ServiceNowKnowledgeArticleConfigurationDict]
    service_catalog_configuration: NotRequired[ServiceNowServiceCatalogConfigurationDict]
    authentication_type: NotRequired[AuthenticationTypeServiceNowConfigurationOrStr]
