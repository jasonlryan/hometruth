# What happened about a property concern?

KAN-56 data contract, updated after the phase-two backend merge on 5 December 2026. Maya should be able to ask about the staining once and receive a dated, cited account. The existing records can support the original observation and follow-up through a proposal. To attribute a later invoice or inspection to that concern, HomeTruth needs to remember who reviewed the connection and the evidence for it.

## Ontology and records

| Concept | Physical source or design decision |
|---|---|
| Property and Property Person | Resolve the selected properties.id and current property_people relationship for the authenticated principal. Check operation permission and relationship dates. |
| Document and Property Document | Read the active private userDocuments upload through its active property_documents link to this home. Reuse the current uploader access policy. |
| Evidence Source and Property Fact | Resolve evidence_sources to a versioned passage, page and locator. A property_facts row can carry one attributable claim. Access to the fact alone cannot release its private source. |
| Task / reminder | A survey follow-up in property_tasks refers to its EvidenceSource through source_model and source_id. Validate the home, task assignment and original passage. Task status records workflow progress. |
| Quote Request and approval | quote_requests carries task_id, property_id, evidence_source_id, source cycle, current revision and approved revision. Earlier unsent drafts have no independent revision table. |
| Delivery attempt and contractor reply | quote_dispatches refers to the specific request and sent revision. contractor_quotations identifies the request and dispatch. Preserve the synthetic flag. A proposal supports only proposed work. |
| Property Concern (`property_concerns`) | Stable identifier scoped to one home. Anchor it to reviewed observation evidence. Its identifier survives corrections. Archiving removes it from active selection without implying the repair succeeded. |
| Reviewed evidence association (`concern_associations`, `concern_association_revisions`) | One concern, one versioned source passage and one supported assertion per revision. Multiple sources may concern the same issue. Existing task and quote relations remain authoritative for workflow. |

The authenticated backend stores the reviewer's decision, checks home and document access and returns a dated account. The migration leaves existing homes with zero inferred links. A reviewer must establish the connection between a concern and the source passage. [Merged API and migration](https://github.com/jasonlryan/HomeTruth-be/pull/45)

## Association contract

The server derives actor and review time. Require a current contributor with permission to read the source, an explicit review decision, nonblank basis, matching property and exact passage version. The reviewer confirms that this source concerns this finding. Source author is separately unknown, attributed in the passage, or independently attested with a reference. Upload and review identity cannot establish authorship or independence.

Accept only observation, recorded work and inspection observation as documentary assertion kinds in v1. Require what was observed or done and its cited passage. Inspection requires the tested scope and any stated limits. Keep event date nullable and distinct from the source date. Preserve the text's degree of certainty. Reject an arbitrary kind such as “resolved”, missing basis, stale digest, inaccessible evidence or cross-home association. Explicit invoice references can suggest a match for review.

A correction creates a superseding revision. Record the prior revision, reason, actor and time. Use expected revision on write and an idempotency key for retries. A disputed association cannot silently support a definitive conclusion. Where two currently accessible sources disagree, attribute both accounts and preserve the uncertainty. Withdrawing a link or source suppresses dependent assertions, quotations and derived hints, including in a resumed conversation. Review history confers no new right to source content.

## Service boundary and example

Existing routes at BE 28d137e include GET /api/property-records/:propertyId/tasks/:taskId/passage and GET /api/property-records/:propertyId/tasks/:taskId/quote-request under their respective feature flags. The latter takes its principal from authentication. For the synthetic quote-service fixture (home 1, assigned task 3), the route is GET /api/property-records/1/tasks/3/quote-request. Its controller wraps the service result in success and data. Before a draft, data.request is null. When present, the response includes revision, dispatches, quotation and evidenceAvailable. A snapshot with withdrawn source access cannot supply a passage for the account.

Proposed read operation: authenticated principal from session; selected home, original question and optionally a resolved concern from Ask. Resolve a unique accessible concern or return only readable choices. Traverse the checked survey, task and quote chain. Load current reviewed associations, resolve each citation and recheck relationship, source, revision and decision immediately before returning. Recompute if access changes. Return dated assertions with speaker, source locator and limits. When evidence is missing, answer the supported part. Request confirmation only for a concrete, readable candidate whose association matters. Saving confirmation is a separate authorised write. A read does not publish to a buyer or change the record.

For the KAN-50 example, the survey observed staining on 10 January. Once the invoice is linked, the account may say the contractor recorded resealing on 11 February in an invoice dated 12 February. A separately linked inspection supports a dry joint during the 19 March water test. Internal damp was outside that inspection. If the invoice is withdrawn, omit the resealing claim while retaining any independently readable inspection observation. Payment, cause and lasting resolution each need their own evidence.

## Implementation gate

The phase-two migration and rollback were rehearsed in isolated MySQL. The real HTTP rehearsal covered competing corrections, disputed reviews, second-owner denial, withdrawal of the invoice while the independent inspection remained readable, and ended home access. The next acceptance gate is a typed question in Ask with held, missing and subsequently withdrawn evidence. [Backend API contract](https://github.com/jasonlryan/HomeTruth-be/blob/d85a19a/docs/property-concern-account.md)

[Discovery evidence](../discovery/kan50/README.md) · [KAN-56](https://jasonryanhello.atlassian.net/browse/KAN-56)
