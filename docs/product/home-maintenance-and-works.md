# Home maintenance and works

**29 December 2026 · Logical ontology extension for [KAN-61](https://jasonryanhello.atlassian.net/browse/KAN-61) · Proposed physical changes**

Maya wants to know what happened about staining above her kitchen window. She needs to distinguish what the surveyor observed, what she agreed to, what the contractor did, what she paid and what she can show a buyer. The **Property Concern** ties that history together. A **Work Order** records the scope she authorised. One concern may require several orders, or none at all.

This extends the [domain model](hometruth-domain-model.md), [reviewed concern account](property-concern-account.md) and [handover and memory policy](scalable-memory-architecture.md#recording-and-handing-over-a-field). The standalone HTML illustrates decisions. It supplies no operational status. Implementation baseline on 29 December was backend fbcfe1b and frontend b3746e2. Existing means mapped in that baseline. Proposed names below are migration candidates.

## Relationships

```mermaid
erDiagram
    PROPERTY ||--o{ PROPERTY_CONCERN : has
    PROPERTY_CONCERN ||--o{ REVIEWED_ASSOCIATION : gathers
    EVIDENCE_SOURCE ||--o{ REVIEWED_ASSOCIATION : supports
    PROPERTY_CONCERN ||--o{ CONCERN_TASK_LINK : motivates
    PROPERTY_TASK ||--o{ CONCERN_TASK_LINK : addresses
    PROPERTY_TASK ||--o{ QUOTE_REQUEST : initiates
    QUOTE_REQUEST ||--o{ REQUEST_REVISION : retains
    REQUEST_REVISION ||--o{ DISPATCH : authorises
    PROVIDER_CONTACT o|--o{ REQUEST_REVISION : identifies
    QUOTE_REQUEST ||--o{ QUOTATION_VERSION : receives
    QUOTATION_VERSION ||--o{ QUOTE_DECISION : receives
    QUOTE_DECISION ||--o| WORK_ORDER : authorises
    PROPERTY_CONCERN ||--o{ WORK_ORDER : tracks
    WORK_ORDER ||--o{ VISIT : schedules
    WORK_ORDER ||--o{ WORK_EVIDENCE_LINK : documents
    REVIEWED_ASSOCIATION ||--o{ WORK_EVIDENCE_LINK : substantiates
    WORK_ORDER ||--o{ INVOICE : incurs
    INVOICE ||--o{ ALLOCATION : receives
    PAYMENT_RECORD ||--o{ ALLOCATION : funds
    REVIEWED_ASSOCIATION ||--o{ HANDOVER_FIELD_LINK : informs
    HANDOVER_FIELD ||--o{ HANDOVER_FIELD_LINK : cites
```

The diagram covers the quoted repair path. An owner can also record historical work and its evidence without fabricating an order, quote, provider account or visit. Standalone appliance maintenance retains its existing item history. Follow-ups can exist without a contractor request. Each order in this first scope belongs to one concern. Related work on other homes always has separate identities and permissions.

## Current records and proposed storage

| Concept | Existing baseline | Extension and invariant |
| --- | --- | --- |
| Home, actor and audience | `properties`, `property_people`, user identity, current relationship and source permissions | Resolve the active home and permitted action server-side. Capture acting relationship, record audience and principal on writes. A contact, buyer or sponsor gains no general home access. |
| Finding, action and evidence | `property_concerns`, `concern_associations`, `concern_association_revisions`, `evidence_sources`, `property_tasks`, `property_task_status_events` | Proposed `concern_task_links` holds home, concern, task, reviewed observation revision and source identity. Validate task assignment, document, source version, page, offsets and digest. Keep the task authoritative for due date and progress. A new review can supersede a link. |
| Service provider | Recipient name and email on quote request and reply | Proposed `provider_contacts` holds owner-private identity, name and contact method. Snapshot the actual recipient on each approved revision and order. A changed contact cannot retarget an existing approval. No supplier verification implied. |
| Request, disclosure and delivery | `quote_requests` stores current draft and approval. `quote_dispatches` stores simulated attempts. Survey dispatch currently includes the passage snapshot. | Proposed `quote_request_revisions` stores immutable scope, contact snapshot, source references, exact outbound fields and revision. Bind approval to recipient, purpose and payload. Omission removes the excerpt, locator, file and internal identifiers from outbound content. Preserve the private join separately so a withheld excerpt does not break the concern timeline. |
| Contractor offer | `contractor_quotations` permits one synthetic reply per request. Current simulator copies request scope and returns £360 with null validity. | Retain the original identity and add `quotation_versions` with request, dispatch or reviewed external exchange, provider, source, amount, currency, tax basis, inclusions, exclusions, issue date, validity, provenance and superseded version. Permit a documented external reply without a fictitious dispatch. Mark the simulator explicitly. |
| Acceptance and authorised work | Request approval currently permits dispatch only | Proposed `quote_decisions` and `work_orders`. Pin version, actor, capacity, decision, decision time and confirmation basis. Each accepted decision opens at most one order. Snapshot agreed terms. Link variations to the preceding terms and decision. Make later changes visible. |
| Visit | KAN-6 item events live in `home_items.record.history` with stable visit and event IDs | Proposed `work_visits` and revision events for property work. Keep order, provider, scheduled date or window, time zone, actual time if known, status and confirmation source. For an existing item visit link its item and visit identity, keep one authoritative history and expose one visit. No dummy appliance for a gutter. |
| What happened | Reviewed kinds are observation, recorded work and inspection observation | Proposed `work_evidence_links` joins order and optional visit to an exact reviewed revision. Preserve event date, source date, recorded time, author, tested scope and limits. Reuse the existing revision and dispute mechanism. Keep owner reports distinguishable from documentary assertions. |
| Financial evidence | Private cost and document fields exist for handover. A receipt can be stored as evidence. | Proposed `work_invoices`, `payment_records` and `payment_allocations`. Keep version, order, provider, reference, dates, exact amount, currency, source, status and reversals. Never treat a quoted amount or a private note as a settlement. |
| Buyer disclosure | Existing handover fields, authorities, approvals, offers, acceptance receipts and source release checks | Proposed `handover_field_links` pins the source revision of a selected attributed statement. Reuse work and care fields. Define a separately selectable observation with mandatory limits before enabling survey disclosure. Never encode survey findings as completed work. No additional transfer engine. |

## Decision rules

1. **Start with the evidence.** Resolve a current authorised passage and the same home in each view. Reuse an exact reviewed match. Where two joints could match, ask which one. Never automatically group by text, price, address or proximity of dates. A missing passage allows general guidance but blocks claims about that passage.
2. **Approve disclosure.** Draft → reviewed revision → approved → attempted → sent, failed or unknown. Reconcile an unknown outcome before another attempt. Source withdrawal or changes to content, recipient, attachments or purpose require fresh review. Inspect the actual outbound bytes in tests. Recheck permissions immediately before dispatch. Keep synthetic, owner-recorded external and provider-confirmed events distinct.
3. **Decide on a quote.** A received offer may be replaced, withdrawn, expired, declined or accepted. Reject stale, expired and superseded versions. Unknown validity must be surfaced and confirmed before a new commitment. Record acceptance and order creation atomically. An owner recording an agreement made elsewhere does not send instructions. Additional work requires another decision. Allow cancellation with history and show whether the provider has acknowledged it.
4. **Arrange the work.** Proposed → confirmed → attended, missed or cancelled. Reschedule by superseding the prior arrangement. Store local dates without inventing a time. A request to change a confirmed visit remains pending until confirmed. Deduplicate reminders and replace obsolete ones. The 1 June check is Maya’s explicit choice. A rainy-day suggestion is not a weather trigger.
5. **Record the outcome.** Authorised → in progress → partially performed or work reported complete, with a separate cancellation path. A no-show establishes no work. A completed task, paid invoice or archived concern establishes no repair outcome. Record the contractor’s test and any independent inspection separately. Keep disputes and corrections visible. Support reopening for recurrent staining.
6. **Reconcile costs privately.** Use decimal or integer minor units. Only apply reviewed, unreversed allocations for the same home, provider and currency to the correct invoice. A verified balance is the current invoice total less valid payments and credits plus reversals. Preserve overpayment as a credit and show unresolved discrepancies. If evidence is insufficient, show the last supported position and what remains unknown. A receipt establishes what the issuer reports. No bank verification or money movement is implied.
7. **Offer selected history.** Draft → exact recipient preview → offered → accepted → permitted read. Keep pending, declined, expired and withdrawn outcomes distinct where supported. A named eligible buyer must accept before reading the offered content. Validate joint authority, purpose, field versions and recipient relationship. Recheck at read time. Follow the existing retention rules for accepted receipts. A withdrawal cannot recall copies already read. Exclude contact details, conversations, reminders, prices, invoice identifiers, PDFs and receipts by default. A document requires separate explicit release.

## Service and UI contract

One authorised concern read service composes the existing account with the linked workflow. Today, Home record and Ask consume that service. Do not persist a separate “journey stage” as truth.

| Entry | Context supplied | Outcome |
| --- | --- | --- |
| Today | Current authorised home, due tasks, visit dates and outstanding decisions | Show the most useful next decision, its reason and return link. Distinguish pending contractor action from homeowner action. |
| Home record | Home and concern ID, optionally an item or exact task | Show dated events with evidence links, prices only where allowed, uncertainty and a way to correct a link. A historical document can exist without a workflow event. |
| Ask HomeTruth | Current home, concern, originating document or task and user question | Retrieve permitted facts, cite supporting passages and state limits. Offer the same draft or decision as Today. Ask only for genuine ambiguity, missing information or approval. Return to the original concern after the action. |
| Handover | Home, named incoming relationship, purpose and selected field revisions | Produce a recipient-specific preview. Display the actual offer status and the effects of withdrawal separately from preview. |

The read response should include home and concern identifiers, revision, dated entries with source references, attribution, limitations and disputes, separate order, visit and invoice states, next eligible actions and an opaque return reference. A restricted source must not leak through titles, counts, derived hints, saved chat or cached summaries. Suppress inaccessible claims and recompute allowed actions. Keep unrelated authorised history usable. No household-level partner read follows from these links.

Use the existing property-scoped concern, quote, task and handover services. Proposed commands cover link review, request revision and approval, dispatch reconciliation, quotation recording and decision, scheduling, outcome review, invoice and allocation recording and handover projection. Validate property ownership of all keys, action-specific authority and expected revisions inside each write transaction. A matching idempotency key and payload returns the prior result. A changed payload with that key fails. Reject a stale decision without partial records. Recheck permissions before returning stored results. For external operations persist an attempt before transport and reconcile uncertain outcomes. Never retry an external commitment blindly.

## Migration and verification

Add new relations alongside existing reads. Use property-scoped foreign keys or transactional validation for JSON references, unique acceptance-to-order and retry constraints, and indexed concern history, due dates and financial references. Preserve actor, recording time, effective date and supersession on revisions. Backfill only exact source-backed identities. Keep ambiguous legacy records unlinked and reviewable. Preserve historical synthetic flags, nulls and original dispatches. Do not invent historical approvals, booking dates, settlement or access. Prove clean install, upgrade, replay and rollback or forward recovery on disposable databases. Disable new writes before rollback and preserve the audit history.

### Reference rehearsal for 18 Alder Walk

| Example date in 2026 | Required observation after reload |
| --- | --- |
| 14 April | Survey records staining below the rear gutter joint. The cause is unknown. One task links to the selected passage. |
| 15 April | Capture the approved request to Alder Property Maintenance. Repeat with the excerpt withheld and prove the outbound difference. |
| 8 May | Enter the £360 quote with its 30-day term. Show the excluded interior finishes and concealed damp investigation. No appointment yet. |
| 9 May | Record separate approval and visit confirmation for 21 May. Decline, expire and reschedule in alternative runs. |
| 21–22 May | Distinguish work on 21 May from invoice AW-018-I dated 22 May. Outlet cleared, joint resealed, no leak seen at that joint during the contractor test. Internal damp remains unassessed. |
| 26 May | Receipt AW-018-P supports £360 paid against that invoice and £0 outstanding. Removing the supporting evidence must change the accessible answer. |
| 27–28 May | Select work, test limits and optional care guidance. Prove preview, offer, acceptance, read and withdrawal with another account. Suppress private evidence. |
| 1 June | A check exists only if Maya requested it. It can reopen follow-up without rewriting the original work. |

Use the backend investor-demo fixtures `survey.pdf`, `quote.pdf`, `repair-invoice.pdf` and `AW-018-P-gutter-payment-receipt.pdf`. Other dates, decisions and the buyer in the prototype are illustrative. Start with the survey alone and add later sources in sequence. Rehearse independently with missing, stale, disputed and inaccessible evidence, duplicate submissions, a second home and revoked relationships. Test a second concern and existing boiler visit as regression controls.

### Delivery sequence

| Jira | Outcome | Inputs |
| --- | --- | --- |
| [KAN-62](https://jasonryanhello.atlassian.net/browse/KAN-62) | Map maintenance and works in the domain model, Admin ontology and database atlas | Start here |
| [KAN-63](https://jasonryanhello.atlassian.net/browse/KAN-63) | Link a repair to its exact survey passage, follow-up and provider | KAN-62 |
| [KAN-64](https://jasonryanhello.atlassian.net/browse/KAN-64) | Honour the exact evidence selected for a contractor request | KAN-63 |
| [KAN-65](https://jasonryanhello.atlassian.net/browse/KAN-65) | Capture and review a contractor’s actual quotation and revisions | KAN-64 |
| [KAN-66](https://jasonryanhello.atlassian.net/browse/KAN-66) | Record quote decisions and authorise a scoped work order | KAN-65 |
| [KAN-67](https://jasonryanhello.atlassian.net/browse/KAN-67) | Schedule repair visits and follow-up reminders without duplicating service history | KAN-66 |
| [KAN-68](https://jasonryanhello.atlassian.net/browse/KAN-68) | Record completed work and the limits of each inspection | KAN-66, KAN-67 |
| [KAN-69](https://jasonryanhello.atlassian.net/browse/KAN-69) | Match invoices, private payment evidence and outstanding balances | KAN-66, KAN-68 |
| [KAN-70](https://jasonryanhello.atlassian.net/browse/KAN-70) | Unify Today, Home record and Ask around the same repair | KAN-63, KAN-64, KAN-65, KAN-66, KAN-67, KAN-68, KAN-69 |
| [KAN-71](https://jasonryanhello.atlassian.net/browse/KAN-71) | Turn reviewed repair history into a consented buyer handover | KAN-68, KAN-69, KAN-70 |
| [KAN-72](https://jasonryanhello.atlassian.net/browse/KAN-72) | Connect authorised contractor messages and replies beyond the simulator | KAN-64, KAN-65, KAN-66, KAN-67 |
| [KAN-73](https://jasonryanhello.atlassian.net/browse/KAN-73) | Verify the complete Alder Walk repair across roles, sources and devices | KAN-70, KAN-71, KAN-72 |

Start the owner-recorded rehearsal as soon as KAN-71 is ready. KAN-72 can proceed independently after the request, offer and visit contracts are stable. KAN-73 records the owner track and external sandbox track separately. The external channel and its enablement remain open decisions. Payment processing, marketplace discovery and verification of provider credentials remain outside this extension.
