from . import enums
from .access_control_configuration_summary import (
    AccessControlConfigurationSummary,
    AccessControlConfigurationSummaryDict,
)
from .access_control_list_configuration import AccessControlListConfiguration, AccessControlListConfigurationDict
from .access_denied_exception import AccessDeniedException, AccessDeniedExceptionDict
from .access_denied_exception_error import AccessDeniedExceptionError, AccessDeniedExceptionErrorDict
from .acl_configuration import AclConfiguration, AclConfigurationDict
from .additional_result_attribute import AdditionalResultAttribute, AdditionalResultAttributeDict
from .additional_result_attribute_value import AdditionalResultAttributeValue, AdditionalResultAttributeValueDict
from .alfresco_configuration import AlfrescoConfiguration, AlfrescoConfigurationDict
from .associate_entities_to_experience_request import (
    AssociateEntitiesToExperienceRequest,
    AssociateEntitiesToExperienceRequestDict,
)
from .associate_entities_to_experience_response import (
    AssociateEntitiesToExperienceResponse,
    AssociateEntitiesToExperienceResponseDict,
)
from .associate_personas_to_entities_request import (
    AssociatePersonasToEntitiesRequest,
    AssociatePersonasToEntitiesRequestDict,
)
from .associate_personas_to_entities_response import (
    AssociatePersonasToEntitiesResponse,
    AssociatePersonasToEntitiesResponseDict,
)
from .attribute_filter import AttributeFilter, AttributeFilterDict
from .attribute_suggestions_describe_config import (
    AttributeSuggestionsDescribeConfig,
    AttributeSuggestionsDescribeConfigDict,
)
from .attribute_suggestions_get_config import AttributeSuggestionsGetConfig, AttributeSuggestionsGetConfigDict
from .attribute_suggestions_update_config import AttributeSuggestionsUpdateConfig, AttributeSuggestionsUpdateConfigDict
from .authentication_configuration import AuthenticationConfiguration, AuthenticationConfigurationDict
from .basic_authentication_configuration import BasicAuthenticationConfiguration, BasicAuthenticationConfigurationDict
from .batch_delete_document_request import BatchDeleteDocumentRequest, BatchDeleteDocumentRequestDict
from .batch_delete_document_response import BatchDeleteDocumentResponse, BatchDeleteDocumentResponseDict
from .batch_delete_document_response_failed_document import (
    BatchDeleteDocumentResponseFailedDocument,
    BatchDeleteDocumentResponseFailedDocumentDict,
)
from .batch_delete_featured_results_set_error import (
    BatchDeleteFeaturedResultsSetError,
    BatchDeleteFeaturedResultsSetErrorDict,
)
from .batch_delete_featured_results_set_request import (
    BatchDeleteFeaturedResultsSetRequest,
    BatchDeleteFeaturedResultsSetRequestDict,
)
from .batch_delete_featured_results_set_response import (
    BatchDeleteFeaturedResultsSetResponse,
    BatchDeleteFeaturedResultsSetResponseDict,
)
from .batch_get_document_status_request import BatchGetDocumentStatusRequest, BatchGetDocumentStatusRequestDict
from .batch_get_document_status_response import BatchGetDocumentStatusResponse, BatchGetDocumentStatusResponseDict
from .batch_get_document_status_response_error import (
    BatchGetDocumentStatusResponseError,
    BatchGetDocumentStatusResponseErrorDict,
)
from .batch_put_document_request import BatchPutDocumentRequest, BatchPutDocumentRequestDict
from .batch_put_document_response import BatchPutDocumentResponse, BatchPutDocumentResponseDict
from .batch_put_document_response_failed_document import (
    BatchPutDocumentResponseFailedDocument,
    BatchPutDocumentResponseFailedDocumentDict,
)
from .box_configuration import BoxConfiguration, BoxConfigurationDict
from .capacity_units_configuration import CapacityUnitsConfiguration, CapacityUnitsConfigurationDict
from .clear_query_suggestions_request import ClearQuerySuggestionsRequest, ClearQuerySuggestionsRequestDict
from .click_feedback import ClickFeedback, ClickFeedbackDict
from .collapse_configuration import CollapseConfiguration, CollapseConfigurationDict
from .collapsed_result_detail import CollapsedResultDetail, CollapsedResultDetailDict
from .column_configuration import ColumnConfiguration, ColumnConfigurationDict
from .conflict_exception import ConflictException, ConflictExceptionDict
from .conflict_exception_error import ConflictExceptionError, ConflictExceptionErrorDict
from .conflicting_item import ConflictingItem, ConflictingItemDict
from .confluence_attachment_configuration import (
    ConfluenceAttachmentConfiguration,
    ConfluenceAttachmentConfigurationDict,
)
from .confluence_attachment_to_index_field_mapping import (
    ConfluenceAttachmentToIndexFieldMapping,
    ConfluenceAttachmentToIndexFieldMappingDict,
)
from .confluence_blog_configuration import ConfluenceBlogConfiguration, ConfluenceBlogConfigurationDict
from .confluence_blog_to_index_field_mapping import (
    ConfluenceBlogToIndexFieldMapping,
    ConfluenceBlogToIndexFieldMappingDict,
)
from .confluence_configuration import ConfluenceConfiguration, ConfluenceConfigurationDict
from .confluence_page_configuration import ConfluencePageConfiguration, ConfluencePageConfigurationDict
from .confluence_page_to_index_field_mapping import (
    ConfluencePageToIndexFieldMapping,
    ConfluencePageToIndexFieldMappingDict,
)
from .confluence_space_configuration import ConfluenceSpaceConfiguration, ConfluenceSpaceConfigurationDict
from .confluence_space_to_index_field_mapping import (
    ConfluenceSpaceToIndexFieldMapping,
    ConfluenceSpaceToIndexFieldMappingDict,
)
from .connection_configuration import ConnectionConfiguration, ConnectionConfigurationDict
from .content_source_configuration import ContentSourceConfiguration, ContentSourceConfigurationDict
from .correction import Correction, CorrectionDict
from .create_access_control_configuration_request import (
    CreateAccessControlConfigurationRequest,
    CreateAccessControlConfigurationRequestDict,
)
from .create_access_control_configuration_response import (
    CreateAccessControlConfigurationResponse,
    CreateAccessControlConfigurationResponseDict,
)
from .create_data_source_request import CreateDataSourceRequest, CreateDataSourceRequestDict
from .create_data_source_response import CreateDataSourceResponse, CreateDataSourceResponseDict
from .create_experience_request import CreateExperienceRequest, CreateExperienceRequestDict
from .create_experience_response import CreateExperienceResponse, CreateExperienceResponseDict
from .create_faq_request import CreateFaqRequest, CreateFaqRequestDict
from .create_faq_response import CreateFaqResponse, CreateFaqResponseDict
from .create_featured_results_set_request import CreateFeaturedResultsSetRequest, CreateFeaturedResultsSetRequestDict
from .create_featured_results_set_response import CreateFeaturedResultsSetResponse, CreateFeaturedResultsSetResponseDict
from .create_index_request import CreateIndexRequest, CreateIndexRequestDict
from .create_index_response import CreateIndexResponse, CreateIndexResponseDict
from .create_query_suggestions_block_list_request import (
    CreateQuerySuggestionsBlockListRequest,
    CreateQuerySuggestionsBlockListRequestDict,
)
from .create_query_suggestions_block_list_response import (
    CreateQuerySuggestionsBlockListResponse,
    CreateQuerySuggestionsBlockListResponseDict,
)
from .create_rescore_execution_plan_request import (
    CreateRescoreExecutionPlanRequest,
    CreateRescoreExecutionPlanRequestDict,
)
from .create_rescore_execution_plan_response import (
    CreateRescoreExecutionPlanResponse,
    CreateRescoreExecutionPlanResponseDict,
)
from .create_thesaurus_request import CreateThesaurusRequest, CreateThesaurusRequestDict
from .create_thesaurus_response import CreateThesaurusResponse, CreateThesaurusResponseDict
from .custom_document_enrichment_configuration import (
    CustomDocumentEnrichmentConfiguration,
    CustomDocumentEnrichmentConfigurationDict,
)
from .data_source_configuration import DataSourceConfiguration, DataSourceConfigurationDict
from .data_source_group import DataSourceGroup, DataSourceGroupDict
from .data_source_summary import DataSourceSummary, DataSourceSummaryDict
from .data_source_sync_job import DataSourceSyncJob, DataSourceSyncJobDict
from .data_source_sync_job_aws_kendra_frontend_service_data_sources_api import (
    DataSourceSyncJobAwsKendraFrontendServiceDataSourcesApi,
    DataSourceSyncJobAwsKendraFrontendServiceDataSourcesApiDict,
)
from .data_source_sync_job_metric_target import DataSourceSyncJobMetricTarget, DataSourceSyncJobMetricTargetDict
from .data_source_sync_job_metrics import DataSourceSyncJobMetrics, DataSourceSyncJobMetricsDict
from .data_source_to_index_field_mapping import DataSourceToIndexFieldMapping, DataSourceToIndexFieldMappingDict
from .data_source_vpc_configuration import DataSourceVpcConfiguration, DataSourceVpcConfigurationDict
from .database_configuration import DatabaseConfiguration, DatabaseConfigurationDict
from .delete_access_control_configuration_request import (
    DeleteAccessControlConfigurationRequest,
    DeleteAccessControlConfigurationRequestDict,
)
from .delete_data_source_request import DeleteDataSourceRequest, DeleteDataSourceRequestDict
from .delete_experience_request import DeleteExperienceRequest, DeleteExperienceRequestDict
from .delete_faq_request import DeleteFaqRequest, DeleteFaqRequestDict
from .delete_index_request import DeleteIndexRequest, DeleteIndexRequestDict
from .delete_principal_mapping_request import DeletePrincipalMappingRequest, DeletePrincipalMappingRequestDict
from .delete_query_suggestions_block_list_request import (
    DeleteQuerySuggestionsBlockListRequest,
    DeleteQuerySuggestionsBlockListRequestDict,
)
from .delete_rescore_execution_plan_request import (
    DeleteRescoreExecutionPlanRequest,
    DeleteRescoreExecutionPlanRequestDict,
)
from .delete_thesaurus_request import DeleteThesaurusRequest, DeleteThesaurusRequestDict
from .describe_access_control_configuration_request import (
    DescribeAccessControlConfigurationRequest,
    DescribeAccessControlConfigurationRequestDict,
)
from .describe_access_control_configuration_response import (
    DescribeAccessControlConfigurationResponse,
    DescribeAccessControlConfigurationResponseDict,
)
from .describe_data_source_request import DescribeDataSourceRequest, DescribeDataSourceRequestDict
from .describe_data_source_response import DescribeDataSourceResponse, DescribeDataSourceResponseDict
from .describe_experience_request import DescribeExperienceRequest, DescribeExperienceRequestDict
from .describe_experience_response import DescribeExperienceResponse, DescribeExperienceResponseDict
from .describe_faq_request import DescribeFaqRequest, DescribeFaqRequestDict
from .describe_faq_response import DescribeFaqResponse, DescribeFaqResponseDict
from .describe_featured_results_set_request import (
    DescribeFeaturedResultsSetRequest,
    DescribeFeaturedResultsSetRequestDict,
)
from .describe_featured_results_set_response import (
    DescribeFeaturedResultsSetResponse,
    DescribeFeaturedResultsSetResponseDict,
)
from .describe_index_request import DescribeIndexRequest, DescribeIndexRequestDict
from .describe_index_response import DescribeIndexResponse, DescribeIndexResponseDict
from .describe_principal_mapping_request import DescribePrincipalMappingRequest, DescribePrincipalMappingRequestDict
from .describe_principal_mapping_response import DescribePrincipalMappingResponse, DescribePrincipalMappingResponseDict
from .describe_query_suggestions_block_list_request import (
    DescribeQuerySuggestionsBlockListRequest,
    DescribeQuerySuggestionsBlockListRequestDict,
)
from .describe_query_suggestions_block_list_response import (
    DescribeQuerySuggestionsBlockListResponse,
    DescribeQuerySuggestionsBlockListResponseDict,
)
from .describe_query_suggestions_config_request import (
    DescribeQuerySuggestionsConfigRequest,
    DescribeQuerySuggestionsConfigRequestDict,
)
from .describe_query_suggestions_config_response import (
    DescribeQuerySuggestionsConfigResponse,
    DescribeQuerySuggestionsConfigResponseDict,
)
from .describe_rescore_execution_plan_request import (
    DescribeRescoreExecutionPlanRequest,
    DescribeRescoreExecutionPlanRequestDict,
)
from .describe_rescore_execution_plan_response import (
    DescribeRescoreExecutionPlanResponse,
    DescribeRescoreExecutionPlanResponseDict,
)
from .describe_thesaurus_request import DescribeThesaurusRequest, DescribeThesaurusRequestDict
from .describe_thesaurus_response import DescribeThesaurusResponse, DescribeThesaurusResponseDict
from .disassociate_entities_from_experience_request import (
    DisassociateEntitiesFromExperienceRequest,
    DisassociateEntitiesFromExperienceRequestDict,
)
from .disassociate_entities_from_experience_response import (
    DisassociateEntitiesFromExperienceResponse,
    DisassociateEntitiesFromExperienceResponseDict,
)
from .disassociate_personas_from_entities_request import (
    DisassociatePersonasFromEntitiesRequest,
    DisassociatePersonasFromEntitiesRequestDict,
)
from .disassociate_personas_from_entities_response import (
    DisassociatePersonasFromEntitiesResponse,
    DisassociatePersonasFromEntitiesResponseDict,
)
from .document import Document, DocumentDict
from .document_attribute import DocumentAttribute, DocumentAttributeDict
from .document_attribute_condition import DocumentAttributeCondition, DocumentAttributeConditionDict
from .document_attribute_target import DocumentAttributeTarget, DocumentAttributeTargetDict
from .document_attribute_value import DocumentAttributeValue, DocumentAttributeValueDict
from .document_attribute_value_count_pair import DocumentAttributeValueCountPair, DocumentAttributeValueCountPairDict
from .document_info import DocumentInfo, DocumentInfoDict
from .document_metadata_configuration import DocumentMetadataConfiguration, DocumentMetadataConfigurationDict
from .document_relevance_configuration import DocumentRelevanceConfiguration, DocumentRelevanceConfigurationDict
from .documents_metadata_configuration import DocumentsMetadataConfiguration, DocumentsMetadataConfigurationDict
from .entity_configuration import EntityConfiguration, EntityConfigurationDict
from .entity_display_data import EntityDisplayData, EntityDisplayDataDict
from .entity_persona_configuration import EntityPersonaConfiguration, EntityPersonaConfigurationDict
from .expand_configuration import ExpandConfiguration, ExpandConfigurationDict
from .expanded_result_item import ExpandedResultItem, ExpandedResultItemDict
from .experience_configuration import ExperienceConfiguration, ExperienceConfigurationDict
from .experience_endpoint import ExperienceEndpoint, ExperienceEndpointDict
from .experience_entities_summary import ExperienceEntitiesSummary, ExperienceEntitiesSummaryDict
from .experiences_summary import ExperiencesSummary, ExperiencesSummaryDict
from .facet import Facet, FacetDict
from .facet_result import FacetResult, FacetResultDict
from .failed_entity import FailedEntity, FailedEntityDict
from .faq_statistics import FaqStatistics, FaqStatisticsDict
from .faq_summary import FaqSummary, FaqSummaryDict
from .featured_document import FeaturedDocument, FeaturedDocumentDict
from .featured_document_missing import FeaturedDocumentMissing, FeaturedDocumentMissingDict
from .featured_document_with_metadata import FeaturedDocumentWithMetadata, FeaturedDocumentWithMetadataDict
from .featured_results_conflict_exception import FeaturedResultsConflictException, FeaturedResultsConflictExceptionDict
from .featured_results_conflict_exception_error import (
    FeaturedResultsConflictExceptionError,
    FeaturedResultsConflictExceptionErrorDict,
)
from .featured_results_item import FeaturedResultsItem, FeaturedResultsItemDict
from .featured_results_set import FeaturedResultsSet, FeaturedResultsSetDict
from .featured_results_set_summary import FeaturedResultsSetSummary, FeaturedResultsSetSummaryDict
from .fsx_configuration import FsxConfiguration, FsxConfigurationDict
from .get_query_suggestions_request import GetQuerySuggestionsRequest, GetQuerySuggestionsRequestDict
from .get_query_suggestions_response import GetQuerySuggestionsResponse, GetQuerySuggestionsResponseDict
from .get_snapshots_request import GetSnapshotsRequest, GetSnapshotsRequestDict
from .get_snapshots_response import GetSnapshotsResponse, GetSnapshotsResponseDict
from .git_hub_configuration import GitHubConfiguration, GitHubConfigurationDict
from .git_hub_document_crawl_properties import GitHubDocumentCrawlProperties, GitHubDocumentCrawlPropertiesDict
from .google_drive_configuration import GoogleDriveConfiguration, GoogleDriveConfigurationDict
from .group_members import GroupMembers, GroupMembersDict
from .group_ordering_id_summary import GroupOrderingIdSummary, GroupOrderingIdSummaryDict
from .group_summary import GroupSummary, GroupSummaryDict
from .hierarchical_principal import HierarchicalPrincipal, HierarchicalPrincipalDict
from .highlight import Highlight, HighlightDict
from .hook_configuration import HookConfiguration, HookConfigurationDict
from .index_configuration_summary import IndexConfigurationSummary, IndexConfigurationSummaryDict
from .index_statistics import IndexStatistics, IndexStatisticsDict
from .inline_custom_document_enrichment_configuration import (
    InlineCustomDocumentEnrichmentConfiguration,
    InlineCustomDocumentEnrichmentConfigurationDict,
)
from .internal_server_exception import InternalServerException, InternalServerExceptionDict
from .internal_server_exception_error import InternalServerExceptionError, InternalServerExceptionErrorDict
from .invalid_request_exception import InvalidRequestException, InvalidRequestExceptionDict
from .invalid_request_exception_error import InvalidRequestExceptionError, InvalidRequestExceptionErrorDict
from .jira_configuration import JiraConfiguration, JiraConfigurationDict
from .json_token_type_configuration import JsonTokenTypeConfiguration, JsonTokenTypeConfigurationDict
from .jwt_token_type_configuration import JwtTokenTypeConfiguration, JwtTokenTypeConfigurationDict
from .kendra_ranking_capacity_units_configuration import (
    KendraRankingCapacityUnitsConfiguration,
    KendraRankingCapacityUnitsConfigurationDict,
)
from .kendra_ranking_document import KendraRankingDocument, KendraRankingDocumentDict
from .kendra_ranking_tag import KendraRankingTag, KendraRankingTagDict
from .list_access_control_configurations_request import (
    ListAccessControlConfigurationsRequest,
    ListAccessControlConfigurationsRequestDict,
)
from .list_access_control_configurations_response import (
    ListAccessControlConfigurationsResponse,
    ListAccessControlConfigurationsResponseDict,
)
from .list_data_source_sync_jobs_request import ListDataSourceSyncJobsRequest, ListDataSourceSyncJobsRequestDict
from .list_data_source_sync_jobs_response import ListDataSourceSyncJobsResponse, ListDataSourceSyncJobsResponseDict
from .list_data_sources_request import ListDataSourcesRequest, ListDataSourcesRequestDict
from .list_data_sources_response import ListDataSourcesResponse, ListDataSourcesResponseDict
from .list_entity_personas_request import ListEntityPersonasRequest, ListEntityPersonasRequestDict
from .list_entity_personas_response import ListEntityPersonasResponse, ListEntityPersonasResponseDict
from .list_experience_entities_request import ListExperienceEntitiesRequest, ListExperienceEntitiesRequestDict
from .list_experience_entities_response import ListExperienceEntitiesResponse, ListExperienceEntitiesResponseDict
from .list_experiences_request import ListExperiencesRequest, ListExperiencesRequestDict
from .list_experiences_response import ListExperiencesResponse, ListExperiencesResponseDict
from .list_faqs_request import ListFaqsRequest, ListFaqsRequestDict
from .list_faqs_response import ListFaqsResponse, ListFaqsResponseDict
from .list_featured_results_sets_request import ListFeaturedResultsSetsRequest, ListFeaturedResultsSetsRequestDict
from .list_featured_results_sets_response import ListFeaturedResultsSetsResponse, ListFeaturedResultsSetsResponseDict
from .list_groups_older_than_ordering_id_request import (
    ListGroupsOlderThanOrderingIdRequest,
    ListGroupsOlderThanOrderingIdRequestDict,
)
from .list_groups_older_than_ordering_id_response import (
    ListGroupsOlderThanOrderingIdResponse,
    ListGroupsOlderThanOrderingIdResponseDict,
)
from .list_indices_request import ListIndicesRequest, ListIndicesRequestDict
from .list_indices_response import ListIndicesResponse, ListIndicesResponseDict
from .list_query_suggestions_block_lists_request import (
    ListQuerySuggestionsBlockListsRequest,
    ListQuerySuggestionsBlockListsRequestDict,
)
from .list_query_suggestions_block_lists_response import (
    ListQuerySuggestionsBlockListsResponse,
    ListQuerySuggestionsBlockListsResponseDict,
)
from .list_rescore_execution_plans_request import ListRescoreExecutionPlansRequest, ListRescoreExecutionPlansRequestDict
from .list_rescore_execution_plans_response import (
    ListRescoreExecutionPlansResponse,
    ListRescoreExecutionPlansResponseDict,
)
from .list_tags_for_resource_request import ListTagsForResourceRequest, ListTagsForResourceRequestDict
from .list_tags_for_resource_response import ListTagsForResourceResponse, ListTagsForResourceResponseDict
from .list_thesauri_request import ListThesauriRequest, ListThesauriRequestDict
from .list_thesauri_response import ListThesauriResponse, ListThesauriResponseDict
from .member_group import MemberGroup, MemberGroupDict
from .member_user import MemberUser, MemberUserDict
from .on_premise_configuration import OnPremiseConfiguration, OnPremiseConfigurationDict
from .one_drive_configuration import OneDriveConfiguration, OneDriveConfigurationDict
from .one_drive_users import OneDriveUsers, OneDriveUsersDict
from .personas_summary import PersonasSummary, PersonasSummaryDict
from .principal import Principal, PrincipalDict
from .proxy_configuration import ProxyConfiguration, ProxyConfigurationDict
from .put_principal_mapping_request import PutPrincipalMappingRequest, PutPrincipalMappingRequestDict
from .query_request import QueryRequest, QueryRequestDict
from .query_result import QueryResult, QueryResultDict
from .query_result_item import QueryResultItem, QueryResultItemDict
from .query_suggestions_block_list_summary import QuerySuggestionsBlockListSummary, QuerySuggestionsBlockListSummaryDict
from .quip_configuration import QuipConfiguration, QuipConfigurationDict
from .relevance import Relevance, RelevanceDict
from .relevance_feedback import RelevanceFeedback, RelevanceFeedbackDict
from .rescore_execution_plan_summary import RescoreExecutionPlanSummary, RescoreExecutionPlanSummaryDict
from .rescore_request import RescoreRequest, RescoreRequestDict
from .rescore_result import RescoreResult, RescoreResultDict
from .rescore_result_item import RescoreResultItem, RescoreResultItemDict
from .resource_already_exist_exception import ResourceAlreadyExistException, ResourceAlreadyExistExceptionDict
from .resource_already_exist_exception_error import (
    ResourceAlreadyExistExceptionError,
    ResourceAlreadyExistExceptionErrorDict,
)
from .resource_in_use_exception import ResourceInUseException, ResourceInUseExceptionDict
from .resource_in_use_exception_error import ResourceInUseExceptionError, ResourceInUseExceptionErrorDict
from .resource_not_found_exception import ResourceNotFoundException, ResourceNotFoundExceptionDict
from .resource_not_found_exception_error import ResourceNotFoundExceptionError, ResourceNotFoundExceptionErrorDict
from .resource_unavailable_exception import ResourceUnavailableException, ResourceUnavailableExceptionDict
from .resource_unavailable_exception_error import (
    ResourceUnavailableExceptionError,
    ResourceUnavailableExceptionErrorDict,
)
from .retrieve_request import RetrieveRequest, RetrieveRequestDict
from .retrieve_result import RetrieveResult, RetrieveResultDict
from .retrieve_result_item import RetrieveResultItem, RetrieveResultItemDict
from .s3_data_source_configuration import S3DataSourceConfiguration, S3DataSourceConfigurationDict
from .s3_path import S3Path, S3PathDict
from .saa_s_configuration import SaaSConfiguration, SaaSConfigurationDict
from .salesforce_chatter_feed_configuration import (
    SalesforceChatterFeedConfiguration,
    SalesforceChatterFeedConfigurationDict,
)
from .salesforce_configuration import SalesforceConfiguration, SalesforceConfigurationDict
from .salesforce_custom_knowledge_article_type_configuration import (
    SalesforceCustomKnowledgeArticleTypeConfiguration,
    SalesforceCustomKnowledgeArticleTypeConfigurationDict,
)
from .salesforce_knowledge_article_configuration import (
    SalesforceKnowledgeArticleConfiguration,
    SalesforceKnowledgeArticleConfigurationDict,
)
from .salesforce_standard_knowledge_article_type_configuration import (
    SalesforceStandardKnowledgeArticleTypeConfiguration,
    SalesforceStandardKnowledgeArticleTypeConfigurationDict,
)
from .salesforce_standard_object_attachment_configuration import (
    SalesforceStandardObjectAttachmentConfiguration,
    SalesforceStandardObjectAttachmentConfigurationDict,
)
from .salesforce_standard_object_configuration import (
    SalesforceStandardObjectConfiguration,
    SalesforceStandardObjectConfigurationDict,
)
from .score_attributes import ScoreAttributes, ScoreAttributesDict
from .search import Search, SearchDict
from .seed_url_configuration import SeedUrlConfiguration, SeedUrlConfigurationDict
from .server_side_encryption_configuration import (
    ServerSideEncryptionConfiguration,
    ServerSideEncryptionConfigurationDict,
)
from .service_now_configuration import ServiceNowConfiguration, ServiceNowConfigurationDict
from .service_now_knowledge_article_configuration import (
    ServiceNowKnowledgeArticleConfiguration,
    ServiceNowKnowledgeArticleConfigurationDict,
)
from .service_now_service_catalog_configuration import (
    ServiceNowServiceCatalogConfiguration,
    ServiceNowServiceCatalogConfigurationDict,
)
from .service_quota_exceeded_exception import ServiceQuotaExceededException, ServiceQuotaExceededExceptionDict
from .service_quota_exceeded_exception_error import (
    ServiceQuotaExceededExceptionError,
    ServiceQuotaExceededExceptionErrorDict,
)
from .share_point_configuration import SharePointConfiguration, SharePointConfigurationDict
from .site_maps_configuration import SiteMapsConfiguration, SiteMapsConfigurationDict
from .slack_configuration import SlackConfiguration, SlackConfigurationDict
from .sorting_configuration import SortingConfiguration, SortingConfigurationDict
from .source_document import SourceDocument, SourceDocumentDict
from .spell_corrected_query import SpellCorrectedQuery, SpellCorrectedQueryDict
from .spell_correction_configuration import SpellCorrectionConfiguration, SpellCorrectionConfigurationDict
from .sql_configuration import SqlConfiguration, SqlConfigurationDict
from .start_data_source_sync_job_request import StartDataSourceSyncJobRequest, StartDataSourceSyncJobRequestDict
from .start_data_source_sync_job_response import StartDataSourceSyncJobResponse, StartDataSourceSyncJobResponseDict
from .status_aws_kendra_frontend_service_documents_api import (
    StatusAwsKendraFrontendServiceDocumentsApi,
    StatusAwsKendraFrontendServiceDocumentsApiDict,
)
from .stop_data_source_sync_job_request import StopDataSourceSyncJobRequest, StopDataSourceSyncJobRequestDict
from .submit_feedback_request import SubmitFeedbackRequest, SubmitFeedbackRequestDict
from .suggestable_config import SuggestableConfig, SuggestableConfigDict
from .suggestion import Suggestion, SuggestionDict
from .suggestion_highlight import SuggestionHighlight, SuggestionHighlightDict
from .suggestion_text_with_highlights import SuggestionTextWithHighlights, SuggestionTextWithHighlightsDict
from .suggestion_value import SuggestionValue, SuggestionValueDict
from .table_cell import TableCell, TableCellDict
from .table_excerpt import TableExcerpt, TableExcerptDict
from .table_row import TableRow, TableRowDict
from .tag_model import TagModel, TagModelDict
from .tag_resource_request import TagResourceRequest, TagResourceRequestDict
from .template_configuration import TemplateConfiguration, TemplateConfigurationDict
from .text_document_statistics import TextDocumentStatistics, TextDocumentStatisticsDict
from .text_with_highlights import TextWithHighlights, TextWithHighlightsDict
from .thesaurus_summary import ThesaurusSummary, ThesaurusSummaryDict
from .throttling_exception import ThrottlingException, ThrottlingExceptionDict
from .throttling_exception_error import ThrottlingExceptionError, ThrottlingExceptionErrorDict
from .time_range import TimeRange, TimeRangeDict
from .untag_resource_request import UntagResourceRequest, UntagResourceRequestDict
from .update_access_control_configuration_request import (
    UpdateAccessControlConfigurationRequest,
    UpdateAccessControlConfigurationRequestDict,
)
from .update_data_source_request import UpdateDataSourceRequest, UpdateDataSourceRequestDict
from .update_experience_request import UpdateExperienceRequest, UpdateExperienceRequestDict
from .update_featured_results_set_request import UpdateFeaturedResultsSetRequest, UpdateFeaturedResultsSetRequestDict
from .update_featured_results_set_response import UpdateFeaturedResultsSetResponse, UpdateFeaturedResultsSetResponseDict
from .update_index_request import UpdateIndexRequest, UpdateIndexRequestDict
from .update_query_suggestions_block_list_request import (
    UpdateQuerySuggestionsBlockListRequest,
    UpdateQuerySuggestionsBlockListRequestDict,
)
from .update_query_suggestions_config_request import (
    UpdateQuerySuggestionsConfigRequest,
    UpdateQuerySuggestionsConfigRequestDict,
)
from .update_rescore_execution_plan_request import (
    UpdateRescoreExecutionPlanRequest,
    UpdateRescoreExecutionPlanRequestDict,
)
from .update_thesaurus_request import UpdateThesaurusRequest, UpdateThesaurusRequestDict
from .urls import Urls, UrlsDict
from .user_context import UserContext, UserContextDict
from .user_group_resolution_configuration import UserGroupResolutionConfiguration, UserGroupResolutionConfigurationDict
from .user_identity_configuration import UserIdentityConfiguration, UserIdentityConfigurationDict
from .user_token_configuration import UserTokenConfiguration, UserTokenConfigurationDict
from .validation_exception import ValidationException, ValidationExceptionDict
from .validation_exception_error import ValidationExceptionError, ValidationExceptionErrorDict
from .warning_model import WarningModel, WarningModelDict
from .web_crawler_configuration import WebCrawlerConfiguration, WebCrawlerConfigurationDict
from .work_docs_configuration import WorkDocsConfiguration, WorkDocsConfigurationDict

__all__ = [
    "enums",
    "AccessControlConfigurationSummary",
    "AccessControlConfigurationSummaryDict",
    "AccessControlListConfiguration",
    "AccessControlListConfigurationDict",
    "AccessDeniedException",
    "AccessDeniedExceptionDict",
    "AccessDeniedExceptionError",
    "AccessDeniedExceptionErrorDict",
    "AclConfiguration",
    "AclConfigurationDict",
    "AdditionalResultAttribute",
    "AdditionalResultAttributeDict",
    "AdditionalResultAttributeValue",
    "AdditionalResultAttributeValueDict",
    "AlfrescoConfiguration",
    "AlfrescoConfigurationDict",
    "AssociateEntitiesToExperienceRequest",
    "AssociateEntitiesToExperienceRequestDict",
    "AssociateEntitiesToExperienceResponse",
    "AssociateEntitiesToExperienceResponseDict",
    "AssociatePersonasToEntitiesRequest",
    "AssociatePersonasToEntitiesRequestDict",
    "AssociatePersonasToEntitiesResponse",
    "AssociatePersonasToEntitiesResponseDict",
    "AttributeFilter",
    "AttributeFilterDict",
    "AttributeSuggestionsDescribeConfig",
    "AttributeSuggestionsDescribeConfigDict",
    "AttributeSuggestionsGetConfig",
    "AttributeSuggestionsGetConfigDict",
    "AttributeSuggestionsUpdateConfig",
    "AttributeSuggestionsUpdateConfigDict",
    "AuthenticationConfiguration",
    "AuthenticationConfigurationDict",
    "BasicAuthenticationConfiguration",
    "BasicAuthenticationConfigurationDict",
    "BatchDeleteDocumentRequest",
    "BatchDeleteDocumentRequestDict",
    "BatchDeleteDocumentResponse",
    "BatchDeleteDocumentResponseDict",
    "BatchDeleteDocumentResponseFailedDocument",
    "BatchDeleteDocumentResponseFailedDocumentDict",
    "BatchDeleteFeaturedResultsSetError",
    "BatchDeleteFeaturedResultsSetErrorDict",
    "BatchDeleteFeaturedResultsSetRequest",
    "BatchDeleteFeaturedResultsSetRequestDict",
    "BatchDeleteFeaturedResultsSetResponse",
    "BatchDeleteFeaturedResultsSetResponseDict",
    "BatchGetDocumentStatusRequest",
    "BatchGetDocumentStatusRequestDict",
    "BatchGetDocumentStatusResponse",
    "BatchGetDocumentStatusResponseDict",
    "BatchGetDocumentStatusResponseError",
    "BatchGetDocumentStatusResponseErrorDict",
    "BatchPutDocumentRequest",
    "BatchPutDocumentRequestDict",
    "BatchPutDocumentResponse",
    "BatchPutDocumentResponseDict",
    "BatchPutDocumentResponseFailedDocument",
    "BatchPutDocumentResponseFailedDocumentDict",
    "BoxConfiguration",
    "BoxConfigurationDict",
    "CapacityUnitsConfiguration",
    "CapacityUnitsConfigurationDict",
    "ClearQuerySuggestionsRequest",
    "ClearQuerySuggestionsRequestDict",
    "ClickFeedback",
    "ClickFeedbackDict",
    "CollapseConfiguration",
    "CollapseConfigurationDict",
    "CollapsedResultDetail",
    "CollapsedResultDetailDict",
    "ColumnConfiguration",
    "ColumnConfigurationDict",
    "ConflictException",
    "ConflictExceptionDict",
    "ConflictExceptionError",
    "ConflictExceptionErrorDict",
    "ConflictingItem",
    "ConflictingItemDict",
    "ConfluenceAttachmentConfiguration",
    "ConfluenceAttachmentConfigurationDict",
    "ConfluenceAttachmentToIndexFieldMapping",
    "ConfluenceAttachmentToIndexFieldMappingDict",
    "ConfluenceBlogConfiguration",
    "ConfluenceBlogConfigurationDict",
    "ConfluenceBlogToIndexFieldMapping",
    "ConfluenceBlogToIndexFieldMappingDict",
    "ConfluenceConfiguration",
    "ConfluenceConfigurationDict",
    "ConfluencePageConfiguration",
    "ConfluencePageConfigurationDict",
    "ConfluencePageToIndexFieldMapping",
    "ConfluencePageToIndexFieldMappingDict",
    "ConfluenceSpaceConfiguration",
    "ConfluenceSpaceConfigurationDict",
    "ConfluenceSpaceToIndexFieldMapping",
    "ConfluenceSpaceToIndexFieldMappingDict",
    "ConnectionConfiguration",
    "ConnectionConfigurationDict",
    "ContentSourceConfiguration",
    "ContentSourceConfigurationDict",
    "Correction",
    "CorrectionDict",
    "CreateAccessControlConfigurationRequest",
    "CreateAccessControlConfigurationRequestDict",
    "CreateAccessControlConfigurationResponse",
    "CreateAccessControlConfigurationResponseDict",
    "CreateDataSourceRequest",
    "CreateDataSourceRequestDict",
    "CreateDataSourceResponse",
    "CreateDataSourceResponseDict",
    "CreateExperienceRequest",
    "CreateExperienceRequestDict",
    "CreateExperienceResponse",
    "CreateExperienceResponseDict",
    "CreateFaqRequest",
    "CreateFaqRequestDict",
    "CreateFaqResponse",
    "CreateFaqResponseDict",
    "CreateFeaturedResultsSetRequest",
    "CreateFeaturedResultsSetRequestDict",
    "CreateFeaturedResultsSetResponse",
    "CreateFeaturedResultsSetResponseDict",
    "CreateIndexRequest",
    "CreateIndexRequestDict",
    "CreateIndexResponse",
    "CreateIndexResponseDict",
    "CreateQuerySuggestionsBlockListRequest",
    "CreateQuerySuggestionsBlockListRequestDict",
    "CreateQuerySuggestionsBlockListResponse",
    "CreateQuerySuggestionsBlockListResponseDict",
    "CreateRescoreExecutionPlanRequest",
    "CreateRescoreExecutionPlanRequestDict",
    "CreateRescoreExecutionPlanResponse",
    "CreateRescoreExecutionPlanResponseDict",
    "CreateThesaurusRequest",
    "CreateThesaurusRequestDict",
    "CreateThesaurusResponse",
    "CreateThesaurusResponseDict",
    "CustomDocumentEnrichmentConfiguration",
    "CustomDocumentEnrichmentConfigurationDict",
    "DataSourceConfiguration",
    "DataSourceConfigurationDict",
    "DataSourceGroup",
    "DataSourceGroupDict",
    "DataSourceSummary",
    "DataSourceSummaryDict",
    "DataSourceSyncJob",
    "DataSourceSyncJobAwsKendraFrontendServiceDataSourcesApi",
    "DataSourceSyncJobAwsKendraFrontendServiceDataSourcesApiDict",
    "DataSourceSyncJobDict",
    "DataSourceSyncJobMetricTarget",
    "DataSourceSyncJobMetricTargetDict",
    "DataSourceSyncJobMetrics",
    "DataSourceSyncJobMetricsDict",
    "DataSourceToIndexFieldMapping",
    "DataSourceToIndexFieldMappingDict",
    "DataSourceVpcConfiguration",
    "DataSourceVpcConfigurationDict",
    "DatabaseConfiguration",
    "DatabaseConfigurationDict",
    "DeleteAccessControlConfigurationRequest",
    "DeleteAccessControlConfigurationRequestDict",
    "DeleteDataSourceRequest",
    "DeleteDataSourceRequestDict",
    "DeleteExperienceRequest",
    "DeleteExperienceRequestDict",
    "DeleteFaqRequest",
    "DeleteFaqRequestDict",
    "DeleteIndexRequest",
    "DeleteIndexRequestDict",
    "DeletePrincipalMappingRequest",
    "DeletePrincipalMappingRequestDict",
    "DeleteQuerySuggestionsBlockListRequest",
    "DeleteQuerySuggestionsBlockListRequestDict",
    "DeleteRescoreExecutionPlanRequest",
    "DeleteRescoreExecutionPlanRequestDict",
    "DeleteThesaurusRequest",
    "DeleteThesaurusRequestDict",
    "DescribeAccessControlConfigurationRequest",
    "DescribeAccessControlConfigurationRequestDict",
    "DescribeAccessControlConfigurationResponse",
    "DescribeAccessControlConfigurationResponseDict",
    "DescribeDataSourceRequest",
    "DescribeDataSourceRequestDict",
    "DescribeDataSourceResponse",
    "DescribeDataSourceResponseDict",
    "DescribeExperienceRequest",
    "DescribeExperienceRequestDict",
    "DescribeExperienceResponse",
    "DescribeExperienceResponseDict",
    "DescribeFaqRequest",
    "DescribeFaqRequestDict",
    "DescribeFaqResponse",
    "DescribeFaqResponseDict",
    "DescribeFeaturedResultsSetRequest",
    "DescribeFeaturedResultsSetRequestDict",
    "DescribeFeaturedResultsSetResponse",
    "DescribeFeaturedResultsSetResponseDict",
    "DescribeIndexRequest",
    "DescribeIndexRequestDict",
    "DescribeIndexResponse",
    "DescribeIndexResponseDict",
    "DescribePrincipalMappingRequest",
    "DescribePrincipalMappingRequestDict",
    "DescribePrincipalMappingResponse",
    "DescribePrincipalMappingResponseDict",
    "DescribeQuerySuggestionsBlockListRequest",
    "DescribeQuerySuggestionsBlockListRequestDict",
    "DescribeQuerySuggestionsBlockListResponse",
    "DescribeQuerySuggestionsBlockListResponseDict",
    "DescribeQuerySuggestionsConfigRequest",
    "DescribeQuerySuggestionsConfigRequestDict",
    "DescribeQuerySuggestionsConfigResponse",
    "DescribeQuerySuggestionsConfigResponseDict",
    "DescribeRescoreExecutionPlanRequest",
    "DescribeRescoreExecutionPlanRequestDict",
    "DescribeRescoreExecutionPlanResponse",
    "DescribeRescoreExecutionPlanResponseDict",
    "DescribeThesaurusRequest",
    "DescribeThesaurusRequestDict",
    "DescribeThesaurusResponse",
    "DescribeThesaurusResponseDict",
    "DisassociateEntitiesFromExperienceRequest",
    "DisassociateEntitiesFromExperienceRequestDict",
    "DisassociateEntitiesFromExperienceResponse",
    "DisassociateEntitiesFromExperienceResponseDict",
    "DisassociatePersonasFromEntitiesRequest",
    "DisassociatePersonasFromEntitiesRequestDict",
    "DisassociatePersonasFromEntitiesResponse",
    "DisassociatePersonasFromEntitiesResponseDict",
    "Document",
    "DocumentAttribute",
    "DocumentAttributeCondition",
    "DocumentAttributeConditionDict",
    "DocumentAttributeDict",
    "DocumentAttributeTarget",
    "DocumentAttributeTargetDict",
    "DocumentAttributeValue",
    "DocumentAttributeValueCountPair",
    "DocumentAttributeValueCountPairDict",
    "DocumentAttributeValueDict",
    "DocumentDict",
    "DocumentInfo",
    "DocumentInfoDict",
    "DocumentMetadataConfiguration",
    "DocumentMetadataConfigurationDict",
    "DocumentRelevanceConfiguration",
    "DocumentRelevanceConfigurationDict",
    "DocumentsMetadataConfiguration",
    "DocumentsMetadataConfigurationDict",
    "EntityConfiguration",
    "EntityConfigurationDict",
    "EntityDisplayData",
    "EntityDisplayDataDict",
    "EntityPersonaConfiguration",
    "EntityPersonaConfigurationDict",
    "ExpandConfiguration",
    "ExpandConfigurationDict",
    "ExpandedResultItem",
    "ExpandedResultItemDict",
    "ExperienceConfiguration",
    "ExperienceConfigurationDict",
    "ExperienceEndpoint",
    "ExperienceEndpointDict",
    "ExperienceEntitiesSummary",
    "ExperienceEntitiesSummaryDict",
    "ExperiencesSummary",
    "ExperiencesSummaryDict",
    "Facet",
    "FacetDict",
    "FacetResult",
    "FacetResultDict",
    "FailedEntity",
    "FailedEntityDict",
    "FaqStatistics",
    "FaqStatisticsDict",
    "FaqSummary",
    "FaqSummaryDict",
    "FeaturedDocument",
    "FeaturedDocumentDict",
    "FeaturedDocumentMissing",
    "FeaturedDocumentMissingDict",
    "FeaturedDocumentWithMetadata",
    "FeaturedDocumentWithMetadataDict",
    "FeaturedResultsConflictException",
    "FeaturedResultsConflictExceptionDict",
    "FeaturedResultsConflictExceptionError",
    "FeaturedResultsConflictExceptionErrorDict",
    "FeaturedResultsItem",
    "FeaturedResultsItemDict",
    "FeaturedResultsSet",
    "FeaturedResultsSetDict",
    "FeaturedResultsSetSummary",
    "FeaturedResultsSetSummaryDict",
    "FsxConfiguration",
    "FsxConfigurationDict",
    "GetQuerySuggestionsRequest",
    "GetQuerySuggestionsRequestDict",
    "GetQuerySuggestionsResponse",
    "GetQuerySuggestionsResponseDict",
    "GetSnapshotsRequest",
    "GetSnapshotsRequestDict",
    "GetSnapshotsResponse",
    "GetSnapshotsResponseDict",
    "GitHubConfiguration",
    "GitHubConfigurationDict",
    "GitHubDocumentCrawlProperties",
    "GitHubDocumentCrawlPropertiesDict",
    "GoogleDriveConfiguration",
    "GoogleDriveConfigurationDict",
    "GroupMembers",
    "GroupMembersDict",
    "GroupOrderingIdSummary",
    "GroupOrderingIdSummaryDict",
    "GroupSummary",
    "GroupSummaryDict",
    "HierarchicalPrincipal",
    "HierarchicalPrincipalDict",
    "Highlight",
    "HighlightDict",
    "HookConfiguration",
    "HookConfigurationDict",
    "IndexConfigurationSummary",
    "IndexConfigurationSummaryDict",
    "IndexStatistics",
    "IndexStatisticsDict",
    "InlineCustomDocumentEnrichmentConfiguration",
    "InlineCustomDocumentEnrichmentConfigurationDict",
    "InternalServerException",
    "InternalServerExceptionDict",
    "InternalServerExceptionError",
    "InternalServerExceptionErrorDict",
    "InvalidRequestException",
    "InvalidRequestExceptionDict",
    "InvalidRequestExceptionError",
    "InvalidRequestExceptionErrorDict",
    "JiraConfiguration",
    "JiraConfigurationDict",
    "JsonTokenTypeConfiguration",
    "JsonTokenTypeConfigurationDict",
    "JwtTokenTypeConfiguration",
    "JwtTokenTypeConfigurationDict",
    "KendraRankingCapacityUnitsConfiguration",
    "KendraRankingCapacityUnitsConfigurationDict",
    "KendraRankingDocument",
    "KendraRankingDocumentDict",
    "KendraRankingTag",
    "KendraRankingTagDict",
    "ListAccessControlConfigurationsRequest",
    "ListAccessControlConfigurationsRequestDict",
    "ListAccessControlConfigurationsResponse",
    "ListAccessControlConfigurationsResponseDict",
    "ListDataSourceSyncJobsRequest",
    "ListDataSourceSyncJobsRequestDict",
    "ListDataSourceSyncJobsResponse",
    "ListDataSourceSyncJobsResponseDict",
    "ListDataSourcesRequest",
    "ListDataSourcesRequestDict",
    "ListDataSourcesResponse",
    "ListDataSourcesResponseDict",
    "ListEntityPersonasRequest",
    "ListEntityPersonasRequestDict",
    "ListEntityPersonasResponse",
    "ListEntityPersonasResponseDict",
    "ListExperienceEntitiesRequest",
    "ListExperienceEntitiesRequestDict",
    "ListExperienceEntitiesResponse",
    "ListExperienceEntitiesResponseDict",
    "ListExperiencesRequest",
    "ListExperiencesRequestDict",
    "ListExperiencesResponse",
    "ListExperiencesResponseDict",
    "ListFaqsRequest",
    "ListFaqsRequestDict",
    "ListFaqsResponse",
    "ListFaqsResponseDict",
    "ListFeaturedResultsSetsRequest",
    "ListFeaturedResultsSetsRequestDict",
    "ListFeaturedResultsSetsResponse",
    "ListFeaturedResultsSetsResponseDict",
    "ListGroupsOlderThanOrderingIdRequest",
    "ListGroupsOlderThanOrderingIdRequestDict",
    "ListGroupsOlderThanOrderingIdResponse",
    "ListGroupsOlderThanOrderingIdResponseDict",
    "ListIndicesRequest",
    "ListIndicesRequestDict",
    "ListIndicesResponse",
    "ListIndicesResponseDict",
    "ListQuerySuggestionsBlockListsRequest",
    "ListQuerySuggestionsBlockListsRequestDict",
    "ListQuerySuggestionsBlockListsResponse",
    "ListQuerySuggestionsBlockListsResponseDict",
    "ListRescoreExecutionPlansRequest",
    "ListRescoreExecutionPlansRequestDict",
    "ListRescoreExecutionPlansResponse",
    "ListRescoreExecutionPlansResponseDict",
    "ListTagsForResourceRequest",
    "ListTagsForResourceRequestDict",
    "ListTagsForResourceResponse",
    "ListTagsForResourceResponseDict",
    "ListThesauriRequest",
    "ListThesauriRequestDict",
    "ListThesauriResponse",
    "ListThesauriResponseDict",
    "MemberGroup",
    "MemberGroupDict",
    "MemberUser",
    "MemberUserDict",
    "OnPremiseConfiguration",
    "OnPremiseConfigurationDict",
    "OneDriveConfiguration",
    "OneDriveConfigurationDict",
    "OneDriveUsers",
    "OneDriveUsersDict",
    "PersonasSummary",
    "PersonasSummaryDict",
    "Principal",
    "PrincipalDict",
    "ProxyConfiguration",
    "ProxyConfigurationDict",
    "PutPrincipalMappingRequest",
    "PutPrincipalMappingRequestDict",
    "QueryRequest",
    "QueryRequestDict",
    "QueryResult",
    "QueryResultDict",
    "QueryResultItem",
    "QueryResultItemDict",
    "QuerySuggestionsBlockListSummary",
    "QuerySuggestionsBlockListSummaryDict",
    "QuipConfiguration",
    "QuipConfigurationDict",
    "Relevance",
    "RelevanceDict",
    "RelevanceFeedback",
    "RelevanceFeedbackDict",
    "RescoreExecutionPlanSummary",
    "RescoreExecutionPlanSummaryDict",
    "RescoreRequest",
    "RescoreRequestDict",
    "RescoreResult",
    "RescoreResultDict",
    "RescoreResultItem",
    "RescoreResultItemDict",
    "ResourceAlreadyExistException",
    "ResourceAlreadyExistExceptionDict",
    "ResourceAlreadyExistExceptionError",
    "ResourceAlreadyExistExceptionErrorDict",
    "ResourceInUseException",
    "ResourceInUseExceptionDict",
    "ResourceInUseExceptionError",
    "ResourceInUseExceptionErrorDict",
    "ResourceNotFoundException",
    "ResourceNotFoundExceptionDict",
    "ResourceNotFoundExceptionError",
    "ResourceNotFoundExceptionErrorDict",
    "ResourceUnavailableException",
    "ResourceUnavailableExceptionDict",
    "ResourceUnavailableExceptionError",
    "ResourceUnavailableExceptionErrorDict",
    "RetrieveRequest",
    "RetrieveRequestDict",
    "RetrieveResult",
    "RetrieveResultDict",
    "RetrieveResultItem",
    "RetrieveResultItemDict",
    "S3DataSourceConfiguration",
    "S3DataSourceConfigurationDict",
    "S3Path",
    "S3PathDict",
    "SaaSConfiguration",
    "SaaSConfigurationDict",
    "SalesforceChatterFeedConfiguration",
    "SalesforceChatterFeedConfigurationDict",
    "SalesforceConfiguration",
    "SalesforceConfigurationDict",
    "SalesforceCustomKnowledgeArticleTypeConfiguration",
    "SalesforceCustomKnowledgeArticleTypeConfigurationDict",
    "SalesforceKnowledgeArticleConfiguration",
    "SalesforceKnowledgeArticleConfigurationDict",
    "SalesforceStandardKnowledgeArticleTypeConfiguration",
    "SalesforceStandardKnowledgeArticleTypeConfigurationDict",
    "SalesforceStandardObjectAttachmentConfiguration",
    "SalesforceStandardObjectAttachmentConfigurationDict",
    "SalesforceStandardObjectConfiguration",
    "SalesforceStandardObjectConfigurationDict",
    "ScoreAttributes",
    "ScoreAttributesDict",
    "Search",
    "SearchDict",
    "SeedUrlConfiguration",
    "SeedUrlConfigurationDict",
    "ServerSideEncryptionConfiguration",
    "ServerSideEncryptionConfigurationDict",
    "ServiceNowConfiguration",
    "ServiceNowConfigurationDict",
    "ServiceNowKnowledgeArticleConfiguration",
    "ServiceNowKnowledgeArticleConfigurationDict",
    "ServiceNowServiceCatalogConfiguration",
    "ServiceNowServiceCatalogConfigurationDict",
    "ServiceQuotaExceededException",
    "ServiceQuotaExceededExceptionDict",
    "ServiceQuotaExceededExceptionError",
    "ServiceQuotaExceededExceptionErrorDict",
    "SharePointConfiguration",
    "SharePointConfigurationDict",
    "SiteMapsConfiguration",
    "SiteMapsConfigurationDict",
    "SlackConfiguration",
    "SlackConfigurationDict",
    "SortingConfiguration",
    "SortingConfigurationDict",
    "SourceDocument",
    "SourceDocumentDict",
    "SpellCorrectedQuery",
    "SpellCorrectedQueryDict",
    "SpellCorrectionConfiguration",
    "SpellCorrectionConfigurationDict",
    "SqlConfiguration",
    "SqlConfigurationDict",
    "StartDataSourceSyncJobRequest",
    "StartDataSourceSyncJobRequestDict",
    "StartDataSourceSyncJobResponse",
    "StartDataSourceSyncJobResponseDict",
    "StatusAwsKendraFrontendServiceDocumentsApi",
    "StatusAwsKendraFrontendServiceDocumentsApiDict",
    "StopDataSourceSyncJobRequest",
    "StopDataSourceSyncJobRequestDict",
    "SubmitFeedbackRequest",
    "SubmitFeedbackRequestDict",
    "SuggestableConfig",
    "SuggestableConfigDict",
    "Suggestion",
    "SuggestionDict",
    "SuggestionHighlight",
    "SuggestionHighlightDict",
    "SuggestionTextWithHighlights",
    "SuggestionTextWithHighlightsDict",
    "SuggestionValue",
    "SuggestionValueDict",
    "TableCell",
    "TableCellDict",
    "TableExcerpt",
    "TableExcerptDict",
    "TableRow",
    "TableRowDict",
    "TagModel",
    "TagModelDict",
    "TagResourceRequest",
    "TagResourceRequestDict",
    "TemplateConfiguration",
    "TemplateConfigurationDict",
    "TextDocumentStatistics",
    "TextDocumentStatisticsDict",
    "TextWithHighlights",
    "TextWithHighlightsDict",
    "ThesaurusSummary",
    "ThesaurusSummaryDict",
    "ThrottlingException",
    "ThrottlingExceptionDict",
    "ThrottlingExceptionError",
    "ThrottlingExceptionErrorDict",
    "TimeRange",
    "TimeRangeDict",
    "UntagResourceRequest",
    "UntagResourceRequestDict",
    "UpdateAccessControlConfigurationRequest",
    "UpdateAccessControlConfigurationRequestDict",
    "UpdateDataSourceRequest",
    "UpdateDataSourceRequestDict",
    "UpdateExperienceRequest",
    "UpdateExperienceRequestDict",
    "UpdateFeaturedResultsSetRequest",
    "UpdateFeaturedResultsSetRequestDict",
    "UpdateFeaturedResultsSetResponse",
    "UpdateFeaturedResultsSetResponseDict",
    "UpdateIndexRequest",
    "UpdateIndexRequestDict",
    "UpdateQuerySuggestionsBlockListRequest",
    "UpdateQuerySuggestionsBlockListRequestDict",
    "UpdateQuerySuggestionsConfigRequest",
    "UpdateQuerySuggestionsConfigRequestDict",
    "UpdateRescoreExecutionPlanRequest",
    "UpdateRescoreExecutionPlanRequestDict",
    "UpdateThesaurusRequest",
    "UpdateThesaurusRequestDict",
    "Urls",
    "UrlsDict",
    "UserContext",
    "UserContextDict",
    "UserGroupResolutionConfiguration",
    "UserGroupResolutionConfigurationDict",
    "UserIdentityConfiguration",
    "UserIdentityConfigurationDict",
    "UserTokenConfiguration",
    "UserTokenConfigurationDict",
    "ValidationException",
    "ValidationExceptionDict",
    "ValidationExceptionError",
    "ValidationExceptionErrorDict",
    "WarningModel",
    "WarningModelDict",
    "WebCrawlerConfiguration",
    "WebCrawlerConfigurationDict",
    "WorkDocsConfiguration",
    "WorkDocsConfigurationDict",
]

DocumentAttributeValueCountPair.model_rebuild()
FacetResult.model_rebuild()
QueryResult.model_rebuild()
