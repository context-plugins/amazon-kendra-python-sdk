from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GitHubDocumentCrawlProperties(SdkBaseModel):
    crawl_repository_documents: Optional[bool] = Field(default=UNSET, alias="CrawlRepositoryDocuments")
    """TRUE to index all files with a repository."""

    crawl_issue: Optional[bool] = Field(default=UNSET, alias="CrawlIssue")
    """TRUE to index all issues within a repository."""

    crawl_issue_comment: Optional[bool] = Field(default=UNSET, alias="CrawlIssueComment")
    """TRUE to index all comments on issues."""

    crawl_issue_comment_attachment: Optional[bool] = Field(default=UNSET, alias="CrawlIssueCommentAttachment")
    """TRUE to include all comment attachments for issues."""

    crawl_pull_request: Optional[bool] = Field(default=UNSET, alias="CrawlPullRequest")
    """TRUE to index all pull requests within a repository."""

    crawl_pull_request_comment: Optional[bool] = Field(default=UNSET, alias="CrawlPullRequestComment")
    """TRUE to index all comments on pull requests."""

    crawl_pull_request_comment_attachment: Optional[bool] = Field(
        default=UNSET, alias="CrawlPullRequestCommentAttachment"
    )
    """TRUE to include all comment attachments for pull requests."""


class GitHubDocumentCrawlPropertiesDict(TypedDict):
    crawl_repository_documents: NotRequired[bool]
    crawl_issue: NotRequired[bool]
    crawl_issue_comment: NotRequired[bool]
    crawl_issue_comment_attachment: NotRequired[bool]
    crawl_pull_request: NotRequired[bool]
    crawl_pull_request_comment: NotRequired[bool]
    crawl_pull_request_comment_attachment: NotRequired[bool]
