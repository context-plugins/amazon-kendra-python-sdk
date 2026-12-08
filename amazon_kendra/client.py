from __future__ import annotations

import os
from collections.abc import Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.access_control_configuration import AccessControlConfiguration
from .apis.data_source_sync_job_api import DataSourceSyncJobApi
from .apis.data_sources import DataSources
from .apis.documents import Documents
from .apis.experience import Experience
from .apis.faqs import Faqs
from .apis.featured_results_set_api import FeaturedResultsSetApi
from .apis.indexes import Indexes
from .apis.operations import Operations
from .apis.principal_mapping import PrincipalMapping
from .apis.queries import Queries
from .apis.query_suggestions import QuerySuggestions
from .apis.query_suggestions_block_list import QuerySuggestionsBlockList
from .apis.rescore_execution_plan import RescoreExecutionPlan
from .apis.thesaurus import Thesaurus
from .auth import AuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAmazonKendraClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    ApiKeyHeaderScheme,
    HttpClient,
    Httpx2Client,
    LoggingOptionsOrDict,
    RawClient,
    RetryOptionsOrDict,
    SdkHook,
    SdkHooksDict,
    UnconfiguredAuthScheme,
    param,
)
from .server.server_config import ServerConfigOrDict


class AmazonKendraClient(BaseAmazonKendraClient[RawClient]):
    def __init__(
        self,
        *,
        server_config: ServerConfigOrDict | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[SdkHook] | SdkHooksDict | None = None,
        custom_http_client: HttpClient | None = None,
        sigv4: str | Callable[[], str] | None = None,
    ) -> None:
        super().__init__(
            server_config=server_config, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = RawClient(
            http_client=custom_http_client if custom_http_client is not None else Httpx2Client(timeout=timeout),
            retry_options=self._retry_options,
            logging_options=self._logging_options,
            hooks=hooks if hooks is not None else [],
            global_headers=[
                param[str]("User-Agent", "AmazonKendraClient/0.1.0 Python"),
                param[str]("X-APIMatic-Lang", "Python"),
                param[str]("X-APIMatic-Package-Version", "0.1.0"),
                param[str]("X-APIMatic-Gen-Version", "4.0.0"),
                param[str]("X-APIMatic-OS", OPERATING_SYSTEM),
                param[str]("X-APIMatic-Runtime", PYTHON_RUNTIME),
            ],
        )
        if sigv4 is None:
            sigv4 = os.environ.get("AMAZON_KENDRA_SIGV4", "").strip() or None
        self._auth = AuthSchemes(
            sigv4=ApiKeyHeaderScheme("Authorization", sigv4) if sigv4 is not None else UnconfiguredAuthScheme("sigv4")
        )

    @cached_property
    def access_control_configuration(self) -> AccessControlConfiguration:
        return AccessControlConfiguration(self._raw_client, self._server, self._auth)

    @cached_property
    def data_source_sync_job_api(self) -> DataSourceSyncJobApi:
        return DataSourceSyncJobApi(self._raw_client, self._server, self._auth)

    @cached_property
    def data_sources(self) -> DataSources:
        return DataSources(self._raw_client, self._server, self._auth)

    @cached_property
    def documents(self) -> Documents:
        return Documents(self._raw_client, self._server, self._auth)

    @cached_property
    def experience(self) -> Experience:
        return Experience(self._raw_client, self._server, self._auth)

    @cached_property
    def faqs(self) -> Faqs:
        return Faqs(self._raw_client, self._server, self._auth)

    @cached_property
    def featured_results_set_api(self) -> FeaturedResultsSetApi:
        return FeaturedResultsSetApi(self._raw_client, self._server, self._auth)

    @cached_property
    def indexes(self) -> Indexes:
        return Indexes(self._raw_client, self._server, self._auth)

    @cached_property
    def operations(self) -> Operations:
        return Operations(self._raw_client, self._server, self._auth)

    @cached_property
    def principal_mapping(self) -> PrincipalMapping:
        return PrincipalMapping(self._raw_client, self._server, self._auth)

    @cached_property
    def queries(self) -> Queries:
        return Queries(self._raw_client, self._server, self._auth)

    @cached_property
    def query_suggestions(self) -> QuerySuggestions:
        return QuerySuggestions(self._raw_client, self._server, self._auth)

    @cached_property
    def query_suggestions_block_list(self) -> QuerySuggestionsBlockList:
        return QuerySuggestionsBlockList(self._raw_client, self._server, self._auth)

    @cached_property
    def rescore_execution_plan(self) -> RescoreExecutionPlan:
        return RescoreExecutionPlan(self._raw_client, self._server, self._auth)

    @cached_property
    def thesaurus(self) -> Thesaurus:
        return Thesaurus(self._raw_client, self._server, self._auth)

    def close(self) -> None:
        self._raw_client.http_client.close()

    def __enter__(self) -> Self:
        return self

    def __exit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        self.close()


Client = AmazonKendraClient
