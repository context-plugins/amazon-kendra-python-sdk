from __future__ import annotations

import os
from collections.abc import Awaitable, Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.access_control_configuration import AsyncAccessControlConfiguration
from .apis.data_source_sync_job_api import AsyncDataSourceSyncJobApi
from .apis.data_sources import AsyncDataSources
from .apis.documents import AsyncDocuments
from .apis.experience import AsyncExperience
from .apis.faqs import AsyncFaqs
from .apis.featured_results_set_api import AsyncFeaturedResultsSetApi
from .apis.indexes import AsyncIndexes
from .apis.operations import AsyncOperations
from .apis.principal_mapping import AsyncPrincipalMapping
from .apis.queries import AsyncQueries
from .apis.query_suggestions import AsyncQuerySuggestions
from .apis.query_suggestions_block_list import AsyncQuerySuggestionsBlockList
from .apis.rescore_execution_plan import AsyncRescoreExecutionPlan
from .apis.thesaurus import AsyncThesaurus
from .auth import AsyncAuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAmazonKendraClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    AsyncApiKeyHeaderScheme,
    AsyncHttpClient,
    AsyncHttpx2Client,
    AsyncRawClient,
    AsyncSdkHook,
    AsyncSdkHooksDict,
    LoggingOptionsOrDict,
    RetryOptionsOrDict,
    UnconfiguredAuthScheme,
    param,
)
from .server.server_config import ServerConfigOrDict


class AsyncAmazonKendraClient(BaseAmazonKendraClient[AsyncRawClient]):
    def __init__(
        self,
        *,
        server_config: ServerConfigOrDict | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[AsyncSdkHook] | AsyncSdkHooksDict | None = None,
        custom_async_http_client: AsyncHttpClient | None = None,
        sigv4: str | Callable[[], Awaitable[str]] | None = None,
    ) -> None:
        super().__init__(
            server_config=server_config, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = AsyncRawClient(
            http_client=(
                custom_async_http_client if custom_async_http_client is not None else AsyncHttpx2Client(timeout=timeout)
            ),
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
        self._auth = AsyncAuthSchemes(
            sigv4=(
                AsyncApiKeyHeaderScheme("Authorization", sigv4)
                if sigv4 is not None
                else UnconfiguredAuthScheme("sigv4")
            ),
        )

    @cached_property
    def access_control_configuration(self) -> AsyncAccessControlConfiguration:
        return AsyncAccessControlConfiguration(self._raw_client, self._server, self._auth)

    @cached_property
    def data_source_sync_job_api(self) -> AsyncDataSourceSyncJobApi:
        return AsyncDataSourceSyncJobApi(self._raw_client, self._server, self._auth)

    @cached_property
    def data_sources(self) -> AsyncDataSources:
        return AsyncDataSources(self._raw_client, self._server, self._auth)

    @cached_property
    def documents(self) -> AsyncDocuments:
        return AsyncDocuments(self._raw_client, self._server, self._auth)

    @cached_property
    def experience(self) -> AsyncExperience:
        return AsyncExperience(self._raw_client, self._server, self._auth)

    @cached_property
    def faqs(self) -> AsyncFaqs:
        return AsyncFaqs(self._raw_client, self._server, self._auth)

    @cached_property
    def featured_results_set_api(self) -> AsyncFeaturedResultsSetApi:
        return AsyncFeaturedResultsSetApi(self._raw_client, self._server, self._auth)

    @cached_property
    def indexes(self) -> AsyncIndexes:
        return AsyncIndexes(self._raw_client, self._server, self._auth)

    @cached_property
    def operations(self) -> AsyncOperations:
        return AsyncOperations(self._raw_client, self._server, self._auth)

    @cached_property
    def principal_mapping(self) -> AsyncPrincipalMapping:
        return AsyncPrincipalMapping(self._raw_client, self._server, self._auth)

    @cached_property
    def queries(self) -> AsyncQueries:
        return AsyncQueries(self._raw_client, self._server, self._auth)

    @cached_property
    def query_suggestions(self) -> AsyncQuerySuggestions:
        return AsyncQuerySuggestions(self._raw_client, self._server, self._auth)

    @cached_property
    def query_suggestions_block_list(self) -> AsyncQuerySuggestionsBlockList:
        return AsyncQuerySuggestionsBlockList(self._raw_client, self._server, self._auth)

    @cached_property
    def rescore_execution_plan(self) -> AsyncRescoreExecutionPlan:
        return AsyncRescoreExecutionPlan(self._raw_client, self._server, self._auth)

    @cached_property
    def thesaurus(self) -> AsyncThesaurus:
        return AsyncThesaurus(self._raw_client, self._server, self._auth)

    async def aclose(self) -> None:
        await self._raw_client.http_client.aclose()

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        await self.aclose()


AsyncClient = AsyncAmazonKendraClient
