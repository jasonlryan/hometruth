# HomeTruth scalable memory architecture

**Decision:** Approved target architecture; phased implementation required  
**Date:** 3 December 2026  
**Scope:** Internal homeowner experience and outcome-driven orchestration (ODO)

## Decision and implementation status

HomeTruth remembers through authoritative domain records and permissioned evidence. Each agent receives a fresh, minimal projection for its task. Neither a conversation transcript, provider session nor vector search result is the source of truth. Durable memory serves the person, the property, or a particular person's relationship with a property; it does not belong to an agent.

This document extends the [domain model](hometruth-domain-model.md) and [implemented V1 property-aware retrieval architecture](property-aware-retrieval-architecture.md). KAN-50 supplies the evidence-chain mapping and synthetic demonstration proof; this decision generalises that work into a scalable memory contract. V1 retrieval is implemented, while the new lifecycle and orchestration guarantees in this document are targets. The agent SDK specification currently exists only in the source workspace and is not a published main-branch contract. It is a target contract, not evidence that new tables, access policies, background jobs or ODO persistence already exist. Existing backend models include users, properties and property-person relationships, documents, property facts and evidence sources, home items and their evidence/answers, tasks and appliance runs. Qdrant document indexing exists. Their presence does not prove the lifecycle and general orchestration guarantees below. The appliance run adapter is a starting point, not a general memory platform. The existing single `property_facts.evidence_source_id` cannot represent reconciled facts with several sources without an explicit association.

The first implementation workstream is **KAN-51**: close the identified current-source authorisation gap in selected-home fact/task context built by `unifiedRetrievalService`. That focused work is one step toward this target, not delivery of the whole architecture.

Before implementation, map every concept to models and migrations on the backend target branch and the Admin ontology. Record present, missing and proposed mappings in the ticket. Existing domain records should be extended only where their semantics fit. No migration follows from this document alone.

## Subjects, access and lifecycle

| Memory subject | Examples | Lifecycle and access |
| --- | --- | --- |
| Person | Communication preferences, personally expressed needs | Follows the person; does not become visible to other occupants or transfer with a property. |
| Property | Roof repair history, appliance identity, verified building facts | Remains attached to the home, with provenance; visibility depends on current permissions and disclosure rules. Property scope does not mean public or automatically transferable. |
| Person at property | Responsibilities, an occupant's observation, a homeowner's unfinished intention | Anchored to the particular relationship and effective dates. Ending a relationship does not copy private material to the next occupant or delete independent property history. |

Subject answers **what or whom is this about**. Access answers **who may read or change it, for which purpose, now**. Store subject identity separately from the creating actor, controlling owner, current grants and disclosure policy. A document may evidence a property fact while remaining private to its uploader. An observation by a person about their home does not automatically become a confirmed property fact.

At a move, close or change the relevant person-property relationship using effective dates. Re-evaluate reads, pending runs, evidence links and grants immediately. Personal preferences follow their subject; historical property records retain their subject; relationship-specific material stays bounded to its original relationship. Any transfer or disclosure requires a deliberate policy and appropriate consent. Do not retag the old home's memory as belonging to the new home.

### What applies now and what can be recalled later

For each memory, distinguish its subject, its purpose, the period during which it can guide an action, and who may recall it later. “On the record” means a domain service deliberately retained an attributable statement or event, with its date and available evidence. This applies to personal and relationship history as well as property history. Recording a statement preserves who said it and what supports it. Verification, retention and permission to share are separate decisions.

| Example | How HomeTruth uses it |
| --- | --- |
| Maya prefers concise answers and usually pays by card. | These are personal defaults. Tone shapes an answer. A payment-method preference can preselect a method while preparing a payment. Spending requires separate, current authority. General memory holds the preference, never card credentials. |
| Maya chooses her business card specifically for her rental flat. | For Maya at that flat, the applicable explicit override takes precedence over her personal default. Another occupant has their own preferences. Ending Maya’s relationship ends the override’s use for future actions there. |
| Maya approves a £120 boiler quote, the engineer reports a service, and a receipt later records payment. | Keep three linked records with their own subjects, dates and sources. Approval belongs to Maya at the home, the service concerns the boiler, and the payment belongs to Maya’s transaction history. A later preference change leaves the dated events intact. |
| Maya is comparing Tuesday and Thursday for the visit. | Keep the options in temporary working context while scheduling. On booking, record the confirmed appointment and expire the comparison under the run policy. |

Closing a relationship ends its operational defaults. Historical recall needs a deliberate retention basis and a current read permission for the particular record. For example, Maya may still have her own receipt after moving even if access to the old home’s shared survey has ended. The incoming owner can receive a deliberately disclosed service statement under the handover policy. Maya’s payment details and preferences stay private. Review historical access by record type before implementing handover.

**Acceptance before a memory migration.** Give Maya two homes and a co-owner. Rehearse “How do I usually pay?”, an explicit payment-method override for one home, and a quote approval without payment. After Maya moves, “Book my usual engineer” must resolve the current home and applicable preference. “Who serviced my previous boiler?” may draw on her retained, currently readable evidence, and must explain when that evidence is unavailable. Check the incoming owner’s view separately. None of these scenarios requires implementing payment processing. The current user preference model covers communication tone and style. The payment, override and post-move examples above are target behaviour awaiting implementation and verification.

## Authoritative records and typed associations

Use relational records for identity, ownership, dates, status and domain actions. Preserve typed associations between a claim or outcome and each supporting or contradicting source, with source revision, passage locator, provenance, capture time, observed time, confidence and verification state. Distinguish a reported observation, extraction, inference, reviewed fact and completed action. Confidence is not permission or verification.

Proposed concepts include a durable **Issue** for a condition being investigated or resolved and an Issue-to-evidence association. An Issue has a stable ID, subject, description, accountable actor, observed dates, lifecycle and resolution evidence. It can connect observations, documents, facts, tasks and outcomes without turning all of them into chat text. These are ontology proposals until mapped and approved; do not silently label a task, answer or fact as an implemented Issue. Avoid a universal untyped memory blob or a second copy of existing domain truth. A future graph is a projection of those records and typed relationships.

The same source may support several records, and a record may have several sources. Record both support and contradiction. Do not infer causation from proximity: a street leak and a damp roof may be separate issues. Store an explicit proposed causal association, its evidence and review state when investigation warrants one.

## Accountable writes

A domain service owns every durable write. ODO and specialists propose typed changes; they cannot persist arbitrary model text as accepted truth. Validate schema, actor permission, subject, evidence references and current record version at commit time. Apply the domain's review or confirmation rule; preserve existing user authorisation for already authorised routine actions. A proposal remains visibly unconfirmed until its required approval is satisfied.

Record initiating actor, executing service/agent revision, root run and logical step, purpose, previous version, evidence and outcome. Use a server-enforced idempotency key bound to actor, subject, operation and an input fingerprint. Repeated identical delivery returns the original result; changed input under the same key conflicts. Enforce uniqueness and atomic domain transitions; a model retry must not create another task, Issue, fact or document import.

Correct by creating a revision or explicit supersession with reason and provenance, and invalidating dependent projections. Preserve the ability to explain the prior decision without retaining data that a deletion policy requires removing. A source correction can invalidate an inferred answer without rewriting the historical observation. Distinguish expiry of a temporary proposal, stale knowledge requiring revalidation, closure of an Issue and deletion of a record. Assign retention by record type and purpose, including audit minimisation; do not apply the SDK's proposed 30-day run-review lifetime to all domain memory.

## Retrieval and evidence safety

Resolve the authenticated principal, intended subject, current relationships and permitted operation before retrieval. Read structured records first where possible, then retrieve only relevant evidence. Qdrant is a replaceable candidate index. Payload filters narrow the search; they never authorise a passage. Before a candidate, snippet, title, citation, answer cache or download link is returned, resolve its authoritative record and recheck current source and subject permissions, source revision, deletion status and grant/purpose constraints. Recheck before a derived write and after long-running tool work. Fail closed when those checks cannot complete.

Revocation, source deletion and relationship loss must stop the next HomeTruth read even while index cleanup is pending. Do not render stale vector payload text before this gate. Invalidate dependent results or mark them unavailable; retain only permissible provenance. A fact with an independent, still-valid source may remain usable, but private quotations and citations must not leak through it. Reconcile conflicting sources and expose uncertainty rather than silently choosing the nearest embedding. Provider IDs and shared collections confer no access. Already exported content cannot be recalled; disclosure policy must say so.

Partner reporting stays aggregate-only by default. Individual property, profile, document or behavioural access remains a separate explicit-consent path governed by the [partner scope](b2b2c-partner-programme-scope.md) and the separately proposed external-agent owner-grant plan (not yet published on documentation main).

## External agents and connectors

Apply the [platform decision for delegated agent access](platform-agent-access.md) to memory reads. Intersect current person, property and source rights with the client's active grant before returning a claim or citation.

## ODO orchestration state

ODO owns progress toward the homeowner's authorised outcome. Keep durable run state separate from domain knowledge: initiating principal, scoped subject IDs, requested outcome, authorised operations, pinned policy/agent revisions, step and parent-child correlation, budgets, deadlines, status, typed results, approvals and recoverable checkpoint references. Proposed states include queued, running, awaiting decision, retryable failure, completed, cancelled and expired; define allowed transitions per operation before coding. A completed run does not itself establish a confirmed domain fact.

Resume from committed steps with idempotent effects and optimistic concurrency or conditional transitions. Rebuild context and revalidate permissions and source versions at each resume. Do not replay a provider transcript as authority or resume under the worker's broader identity. Cancellation, expiry or permission loss suppress late completion. Temporary search candidates and tool payloads expire under a declared run policy; confirmed domain outcomes follow their own lifecycle. Log correlation, decision and usage metadata without copying sensitive source bodies into unrestricted logs. Synchronous appliance execution can precede durable queues; adding workers or schedules requires an explicit implementation decision.

## Derived index lifecycle

Use a durable outbox or equivalent recoverable change record tied to the domain transaction for create, update, supersede, revoke and delete events. Index jobs reference authoritative IDs and immutable revisions; deterministic point IDs and revision checks prevent retries or late jobs from resurrecting stale content. Keep subject, source and revision metadata, index schema/chunker/embedding version, status, attempt count and last error. Measure queue age and failures and repair drift by reconciling records with projections.

Rebuild into a versioned collection, verify completeness, boundary fixtures and citations, then switch routing with rollback to a compatible generation. Keep authoritative read gates active throughout. Tombstones and revision checks prevent reindexing deleted sources; retention policy determines eventual tombstone removal. Re-embedding changes retrieval representation, not factual or review status. Deletion must cover chunks, caches and derived snippets, with evidence of retry and reconciliation. The read gate provides immediate denial; eventual cleanup supplies physical removal. Do not claim guaranteed deletion propagation until the real dependency path has been verified.

## Delivery phases and acceptance gates

1. **Contract and fixtures, before migrations.** Map ontology entities and physical records; classify implemented versus proposed associations, run state and index lifecycle. Define exact schemas, permissions, retention, conflict and transition rules. Build synthetic roof and street-leak fixtures with observations, dated sources, permission ownership, contradictions and proposed Issue links. Rehearse both existing-evidence and initially-missing-evidence journeys. Record results and missing mappings in the ticket before proposing schema changes. Executable discovery evidence: [KAN-8 roof/incident contract](../discovery/kan8/README.md) and [KAN-50 survey/work chain](../discovery/kan50/README.md).
2. **Authoritative persistence.** Introduce only reviewed gaps such as Issue/evidence or multi-source associations, with migration, backfill and rollback plans. Verify idempotent concurrent writes, conflicting-key rejection, revision conflicts, correction/supersession, expiry and retained provenance. A retry must produce one durable outcome. Review proposed versus confirmed material separately.
3. **Permissioned retrieval and index lifecycle.** Verify home/person isolation, document permission loss with property permission retained, move/relationship termination, revocation during a run, deleted or corrected sources, stale vectors, stale caches and out-of-order indexing. Exercise the real configured Qdrant path as well as focused tests. Rebuild and recovery must not resurrect revoked content. Missing dependencies are recorded as verification gaps.
4. **ODO continuity and user experience.** Verify interrupted and concurrent run recovery, duplicate delivery, lost permissions on resume, cancelled/expired runs, budgets and late results. Complete the roof and street-leak journeys using the same records across agent, UI and demo data. Show source-backed conclusions, honest unknowns and actionable next steps; ask only for a genuine ambiguity or required decision. Review evidence before enabling broader orchestration.

The roof fixture must distinguish an occupant's report from confirmed roof damage, link inspection and repair evidence, preserve a correction or contradictory inspection, and resolve only against suitable completion evidence. The street-leak fixture must preserve the observed location and uncertain property relevance, record reporting/follow-up, and avoid inventing responsibility or causation. Cross-home sources must be denied. Moving the reporting person must neither transfer private evidence to the next occupant nor move the property history. Both fixtures must pass with evidence initially present and initially absent, including a safe unknown when a suitable source cannot be obtained.

Each implementation ticket records exact base/head, tests, actual configured dependency results, remaining limitations and reviewed acceptance evidence under the [delivery playbook](agent-delivery-playbook.md). Documentation publication approves the architectural direction; it does not certify runtime behaviour or authorise migrations without that delivery work.

## Private questions, remembered plans and the home record

Product decision, 4 December 2026. Asking a question creates a private conversation. Saving a personal preference, remembering a plan for a particular home, adding a property fact and disclosing it to an incoming owner are distinct actions. HomeTruth should carry out the action expressed in the homeowner’s words. An explicit instruction to save a particular statement supplies confirmation for that save; sharing it with a new audience has its own authority.

| Garden example | Destination and lifecycle |
| --- | --- |
| “What plants should I buy?” | Answer privately. The question creates no property fact and confers no permission to share. |
| “Remember I like low-maintenance plants.” | Person preference, available to that person across homes. |
| “Remember my £3,000 border plan for this garden.” | Private Person–Property plan. End its active reminders at move-out. Any authorised historical recall remains with its original person and home. |
| “Add the hedge we planted in March and its care instructions to the home record.” | Record the confirmed work with attribution. It is eligible for deliberate handover of that statement. |
| “I spent £30,000 landscaping.” | Treat completed work, actual cost and invoice as independently controlled items. Cost starts private and requires an explicit choice to include it. Report the amount as owner-reported or supported by evidence as applicable. It supplies no estimate of increased market value. |

The incoming owner sees the selected work and care details on an authorised handover. The outgoing owner’s chat, preferences, budget, payment details and private files stay outside it. Someone receiving an attributed statement may have no permission to inspect its source. If evidence becomes inaccessible, recheck what the viewer can verify. A deleted source must never grant broader access. Current co-owner access and future-owner disclosure require separate checks.

Map Person, Property, dated Property Person relationship, Property Fact, Evidence Source and Property Document before schema changes. A field-level disclosure decision must identify the exact statement revision, authorising actor, recipient, purpose and effective state. Verify whether the ontology and database represent this decision; record missing mappings before implementation.

## Who can authorise a home handover?

Product design, 4 December 2026. A handover grants a named incoming person access to a specified revision of a statement. Recording work for today's household and sending it to tomorrow's household are separate audience decisions. The following rules are the proposed first implementation contract for KAN-55.

| Item | During ownership | Authority for handover | After the move |
| --- | --- | --- | --- |
| Private question, personal preference, garden budget or unfinished plan | Maya can recall her own saved material. Home-specific plans are tied to her dated relationship. | Excluded from the handover picker by default. Maya may deliberately author a new statement about completed work. | Personal preferences stay with Maya. An ended relationship stops active reminders. Any retained private history stays scoped to Maya and the original home. |
| Hedge planted, drainage installed, boiler serviced | Current authorised readers may see the recorded event. Maya may attest to work she knows about. | An outgoing owner with current handover authority may disclose their own attributed statement. No routine second signature for a single-person attestation. Reuse another person's statement only with their explicit onward-sharing grant for this recipient and purpose. | The verified recipient sees the selected statement and attribution. A new membership must not expose the old household's undisclosed facts through Ask, search or direct record reads. |
| Jointly attributed or disputed work | Preserve individual attributions and any dispute. | A representation in both owners' names needs both approvals for that revision, or recorded delegation covering it. If one declines, omit the joint representation. Either can independently attest to what they know in their own name. | Display only accepted attributions. Keep the other owner's private position private. |
| £30,000 actual cost | Maya's payment is distinct from the works and from the £3,000 plan. | A payer may explicitly disclose their own amount. A combined amount attributed to two payers needs both authorities. Private source-derived amounts cannot be republished by a co-owner who lacks onward authority. | Show the exact authorised amount and attribution. Never turn spend into an estimate of added value. |
| Invoice, receipt or survey | The source controller retains private access. A co-owner who can see a fact may still have no access to the file. | Sharing the statement grants no file rights. Separate source disclosure needs a recorded controller, authority to release that version, named recipient and purpose. Where control or third-party details are unresolved, offer statement-only handover. | Check source rights on each open, including direct links. A withdrawn or deleted source cannot be opened. An independently authorised statement may remain owner-reported; remove any claim of current verification that depended on that source. |
| Supplier instruction or open quote | Existing person, relationship and action authority govern use. | Handover of a service history entry grants no authority to order, book, pay or dispatch. | An incoming owner must authorise their own action. Maya's retained invoice stays available to her only under her continuing rights. |

### Data and ODO contract

1. Prepare a private draft from the homeowner's instruction. Resolve the home, current actors, recipient identity, exact fields, attribution and evidence rights in the backend. Show what the recipient would receive. An explicit, fully scoped instruction authorises those fields once; ask only for genuinely missing authority or information. A refusal for one item must leave independently authorised items usable.
2. Bind each approval to its authorising actor, authority basis, home, recipient, purpose, field and revision. Current owner status, a primary-owner flag, or document upload alone is insufficient proof of onward authority over another person's material. For v1, offer a sender's own attestation or collect the missing specific approval. Unresolved authority defaults to omission.
3. A pending, expired, wrong-account or wrong-home invitation exposes no statement, amount, file or identifying preview. Activate only after authenticated acceptance by the intended recipient and validation of the incoming relationship and effective date. Capture outbound authority while it is current; use the accepted grant for continuing reads after the outgoing relationship ends. Cancel a still-pending offer if its sender's authority ends before activation. Retries must produce one grant.
4. A material correction creates a new revision. Recheck the affected approvals; suppress a disputed or retracted revision while replacement is pending. Withdrawal stops future in-app access to the affected statement or attachment, including Ask, history and search. Preserve a minimal audit receipt under its own access policy. Explain that a recipient may already have exported a copy.
5. Implement one access check for recipient reads before enabling the UI. Proof must cover garden and boiler examples using Maya, a co-owner with different evidence rights, an incoming owner and a wrong recipient. Exercise direct routes, generated answers, cached results, correction, withdrawal, owner departure, revocation and duplicate acceptance. Use synthetic records for all rehearsals.

Existing mappings include users, properties, property_people, property_facts, evidence_sources, property_documents, userDocuments and chat_histories. Profile preferences cover limited personal settings. Existing consent_records describe processing and partner purposes. Missing mappings to specify in KAN-55 include a private saved plan tied to a dated relationship, independently selectable statement revisions, field-level onward authority/delegation, and a recipient-bound handover with acceptance and withdrawal. KAN-54's source_access markers control current evidence visibility; they cannot serve as transfer grants. No grant may be inferred by backfilling legacy conversations or ambiguous property facts.

### Recording and handing over a field

Product decision approved 4 December 2026. Recording a fact answers what happened at the home. A handover records who may see specified fields of that fact. A new owner starts with no access to the outgoing household's undisclosed history.

| Field | Home record or private memory | Default in a named recipient's handover preview |
| --- | --- | --- |
| Gardening advice or an explicitly saved budget | Private conversation or private person–property plan | Excluded |
| Confirmed hedge planting and care instructions | Attributed work and care fields on the home record | Preselect only eligible fields within the sender's authority. The sender can remove either. |
| Actual expenditure | Optional attributed cost field linked to the work | Off. For joint expenditure collect both approvals or applicable delegation. |
| Invoice | Separately controlled evidence linked to the work | Off. Check authority over the specific document revision separately. |

Prepare the preview from eligible field revisions. Confirm the package once for the named recipient and purpose. A draft selection grants no access. If a field or its authority changes before acceptance, exclude it or obtain approval for its new revision. An unchanged, already authorised field needs no repeated approval. The accepted receipt records field and revision references so a handover does not create a second editable copy of the fact. Apply the same decision to record, Ask, search and document reads.

KAN-55 data flow starts with Person and Property joined by the dated Property Person relationship. A private saved plan belongs to that relationship. Completed work uses Property Fact with attribution. Cost is independently addressable and evidence links resolve through Evidence Source and Property Document. The implementation needs durable mappings for private plans, immutable disclosed field revisions, onward authority and an accepted recipient grant. A source access marker alone carries no onward authority.
