from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .document_attribute import DocumentAttribute, DocumentAttributeDict
from .enums.content_type import ContentTypeOrStr
from .hierarchical_principal import HierarchicalPrincipal, HierarchicalPrincipalDict
from .principal import Principal, PrincipalDict
from .s3_path import S3Path, S3PathDict


class Document(SdkBaseModel):
    id: str = Field(alias="Id")
    """A identifier of the document in the index. Note, each document ID must be unique per index. You cannot create a
    data source to index your documents with their unique IDs and then use the BatchPutDocument API to index the same
    documents, or vice versa. You can delete a data source and then use the BatchPutDocument API to index the same
    documents, or vice versa."""

    title: Optional[str] = Field(default=UNSET, alias="Title")
    """The title of the document."""

    blob: Optional[str] = Field(default=UNSET, alias="Blob")
    """The contents of the document. Documents passed to the Blob parameter must be base64 encoded. Your code might not
    need to encode the document file bytes if you're using an Amazon Web Services SDK to call Amazon Kendra APIs. If you
    are calling the Amazon Kendra endpoint directly using REST, you must base64 encode the contents before sending."""

    s3_path: Optional[S3Path] = Field(default=UNSET, alias="S3Path")
    attributes: Optional[list[DocumentAttribute]] = Field(default=UNSET, alias="Attributes")
    """Custom attributes to apply to the document. Use the custom attributes to provide additional information for
    searching, to provide facets for refining searches, and to provide additional information in the query response. For
    example, 'DataSourceId' and 'DataSourceSyncJobId' are custom attributes that provide information on the
    synchronization of documents running on a data source. Note, 'DataSourceSyncJobId' could be an optional custom
    attribute as Amazon Kendra will use the ID of a running sync job."""

    access_control_list: Optional[list[Principal]] = Field(default=UNSET, alias="AccessControlList")
    """Information on principals (users and/or groups) and which documents they should have access to. This is useful
    for user context filtering, where search results are filtered based on the user or their group access to
    documents."""

    hierarchical_access_control_list: Optional[list[HierarchicalPrincipal]] = Field(
        default=UNSET, alias="HierarchicalAccessControlList"
    )
    """The list of principal lists that define the hierarchy for which documents users should have access to."""

    content_type: Optional[ContentTypeOrStr] = Field(default=UNSET, alias="ContentType")
    """The file type of the document in the Blob field. If you want to index snippets or subsets of HTML documents
    instead of the entirety of the HTML documents, you must add the HTML start and closing tags (content) around the
    content."""

    access_control_configuration_id: Optional[str] = Field(default=UNSET, alias="AccessControlConfigurationId")
    """The identifier of the access control configuration that you want to apply to the document."""


class DocumentDict(TypedDict):
    id: str
    title: NotRequired[str]
    blob: NotRequired[str]
    s3_path: NotRequired[S3PathDict]
    attributes: NotRequired[list[DocumentAttributeDict]]
    access_control_list: NotRequired[list[PrincipalDict]]
    hierarchical_access_control_list: NotRequired[list[HierarchicalPrincipalDict]]
    content_type: NotRequired[ContentTypeOrStr]
    access_control_configuration_id: NotRequired[str]
