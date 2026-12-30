# HomeTruth Domain Model

**Status:** Draft for review
**Owner:** Product / engineering
**Last updated:** 2026-12-30
**Tracking ticket:** HT-307

[Lifecycle coverage and proposed relationships across the 12 homeowner and partner stories](story-coverage.md)

## Purpose

HomeTruth should be modelled around **property + people**, not around whichever feature was built first. The backend currently stores users, chats, uploaded documents, settings, budget calculations, and bookmarked listings, but it does not yet have a canonical model for the home itself or the different people connected to that home.

This document defines the shared domain language for HomeTruth before backend migrations, APIs, frontend workflows, or enterprise data products are expanded.

## Core Concept

```text
Property Register + People Experience = HomeTruth
```

The property register gives HomeTruth **Width**: every UK residential address can exist as a baseline record before a user claims it.

The people experience gives HomeTruth **Depth**: homeowners, buyers, landlords, investors, contractors, lenders, insurers, and agents enrich, verify, use, and share those records through real workflows.

HomeTruth's product value is created where these two systems meet:

- a national property register / ledger that can hold facts about every home
- an AI-led user experience that helps people understand, update, evidence, and act on those facts
- a trust layer where user participation turns static records into living property intelligence

## Source Material

- `hometruth DOCS/CLAUDE.md` — HomeTruth as the definitive digital record / service log for every home.
- `hometruth DOCS/docs/product/hometruth-product-spec.md` — property information management, maintenance records, compliance, service providers, financial tools, marketplace.
- `hometruth DOCS/docs/product/hometruth-tech-docs.md` and `hometruth-project-knowledge.md` — implementation and MVP context.
- `hometruth DOCS/docs/product/homeowner-first-prevention-and-partner-access.md` — homeowner-first prevention tasks and governed partner/insurer access.
- `hometruth DOCS/docs/strategy/hometruth-refined-proposition.md` — document vault, AI property knowledgebase, maintenance scheduling, smart home, compliance.
- `hometruth DOCS/docs/personas/` — first-time buyer, homeowner, landlord, investor, second-home owner, home improvement enthusiast.
- Current backend models/controllers and live MySQL table list.
- NotebookLM domain-model extract supplied in session on 2026-05-25.

## Business-Derived Model

The `property + people` model is not an engineering convenience. It comes from the business material:

- `hometruth DOCS/index.html` states the solution is a dual-flywheel model built on Properties and People: the Property Flywheel creates breadth through a Property Ledger for UK residential addresses; the People Flywheel creates depth through consented, ground-truth homeowner participation.
- `investor-decks/hometruth-width-depth.html` frames the platform as Width x Depth: Width is a record for every UK address; Depth is what accumulates once a homeowner activates HomeTruth through documents, maintenance history, valuations, telemetry, and decisions.
- `monty-hub/02-thesis.html` states that every home is a row from launch: a user is not needed for the address to exist, but a user is needed to make it valuable.
- `monty-hub/06-press-kit.html` describes HomeTruth as turning every UK address into a living digital record made available to homeowners, insurers, lenders, and the wider housing ecosystem.
- `CLAUDE.md` defines HomeTruth as the definitive digital record for every home while also describing homeowner control, insurers, banks, green energy providers, contractors, and property ecosystem partners.
- `hometruth-product-spec.md` describes the platform as serving homeowners, contractors, service providers, and administrators, with property management, maintenance, service provisioning, marketplace, compliance, and financial management.
- `hometruth-refined-proposition.md` positions HomeTruth around homeowners, property investors, and first-time homebuyers, with support for single or multiple properties and documents across the ownership lifecycle.
- `hometruth-project-knowledge.md` frames the product around buyers, homeowners, landlords, vendors, financial products, behavioural context, and long-term property management.
- The persona files explicitly cover first-time buyers, potential homebuyers, new homeowners, existing homeowners, private landlords, property investors, second-home owners, and home improvement enthusiasts.

The business relationship is therefore:

```text
Property register gives Width.
People experience gives Depth.
HomeTruth creates the trusted layer where those two flywheels meet.
```

This is why the model must represent both sides:

- **Property side:** address, UPRN, condition, documents, facts, evidence, maintenance, compliance, insights, reports.
- **People side:** roles, motivations, permissions, consent, communication preferences, behavioural context, responsibilities, decisions.
- **Relationship side:** ownership, buying intent, tenancy, landlord responsibility, contractor work, lender/insurer interest, partner access.

## Modelling Principles

1. **The core model is property + people.** HomeTruth is about homes and the people connected to them: owners, buyers, landlords, tenants, investors, agents, contractors, lenders, insurers, and future occupants.
2. **Address is not identity by itself.** A property needs canonical address fields and should support UK identifiers such as UPRN when available.
3. **Facts need evidence.** Any claim about a property should have a source, date, confidence, and provenance trail.
4. **AI creates proposals, not unquestioned truth.** AI extraction can suggest facts and insights, but evidence and confidence must be preserved.
5. **People-property access is relational.** A person may own, rent, manage, evaluate, finance, insure, service, or invest in many properties; a property can have many people connected to it at once.
6. **The relationship carries meaning.** The important model is not just `user_id` or `property_id`; it is who the person is in relation to the property and what they can see or do.
7. **Graph-ready, not graph-first.** MySQL remains the source of truth for now, but entities, relationship tables, facts, evidence, and source references should be shaped so they can be projected into a knowledge graph later.
8. **Psychographics are not the backbone.** Preference and behavioural profiles can personalise UX, but they should not define the core property truth model.
9. **Speculative business mechanics stay outside the core.** Blockchain anchoring, verifiable contractor credentials, psychographic matching, and enterprise report pulls are later bounded contexts, not the first database foundation.
10. **Privacy and consent are first-class.** Personal profiles, documents, and enterprise data products need explicit consent and retention boundaries.

## Partner Access And Prevention Governance

Partner cohorts are not the same thing as property relationships. For the insurer pilot path, the insurer is a partner/cohort actor by default, not a `PropertyPerson` on every participant's home.

Prevention tasks should be homeowner-first: useful actions for the person responsible for the home, generated from property data, documents, facts, evidence and missing baseline information. Partner value should come from consented participation and governed aggregate reporting, not from direct control over a user's property record or tasks.

See `docs/product/homeowner-first-prevention-and-partner-access.md` for the access and copy constraints that govern HT-316 and related partner-cohort work.

## Bounded Contexts

| Context | Purpose | Stage |
| --- | --- | --- |
| Property Record | Canonical home identity, address, property attributes, ownership/access links | Core |
| People & Relationships | Users, people, roles, permissions, household/property relationships, consent | Core |
| Document Vault | Uploaded, scraped, or partner-provided documents and extracted metadata | Core |
| Evidence & Provenance | Sources behind property facts, confidence, extraction method, source dates | Core |
| Maintenance & Compliance | Service history, warranties, certificates, compliance deadlines, reminders | Core |
| Insights & Alerts | User-facing recommendations based on property data, documents, risk, and deadlines | Core |
| User Profile & Preferences | Roles, subscriptions, privacy settings, UX preferences, optional behavioural profile | Core / guarded |
| Listings & Market Data | External listings, comparables, valuation signals, EPC and environmental data | Near-term |
| Reports & Sharing | HomeTruth report snapshots, share links, partner-readable summaries | Near-term |
| Marketplace | Contractors, service providers, bookings, ratings, verified work records | Later |
| Enterprise Intelligence | Aggregated/anonymised data products for insurers, lenders, green finance, agents | Later / governed |
| Ledger / Credentials | Hash anchoring, verifiable credentials, tamper evidence | Experimental |

## Canonical Entities

### Person / User

The human actor in the system. In the current backend this starts as `User`, but the domain language should remain broad enough for people who may be connected to a property before they have an account.

Key attributes:
- `id`
- `email`
- `name`
- `account_status`
- `subscription_tier`
- `privacy_settings`

Notes:
- A person can have many different relationships to different properties.
- User role is not enough to understand property access. The relationship to a property is modelled by `PropertyPerson`.
- Insurers should only be modelled here when there is an explicit, property-specific, consented relationship. Partner-cohort participation should use partner/cohort/consent models instead.

### Property

The canonical home or property asset HomeTruth knows about.

Key attributes:
- `id`
- `property_type`
- `uprn`
- `tenure`
- `status`
- `created_at`
- `updated_at`

Notes:
- `uprn` should be nullable initially but unique when known.
- Avoid a single free-text `home_address` as the property identity.

### Property Address

Canonical address and location data for a property. See the [address source mapping and sample reconciliation](../research/kan-9-address-sources.md) for the proposed supplier data flow.

Key attributes:
- `property_id`
- `address_line_1`
- `address_line_2`
- `town_city`
- `county`
- `postcode`
- `country`
- `latitude`
- `longitude`
- `source`
- `confidence`

### Property Person

The relationship between a person and a property.

Key attributes:
- `person_id`
- `property_id`
- `relationship_type` (`owner`, `buyer`, `seller`, `landlord`, `tenant`, `investor`, `agent`, `manager`, `contractor`, `lender`, `insurer`)
- `is_primary`
- `start_date`
- `end_date`
- `permission_level`
- `verification_status`

Notes:
- The first backend implementation may use `user_properties` because the current system only has authenticated users. The domain concept is broader: property-connected people.

### Property Claim

A signed-in person requests recognition of a particular role at one verified dwelling. The applicant, requested role and target property belong to the claim. Verification evidence identifies its subject, role, dwelling, source and validity. Only the applicant and designated reviewer can see the claim within their respective scopes. A decision records the reviewer, evidence used, outcome, time and reason. An applicant can hold a pending claim while another person holds a compatible role at the same dwelling.

For the synthetic address pilot, an approved tenant claim authorises a narrow read of the claimed property through a dedicated grant. The existing Property Person relationship is consumed by household and document services. Creating an active Property Person would give this pilot a broader access surface than its verified evidence supports. Household membership, personal memory and private documents require their own authority. The decision and grant must commit together, with repeat requests producing the same result. [Claim policy and rehearsal](../research/kan-9-address-sources.md#how-a-resident-claims-a-home)

### Document

A file or source record available to HomeTruth.

Key attributes:
- `id`
- `uploaded_by_user_id`
- `storage_uri`
- `file_name`
- `file_type`
- `file_size`
- `document_type`
- `document_category`
- `source_type` (`upload`, `url`, `partner`, `generated`)
- `ocr_status`
- `extracted_text_uri`
- `retention_status`

### Property Document

The link between a document and a property.

Key attributes:
- `property_id`
- `document_id`
- `linked_by_user_id`
- `relevance`
- `effective_date`
- `expiry_date`

Notes:
- A single document can support multiple property facts.

### Evidence Source

A specific source behind a property fact or insight.

Key attributes:
- `id`
- `document_id`
- `source_url`
- `source_name`
- `source_date`
- `extraction_method` (`manual`, `ocr`, `ai`, `partner_api`, `system`)
- `confidence`
- `excerpt`

### Property Fact

A structured claim about a property.

Key attributes:
- `id`
- `property_id`
- `fact_type`
- `value`
- `unit`
- `valid_from`
- `valid_to`
- `source_id`
- `confidence`
- `verification_status` (`suggested`, `user_confirmed`, `partner_verified`, `disputed`, `expired`)

Examples:
- EPC rating
- roof replacement date
- boiler service date
- flood risk
- rebuild cost estimate
- planning permission reference
- number of bedrooms

### Recording a garage bought separately from a flat

A homeowner can keep a garage purchase with an existing flat's home record. The flat remains the selected Property. A Property Person relationship authorises Maya to edit that record. The garage has its own identity within the record and can have a distinct title reference.

| Statement in the record | What supports it |
|---|---|
| Maya reports buying the garage | A purchase entry attributed to Maya, linked to the garage and the flat. It can be saved before the date, title or paperwork is known. |
| The garage has a particular title reference | A reference attached to the same garage, attributed to its contributor or to an identifiable source. The flat's own title keeps its original identity. |
| A document relates to this purchase | A link from this purchase to an authorised Property Document in the Vault. Reopening the record preserves the link and checks access again. |
| A source identifies the purchaser or registered proprietor | An Evidence Source with an attributable passage supporting that specific claim. A purchase receipt can identify a purchaser. A registered proprietor requires evidence that actually names them in that capacity. |

The database mapping for this flow is Property Purchase (`property_purchases`). Its stable purchase ID ties the reported buyer, purchase date, garage label and optional reported title to one property and reporting user. Later attachments reference a Property Document and an Evidence Source by ID. This keeps the acquisition distinct from property-wide title or sale-intent facts and lets a home have several garages. Adding paperwork preserves the homeowner's original account. Ask retrieves the entries for the selected home, attributes each statement and offers readable supporting paperwork. Recording a purchase creates no sale or transfer instruction.

### Home handover

A person can record completed work while deciding separately which details a named incoming owner receives. The data model represents these decisions explicitly.

| Entity or relationship | Data it owns |
| --- | --- |
| Private home plan | The person's saved intention and dated Property Person relationship. A planned budget belongs here. |
| Attributed statement field revision | One version of completed work, care instructions, actual spend or a document reference, linked to a Property Fact. Identify the author and people to whom the statement is attributed. |
| Handover authority and approval | Who can disclose which revision, to whom and for what purpose. Joint statements need each contributing owner's approval or applicable delegation. For evidence, establish the controller's authority to release the exact source version. |
| Handover offer and acceptance receipt | Outgoing and incoming parties, property, purpose, offered revision references, acceptance and withdrawal. An accepted receipt can outlive the outgoing owner's membership. |
| Record audience | Which contemporaneous household relationships may read a record. Each incoming recipient also needs a valid disclosure for previous household history. Evidence access is checked at read time. |

For Maya's gutter repair, the dated work and water-test result can travel independently of the £360 payment and its private receipt. Each field has its own attribution, authority and visibility. Ordinary private questions remain in the person's conversation.

[Approved memory and handover rules](scalable-memory-architecture.md#recording-and-handing-over-a-field) · [KAN-55 delivery and verification](https://jasonryanhello.atlassian.net/browse/KAN-55)

### Quote Request

[KAN-5 / HT-362](https://jasonryanhello.atlassian.net/browse/KAN-5) introduces a homeowner request for inspection or proposed work, initially for one recipient. A survey finding is an observation. The homeowner reviews the words to send and the recipient before dispatch. A contractor reply records an offer and leaves the task and payment state independent.

| Entity or relationship | Data it owns |
|---|---|
| Property and originating Task / reminder | Which home and follow-up the request belongs to. Check the current property relationship and source-document access on read, edit and dispatch. |
| Evidence source | Source document, page, excerpt and stable locator or content digest for the passage selected by the homeowner. |
| Quote request revision | Author, request identity, scope, homeowner-selected recipient/contact snapshot, exact evidence selected for disclosure and revision identity. A recipient contact confers no property access. |
| Approval | Approving homeowner, time and exact revision approved. Changing scope, recipient or excerpt invalidates the approval for dispatch. |
| Delivery attempt | Approved revision, recipient, stable delivery identity, time and outcome. Retrying a logical delivery must not produce two sends. An uncertain outcome requires reconciliation. |
| Contractor reply | Delivery or request and recipient it answers, recorded time, quoted amount, currency, VAT basis and validity where supplied. A quote document, when present, remains evidence with its own provenance. |

Data flow: saved survey passage → homeowner draft → approved revision → simulated delivery → recorded reply. The first implementation uses a synthetic contractor. Marketplace discovery, live delivery, bookings and payments have separate requirements.

### Property Concern and reviewed evidence

A **Property Concern** identifies the question about a particular home that the owner wants to follow over time. A **reviewed evidence association** records why a particular version of a source bears on that concern. The backend stores the concern in `property_concerns`, its current associations in `concern_associations` and their review history in `concern_association_revisions`. The account reader derives each assertion from currently readable evidence.

[Owner account contract, physical mappings and API examples](property-concern-account.md)

### Home maintenance and works

[Maintenance and works ontology extension](home-maintenance-and-works.md) · [KAN-61](https://jasonryanhello.atlassian.net/browse/KAN-61)

A Property Concern groups the evidence and follow-ups for a question about one home. A Work Order records the specific terms a person authorised. Quotation decisions, confirmed visits, recorded work, inspection results, invoice balances and buyer disclosures each have their own evidence and authority. Existing item visits remain in service history. A building repair can proceed without an appliance record.

KAN-62 migrated the 14 maintenance tables and updated Admin on 29 December 2026. KAN-63 and KAN-70 cover service behaviour and the 18 Alder Walk acceptance journey. The owner can record external arrangements without HomeTruth making a commitment on their behalf. Live contractor communication is a separate delivery gate.

### Recommendations and approved actions

[KAN-64](https://jasonryanhello.atlassian.net/browse/KAN-64) · [Review API and fixture contract](https://github.com/jasonlryan/HomeTruth-be/blob/744ad05ec555c03a969546092eef886de47c5fae/docs/recommendation-review.md) · [Shared review UI](https://github.com/jasonlryan/HomeTruth-fe/pull/59)

The 29 December 2026 migration adds three tables. A recommendation can exist before a task or a concern exists. A property task requires a home and its status events require a task, so neither can hold private suggestions awaiting a decision. Fact verification remains separate.

| Concept | Installed representation | Meaning |
| --- | --- | --- |
| Recommendation and basis | `recommendations` with scoped owner, source key, revision and JSON basis | Proposed wording, evidence, timing and reason for review |
| Decision | `recommendation_events` | Attributed revision history, including edits, deferrals, dismissals, disputes and approvals |
| Action and outcome | `approved_actions` and linked events | One authorised target per approved revision. A household follow-up links to `property_tasks`. Progress alone cannot establish that a concern is resolved. |

The [action vocabulary](https://github.com/jasonlryan/HomeTruth-be/blob/main/services/actionVocabulary.json) classifies intent. [Versioned rules](https://github.com/jasonlryan/HomeTruth-be/blob/main/services/recommendationRules.json) explain why a suggestion is made. [Journey fixtures](https://github.com/jasonlryan/HomeTruth-be/blob/main/scripts/rehearse-review.js) supply examples independently of both.

The first upload path reviews explicit instructions in searchable PDFs through page 50. Approval creates work only after checking the current source and authority. Sending, spending, booking and disclosure require separate decisions. Earlier tasks retain their original history. [KAN-65 journey evidence](kan65-journeys.md) maps eight additional sources onto the same ledger. Personal choices, saved requests and aggregate reviews stay outside the household task queue. The household check retains its source revision. A private brief has a separate preview and approval for each simulated disclosure. KAN-70 owns the joined Today, Home record and Ask HomeTruth experience.

### Maintenance Event

A completed or planned event in the home's service history.

KAN-6 / HT-363 implementation mapping (feature verification, 3 December 2026): item-scoped service visits reuse `home_items.record.history`; no dedicated maintenance-event table or migration is introduced. Existing legacy history entries are preserved. New append-only revisions carry `eventId`, `visitId`, `previousEventId`, explicit proposed/confirmed/completed/cancelled state, source kind and source, optional confirmed `home_item_evidence` reference, and server-assigned recording time/user. These JSON references are application mappings, not SQL foreign keys. Item version and retry keys protect against stale changes and duplicate submissions.

A confirmed visit records a scheduled date and confirmation; completed work records an actual date and outcome. A quote cannot establish completion. Owner declarations and linked evidence identify provenance, not independent verification or supplier confirmation. Unknown dates do not imply overdue work. Completed/cancelled visits are closed; later work is a new visit.

Only a completed service with an explicitly supplied, sourced later next date can create/update the physical item's `property_tasks` service-due reminder. The task uses `source_model = HomeItem`, `source_id = item ID` and an item-specific `generation_key`; status changes retain `property_task_status_events`. A completed service without a next date can close its existing open reminder without inventing a generic annual interval. This is operational owner-authorised service history, not a partner-reporting event source or evidence of maintenance outcomes from pilot task engagement. Repeat-contact drafts do not confirm a booking, send a message or make a payment. Track release status in [KAN-6](https://jasonryanhello.atlassian.net/browse/KAN-6), [backend PR #25](https://github.com/jasonlryan/HomeTruth-be/pull/25) and [frontend PR #32](https://github.com/jasonlryan/HomeTruth-fe/pull/32).

Key attributes:
- `id`
- `property_id`
- `event_type`
- `description`
- `performed_by`
- `scheduled_date`
- `completed_date`
- `cost`
- `source_id`
- `status`

### Compliance Record

A property-specific legal, safety, insurance, energy, or landlord compliance item.

Key attributes:
- `id`
- `property_id`
- `compliance_type`
- `status`
- `certificate_number`
- `issued_at`
- `expires_at`
- `source_id`
- `jurisdiction`

Examples:
- EPC
- gas safety certificate
- electrical installation condition report
- building control certificate
- insurance renewal
- warranty expiry

### Insight

An AI or rules-generated recommendation, warning, opportunity, or explanation.

Key attributes:
- `id`
- `property_id`
- `user_id`
- `insight_type`
- `severity`
- `message`
- `trigger_source`
- `source_id`
- `status`
- `created_at`

Notes:
- Insight tone can be adapted to a user's preferences, but the factual basis comes from property facts and evidence.

### Reminder / Task

A concrete action assigned to a user or property.

Key attributes:
- `id`
- `property_id`
- `user_id`
- `title`
- `due_date`
- `task_type`
- `source_id`
- `status`

### HomeTruth Report

A generated snapshot or shareable summary of a property record.

Key attributes:
- `id`
- `property_id`
- `generated_by_user_id`
- `report_type`
- `generated_at`
- `report_uri`
- `summary_hash`
- `visibility`
- `expires_at`

Notes:
- Hash anchoring can be added later. The core requirement is a repeatable report generated from evidence-backed property data.

### Customer profile

**Your profile** lets a person describe their priorities and preferences. For example, a preference for short summaries follows the person across homes. It cannot establish the condition of a roof. A profile answer grants neither permission to personalise nor access to a property.

| Admin ontology concept | Implemented mapping | Meaning |
| --- | --- | --- |
| Customer profile | `user_profiles`, `profile_preferences`, `privacy_settings` | Account-level context, personalisation preferences and privacy controls. The profile groups related records by person. |
| Profile question | `quiz_questions` | A prompt for one choice, multiple choices, text or a rating. |
| Profile option | `quiz_options.question_id` | A selectable value for one question. |
| Profile answer | `quiz_answers.user_id`, `question_id`, optional `option_id`, JSON `answer` | A person's stated response. Multiple selections use one row per option. Text and ratings are stored in arrays. |

The customer controls their answers. The relationship to the profile runs through the user account. There is no direct profile or property foreign key on an answer. Keep explicit answers separate from inferred traits such as risk tolerance. Individual answers stay outside Partner reporting and must not be used for underwriting.

Admin’s **Profile questions completed** counts people who answered every distinct question. Multiple selections count once per question. With no questions the count is zero. Completion does not signal consent.

KAN-72 / HT-373 preserves the legacy `/quiz` route, `/api/quiz` and `/api/quiz-answers` endpoints, database names and reporting keys for compatibility. Use customer profile language in the product.

### Budget calculation, saved note and notification settings

A **Budget calculation** is a person's affordability scenario. All three calculator aliases and the saved viewer use `budget_calculations`. Its `user_id` references `users.id`. Answers, history, estimate and saved state stay with that scenario. The schema has no property key for it. A scenario cannot establish the value of a home or an approved loan.

A **Saved note** belongs to the person through `saved_notes.user_id` and points to the original conversation through `chat_history_id`. Saved notes and saved calculations share an allowance calculated by the backend from the owner's records. The allowance is derived.

**Notification settings** belong to a person through `notification_Settings.user_id`. Preserve that exact table spelling. These choices grant no access to the person's records.

### Additional storage mappings verified for KAN-73

| Concept | Connection and boundary |
| --- | --- |
| Article | `articles.created_by` identifies the authoring account. Public visibility depends on publication status. |
| Bookmarked listing | `bookmarked_listings.user_id` owns a listing snapshot. Its external identifier confers no property access. |
| Demo property claim | `demo_property_claims` links applicant, reviewer and home. Applying grants no relationship. |
| Reported purchase | `property_purchases` links the home and reporting account to optional document and evidence records. A report cannot determine title. |
| Subscription and browser extension status | `subscriptions` and `user_extensions` link to the account via `user_id`. Neither grants property authority. |
| Waitlist entry | `waitlists` records a visitor's email. No user foreign key exists. Never infer account ownership from an email match. |

The relationship model includes `property_record_audiences` and `legacy_household_access`. Handover operations and policy state support the handover model. Guest claims associate a session with a person through `guest_chat_claims`. The older `user_settings` storage remains separate from current privacy settings. Each of the 80 domain tables has an Admin ontology mapping. The remaining table, `SequelizeMeta`, tracks migrations.

## Deferred Entities

These concepts are present in the NotebookLM extract and strategy material, but should not drive the first schema implementation.

| Entity | Reason To Defer |
| --- | --- |
| Service Provider / Contractor | Marketplace workflows need separate discovery, verification, booking, payment, dispute, and credential models. |
| Enterprise Partner | Requires consent, anonymisation, audit, commercial rules, and data product boundaries. |
| Report Pull Transaction | Commercial pricing can change; do not bake `29 GBP` into the core model. |
| Blockchain Anchor | Tamper evidence may be useful, but hashes are not required to establish the relational domain backbone. |
| Verifiable Credential | Useful for contractor-completed events, but depends on marketplace and credential strategy. |
| Psychographic Matching Score | Product risk and privacy sensitivity. Keep as later personalisation, not core truth. |

## Relationship Model

```mermaid
erDiagram
  PERSON ||--o{ PROPERTY_PERSON : has
  PROPERTY ||--o{ PROPERTY_PERSON : has
  PROPERTY ||--|| PROPERTY_ADDRESS : has
  PROPERTY ||--o{ PROPERTY_DOCUMENT : has
  DOCUMENT ||--o{ PROPERTY_DOCUMENT : links_to
  DOCUMENT ||--o{ EVIDENCE_SOURCE : provides
  EVIDENCE_SOURCE ||--o{ PROPERTY_FACT : supports
  PROPERTY ||--o{ PROPERTY_FACT : has
  PROPERTY ||--o{ MAINTENANCE_EVENT : records
  PROPERTY ||--o{ COMPLIANCE_RECORD : tracks
  PROPERTY ||--o{ INSIGHT : generates
  PROPERTY ||--o{ REMINDER_TASK : creates
  PROPERTY ||--o{ HOMETRUTH_REPORT : snapshots
  PERSON ||--o{ INSIGHT : receives
  PERSON ||--o| USER_PROFILE : may_have
  PERSON ||--o{ BUDGET_CALCULATION : owns
  PERSON ||--o{ SAVED_NOTE : saves
  CHAT_HISTORY ||--o{ SAVED_NOTE : supplies
  PERSON ||--o{ NOTIFICATION_SETTINGS : controls
  PERSON ||--o{ PROFILE_ANSWER : gives
  PROFILE_QUESTION ||--o{ PROFILE_ANSWER : receives
  PROFILE_QUESTION ||--o{ PROFILE_OPTION : offers
  PROFILE_OPTION o|--o{ PROFILE_ANSWER : selected_in
```

## Graph-Ready Design

The first implementation should use relational tables, but the schema should be graph-ready from day one. That means the database should preserve subjects, predicates, objects, evidence, confidence, and time windows clearly enough to project into a knowledge graph later.

Relational source of truth:

```text
MySQL / Sequelize migrations
```

Graph projection later:

```text
Person --[HAS_RELATIONSHIP]--> Property
Property --[HAS_ADDRESS]--> PropertyAddress
Property --[HAS_DOCUMENT]--> Document
Document --[PROVIDES_EVIDENCE]--> EvidenceSource
EvidenceSource --[SUPPORTS]--> PropertyFact
Property --[HAS_FACT]--> PropertyFact
PropertyFact --[TRIGGERS]--> Insight
Property --[HAS_MAINTENANCE_EVENT]--> MaintenanceEvent
Property --[HAS_COMPLIANCE_RECORD]--> ComplianceRecord
```

Schema implications:

- Relationship tables should name the relationship type, not only hold foreign keys.
- `property_facts` should store structured `fact_type`, `value`, `unit`, `valid_from`, `valid_to`, `confidence`, and `verification_status`.
- `evidence_sources` should preserve the source document, source URL, extraction method, source date, confidence, and excerpt.
- AI-generated facts must be marked as suggested until confirmed or verified.
- Facts should be time-aware so property state can change without overwriting history.
- Document links should support many-to-many relationships, because one document can support many facts and one fact can be supported by many sources.
- Graph projection should be downstream; it must not become the write path until the relational model is stable.

## Current Implementation Gap

| Current Backend / DB | Domain Gap |
| --- | --- |
| `users.home_address` is a free-text string | No canonical property identity, address, UPRN, or property-person relationship |
| `userDocuments` belongs to users | Documents are not linked to properties or property facts |
| `documents` and `userDocuments` both exist | Document concepts are duplicated and need rationalising |
| `bookmarked_listings.property_details` is JSON | External listings are blobs, not normalized property candidates or market data |
| `chat_history` and `chat_histories` both exist | Old sync behaviour created pluralisation drift |
| The alignment migration moves `waitlist` to `waitlists` | Use the migrated table for pre-registration interest. Email alone supplies no account authority. |
| `profile_preferences` and `privacy_settings` exist | Useful, but not connected to a property + people model |
| `budget_calculations` stores location and affordability | Not tied to a property, buyer journey, or scenario entity |

## First Backend Implementation Slice

The first schema/API slice should be small and foundational:

1. `properties`
2. `property_addresses`
3. `user_properties` / `property_people`
4. `property_documents`
5. `evidence_sources`
6. `property_facts`

This slice enables:
- multiple properties per user
- multiple people per property
- explicit property-person roles and permissions
- property-linked document vault
- evidence-backed facts
- future maintenance, compliance, insights, and reports without another remodel

## Follow-Up Tickets To Create

1. **Backend:** Add property record migration and Sequelize models.
2. **Backend:** Link uploaded user documents to properties.
3. **Backend:** Add evidence-backed property facts.
4. **Frontend:** Add property selector / property profile shell.
5. **Backend:** Clean up duplicate pluralised tables from historical sync drift.
6. **Product:** Define HomeTruth Report contents and visibility rules.
7. **Governance:** Define consent rules for profile-derived personalisation and enterprise data products.

## Open Questions

1. Should `Property` represent only activated user properties, or every known UK address eventually?
2. Do we use UPRN as the canonical external identifier from the start, or support it as optional until address lookup is integrated?
3. Should AI-extracted facts require user confirmation before appearing in the main property record?
4. What is the minimum HomeTruth Report for MVP: homeowner-only summary, shareable PDF, or partner-readable API object?
5. What privacy boundary applies to behavioural/psychographic profile data?

## Personal-agent access and internal operations

HT-FLOW-005 models a homeowner delegating limited read access to an external software client. The existing Property Person relationship establishes authority over a home. The following concepts describe the additional relationships. Connect your agent is a roadmap feature.

| Concept | Relationship and lifecycle |
| --- | --- |
| External agent client | Identifies the provider and client surface receiving delegated access. The estate-agent relationship on Property Person continues to describe a person’s role. |
| Delegated grant | Connects a granting person, external client, selected property, purpose and approved reading scopes. Record expiry and revocation. Check current property and document permissions at each read. |
| Provider capability and availability | Describes a client surface, operation, eligible account or region, validation evidence and release status. A provider-specific release decision governs when the control appears. |
| Agent definition and operation | A versioned internal registry entry declares operations, input/output schemas, allowed tools, permitted children and limits. The proposed first entry is appliance-information@1 with findManual. |
| Agent run and review result | A run pins the revision and request key to a principal and resource. A validated candidate survives reload for authorised review until expiry. A delegated child inherits a narrower scope and shares the parent budget and deadline. |
| Physical item and item evidence | HomeItem identifies one physical appliance at a property. HomeItemEvidence associates reviewed evidence with that item. The homeowner confirms a candidate and the appliance service verifies the manual before saving the document and association. |

HT-341 provides the appliance-specific implementation. The shared runtime is specified in the [agent SDK integration specification](https://github.com/jasonlryan/HomeTruth-fe/blob/4dca43a671a3e7f2bf98a3686c21527608673987/src/user-flows/agent-sdk-integration.md). External access follows the [owner-grant and MCP workflow](https://github.com/jasonlryan/HomeTruth-fe/blob/4dca43a671a3e7f2bf98a3686c21527608673987/src/user-flows/HT-FLOW-005.md). Ask HomeTruth conversations, internal agent runs and owner grants have separate lifecycles.

Open decisions include delegation authority and duration, permitted disclosures, provider eligibility and release ownership, the proposed 30-day lifetime for review results, and the first task that warrants a coordinating agent.
