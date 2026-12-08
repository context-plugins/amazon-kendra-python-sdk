<!-- Generated file — do not edit; regenerated with the SDK. -->

# Operations — operations

Accessor: `client.operations` · Source: `amazon_kendra/apis/operations.py` · 21 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.operations.associate_entities_to_experience

- **Route**: `POST /#AssociateEntitiesToExperience`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def associate_entities_to_experience(x_amz_target: XAmzTargetAssociateEntitiesToExperienceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AssociateEntitiesToExperienceErrorBody]`
- **Error**: `AssociateEntitiesToExperienceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAssociateEntitiesToExperienceOrStr` | `amazon_kendra/models/enums/x_amz_target_associate_entities_to_experience.py` |
| `AssociateEntitiesToExperienceErrorBody` | `amazon_kendra/errors/associate_entities_to_experience_error.py` |

### client.operations.associate_personas_to_entities

- **Route**: `POST /#AssociatePersonasToEntities`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def associate_personas_to_entities(x_amz_target: XAmzTargetAssociatePersonasToEntitiesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AssociatePersonasToEntitiesErrorBody]`
- **Error**: `AssociatePersonasToEntitiesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAssociatePersonasToEntitiesOrStr` | `amazon_kendra/models/enums/x_amz_target_associate_personas_to_entities.py` |
| `AssociatePersonasToEntitiesErrorBody` | `amazon_kendra/errors/associate_personas_to_entities_error.py` |

### client.operations.batch_get_document_status2

- **Route**: `POST /#BatchGetDocumentStatus`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def batch_get_document_status2(x_amz_target: XAmzTargetBatchGetDocumentStatusOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, BatchGetDocumentStatus2ErrorBody]`
- **Error**: `BatchGetDocumentStatus2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetBatchGetDocumentStatusOrStr` | `amazon_kendra/models/enums/x_amz_target_batch_get_document_status.py` |
| `BatchGetDocumentStatus2ErrorBody` | `amazon_kendra/errors/batch_get_document_status2_error.py` |

### client.operations.clear_query_suggestions

- **Route**: `POST /#ClearQuerySuggestions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def clear_query_suggestions(x_amz_target: XAmzTargetAwsKendraFrontendServiceOperationsApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ClearQuerySuggestionsErrorBody]`
- **Error**: `ClearQuerySuggestionsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsKendraFrontendServiceOperationsApiOrStr` | `amazon_kendra/models/enums/x_amz_target_aws_kendra_frontend_service_operations_api.py` |
| `ClearQuerySuggestionsErrorBody` | `amazon_kendra/errors/clear_query_suggestions_error.py` |

### client.operations.describe_query_suggestions_config

- **Route**: `POST /#DescribeQuerySuggestionsConfig`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_query_suggestions_config(x_amz_target: XAmzTargetDescribeQuerySuggestionsConfigOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeQuerySuggestionsConfigErrorBody]`
- **Error**: `DescribeQuerySuggestionsConfigErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeQuerySuggestionsConfigOrStr` | `amazon_kendra/models/enums/x_amz_target_describe_query_suggestions_config.py` |
| `DescribeQuerySuggestionsConfigErrorBody` | `amazon_kendra/errors/describe_query_suggestions_config_error.py` |

### client.operations.disassociate_entities_from_experience

- **Route**: `POST /#DisassociateEntitiesFromExperience`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def disassociate_entities_from_experience(x_amz_target: XAmzTargetDisassociateEntitiesFromExperienceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DisassociateEntitiesFromExperienceErrorBody]`
- **Error**: `DisassociateEntitiesFromExperienceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDisassociateEntitiesFromExperienceOrStr` | `amazon_kendra/models/enums/x_amz_target_disassociate_entities_from_experience.py` |
| `DisassociateEntitiesFromExperienceErrorBody` | `amazon_kendra/errors/disassociate_entities_from_experience_error.py` |

### client.operations.disassociate_personas_from_entities

- **Route**: `POST /#DisassociatePersonasFromEntities`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def disassociate_personas_from_entities(x_amz_target: XAmzTargetDisassociatePersonasFromEntitiesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DisassociatePersonasFromEntitiesErrorBody]`
- **Error**: `DisassociatePersonasFromEntitiesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDisassociatePersonasFromEntitiesOrStr` | `amazon_kendra/models/enums/x_amz_target_disassociate_personas_from_entities.py` |
| `DisassociatePersonasFromEntitiesErrorBody` | `amazon_kendra/errors/disassociate_personas_from_entities_error.py` |

### client.operations.get_snapshots

- **Route**: `POST /#GetSnapshots`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_snapshots(x_amz_target: XAmzTargetGetSnapshotsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetSnapshotsErrorBody]`
- **Error**: `GetSnapshotsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetSnapshotsOrStr` | `amazon_kendra/models/enums/x_amz_target_get_snapshots.py` |
| `GetSnapshotsErrorBody` | `amazon_kendra/errors/get_snapshots_error.py` |

### client.operations.list_entity_personas

- **Route**: `POST /#ListEntityPersonas`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_entity_personas(x_amz_target: XAmzTargetListEntityPersonasOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListEntityPersonasErrorBody]`
- **Error**: `ListEntityPersonasErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListEntityPersonasOrStr` | `amazon_kendra/models/enums/x_amz_target_list_entity_personas.py` |
| `ListEntityPersonasErrorBody` | `amazon_kendra/errors/list_entity_personas_error.py` |

### client.operations.list_experience_entities

- **Route**: `POST /#ListExperienceEntities`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_experience_entities(x_amz_target: XAmzTargetListExperienceEntitiesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListExperienceEntitiesErrorBody]`
- **Error**: `ListExperienceEntitiesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListExperienceEntitiesOrStr` | `amazon_kendra/models/enums/x_amz_target_list_experience_entities.py` |
| `ListExperienceEntitiesErrorBody` | `amazon_kendra/errors/list_experience_entities_error.py` |

### client.operations.list_groups_older_than_ordering_id

- **Route**: `POST /#ListGroupsOlderThanOrderingId`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_groups_older_than_ordering_id(x_amz_target: XAmzTargetListGroupsOlderThanOrderingIdOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListGroupsOlderThanOrderingIdErrorBody]`
- **Error**: `ListGroupsOlderThanOrderingIdErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListGroupsOlderThanOrderingIdOrStr` | `amazon_kendra/models/enums/x_amz_target_list_groups_older_than_ordering_id.py` |
| `ListGroupsOlderThanOrderingIdErrorBody` | `amazon_kendra/errors/list_groups_older_than_ordering_id_error.py` |

### client.operations.list_indices

- **Route**: `POST /#ListIndices`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_indices(x_amz_target: XAmzTargetListIndicesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListIndicesErrorBody]`
- **Error**: `ListIndicesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListIndicesOrStr` | `amazon_kendra/models/enums/x_amz_target_list_indices.py` |
| `ListIndicesErrorBody` | `amazon_kendra/errors/list_indices_error.py` |

### client.operations.list_tags_for_resource

- **Route**: `POST /#ListTagsForResource`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_tags_for_resource(x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListTagsForResourceErrorBody]`
- **Error**: `ListTagsForResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListTagsForResourceOrStr` | `amazon_kendra/models/enums/x_amz_target_list_tags_for_resource.py` |
| `ListTagsForResourceErrorBody` | `amazon_kendra/errors/list_tags_for_resource_error.py` |

### client.operations.list_thesauri

- **Route**: `POST /#ListThesauri`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_thesauri(x_amz_target: XAmzTargetListThesauriOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListThesauriErrorBody]`
- **Error**: `ListThesauriErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListThesauriOrStr` | `amazon_kendra/models/enums/x_amz_target_list_thesauri.py` |
| `ListThesauriErrorBody` | `amazon_kendra/errors/list_thesauri_error.py` |

### client.operations.query

- **Route**: `POST /#Query`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def query(x_amz_target: XAmzTargetQueryOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, QueryErrorBody]`
- **Error**: `QueryErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetQueryOrStr` | `amazon_kendra/models/enums/x_amz_target_query.py` |
| `QueryErrorBody` | `amazon_kendra/errors/query_error.py` |

### client.operations.rescore

- **Route**: `POST /#Rescore`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def rescore(x_amz_target: XAmzTargetRescoreOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RescoreErrorBody]`
- **Error**: `RescoreErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetRescoreOrStr` | `amazon_kendra/models/enums/x_amz_target_rescore.py` |
| `RescoreErrorBody` | `amazon_kendra/errors/rescore_error.py` |

### client.operations.retrieve

- **Route**: `POST /#Retrieve`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def retrieve(x_amz_target: XAmzTargetRetrieveOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RetrieveErrorBody]`
- **Error**: `RetrieveErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetRetrieveOrStr` | `amazon_kendra/models/enums/x_amz_target_retrieve.py` |
| `RetrieveErrorBody` | `amazon_kendra/errors/retrieve_error.py` |

### client.operations.submit_feedback

- **Route**: `POST /#SubmitFeedback`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def submit_feedback(x_amz_target: XAmzTargetSubmitFeedbackOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, SubmitFeedbackErrorBody]`
- **Error**: `SubmitFeedbackErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetSubmitFeedbackOrStr` | `amazon_kendra/models/enums/x_amz_target_submit_feedback.py` |
| `SubmitFeedbackErrorBody` | `amazon_kendra/errors/submit_feedback_error.py` |

### client.operations.tag_resource

- **Route**: `POST /#TagResource`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def tag_resource(x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, TagResourceErrorBody]`
- **Error**: `TagResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetTagResourceOrStr` | `amazon_kendra/models/enums/x_amz_target_tag_resource.py` |
| `TagResourceErrorBody` | `amazon_kendra/errors/tag_resource_error.py` |

### client.operations.untag_resource

- **Route**: `POST /#UntagResource`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def untag_resource(x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UntagResourceErrorBody]`
- **Error**: `UntagResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUntagResourceOrStr` | `amazon_kendra/models/enums/x_amz_target_untag_resource.py` |
| `UntagResourceErrorBody` | `amazon_kendra/errors/untag_resource_error.py` |

### client.operations.update_query_suggestions_config

- **Route**: `POST /#UpdateQuerySuggestionsConfig`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_query_suggestions_config(x_amz_target: XAmzTargetUpdateQuerySuggestionsConfigOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateQuerySuggestionsConfigErrorBody]`
- **Error**: `UpdateQuerySuggestionsConfigErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateQuerySuggestionsConfigOrStr` | `amazon_kendra/models/enums/x_amz_target_update_query_suggestions_config.py` |
| `UpdateQuerySuggestionsConfigErrorBody` | `amazon_kendra/errors/update_query_suggestions_config_error.py` |

