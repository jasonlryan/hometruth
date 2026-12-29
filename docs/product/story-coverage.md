# Lifecycle ontology and database coverage

29 December 2026 · [KAN-62](https://jasonryanhello.atlassian.net/browse/KAN-62) · 12 stories from the product audit. Each story is a coverage check within the existing backlog.

KAN-62 updated the local investor database on 29 December 2026. The 78 tables include SequelizeMeta, with 26 migrations recorded. The 175 foreign keys cover 259 column pairs. The four extension stories now have storage and await workflow delivery. See [verification](home-maintenance-and-works.md#kan-62-verification).

## Shared decisions

- **Reuse (5)** — first exercise existing records and permissions. Address gaps in orchestration, source visibility or UI before considering more storage.
- **Extend (4)** — stories 5, 6, 9 and 10 share the [maintenance and works extension](home-maintenance-and-works.md). Treat them as one design, with one authoritative concern and work history.
- **Conditional (3)** — a real device feed, a versioned improvement brief and selective preference carry-forward require product decisions. Do not add speculative storage.

A person may evaluate a listing without an owner relationship. A relationship can authorise a private plan for one home. An accepted handover can inform a new task without transferring the former household’s work queue. A confirmed device incident or approved project could lead to a concern or work order through a reviewed link. Personal constraints remain private. Only authorised aggregate events enter partner reporting.

## Story checks

### 1. Search & choose · Reuse

`bookmarked_listings`, `property_people`, `property_addresses`, `private_home_plans`

An interested buyer can save a listing. A bookmark alone grants no rights. A private plan requires an established relationship.

Keep unclaimed comparisons personal. Validate a listing-to-home link before moving a decision across. Add versioned comparisons only if people need to revisit trade-offs.

**Verify** — Compare two homes, discard one, and confirm neither choice grants access.

[KAN-30](https://jasonryanhello.atlassian.net/browse/KAN-30) · [KAN-9](https://jasonryanhello.atlassian.net/browse/KAN-9)

### 2. First answer · Reuse

`guest_chat_sessions`, `guest_chat_claims`, `chat_histories`, `property_people`

The guest claim preserves a conversation. Property context on a chat does not establish a fact about the home.

Resume the exact exchange after login. Handle expired claims, repeated attempts and a missing address in the service.

**Verify** — Retry a failed sign-in, then try the same claim from another account.

[KAN-35](https://jasonryanhello.atlassian.net/browse/KAN-35) · [KAN-49](https://jasonryanhello.atlassian.net/browse/KAN-49)

### 3. Move in · Reuse

`home_handovers`, `handover_offer_fields`, `handover_fields`, `property_tasks`, `property_record_audiences`

Accepted records can inform a first-week list. The incoming owner cannot inherit the outgoing household’s tasks.

Generate suggestions only from readable fields. Create tasks by choice, with a stable origin and no duplicates. Verify existing source types before adding a link.

**Verify** — Accept selected work, hide the private receipt and generate the first-week list twice.

[KAN-53](https://jasonryanhello.atlassian.net/browse/KAN-53) · [KAN-55](https://jasonryanhello.atlassian.net/browse/KAN-55)

### 4. Everyday care · Reuse

`home_items`, `home_item_evidence`, `home_item_answers`, `appliance_agent_runs`

An authorised appliance and its manual supply a cited answer. Retrieved evidence and a decision to retain it are distinct.

Resolve model ambiguity and stale manuals in the service. Avoid a separate assistant memory store.

**Verify** — Ask with the manual present, missing, wrong or revoked. Confirm that saving remains optional.

[KAN-31](https://jasonryanhello.atlassian.net/browse/KAN-31) · [KAN-42](https://jasonryanhello.atlassian.net/browse/KAN-42) · [KAN-49](https://jasonryanhello.atlassian.net/browse/KAN-49)

### 5. Get work done · Extend

`property_concerns`, `concern_associations`, `property_tasks`, `quote_requests`, `quote_dispatches`, `contractor_quotations`, `concern_task_links`, `provider_contacts`, `quote_request_revisions`, `quotation_versions`, `quote_decisions`, `work_orders`

The quote simulator records a request and one synthetic reply. The private passage currently travels with dispatch.

Separate disclosure from the internal evidence link. Pin provider, immutable terms, reply revisions, acceptance and authorised order.

**Verify** — Withhold the excerpt, edit the draft and reject a duplicate or stale acceptance.

[KAN-62](https://jasonryanhello.atlassian.net/browse/KAN-62) · [KAN-63](https://jasonryanhello.atlassian.net/browse/KAN-63)

### 6. Maintain & repair · Extend

`home_items`, `home_item_evidence`, `property_tasks`, `property_task_status_events`, `concern_association_revisions`, `work_order_events`, `work_visits`, `work_visit_events`, `work_invoices`, `payment_records`, `payment_allocations`

Item visits use home_items.record.history. Property work can exist without an item. An invoice and a receipt serve different purposes.

Reuse the visit identity for item work. Add property work visits, scoped tests, invoice and payment allocations. Link to the same concern and order as story 5.

**Verify** — Reschedule a gutter visit, repeat a boiler service and test a partial payment.

[KAN-6](https://jasonryanhello.atlassian.net/browse/KAN-6) · [KAN-62](https://jasonryanhello.atlassian.net/browse/KAN-62) · [KAN-63](https://jasonryanhello.atlassian.net/browse/KAN-63)

### 7. Respond to an alert · Conditional

`home_items`, `home_item_evidence`, `property_facts`, `evidence_sources`, `pilot_events`

The synthetic device journey demonstrates sourced events. Group programme activity cannot establish an individual incident.

Keep current demo evidence. A real provider needs stable external event identity, device binding, event and receipt times, corrections and duplicate handling. Link confirmed work to the shared concern.

**Verify** — Replay an alert out of order and twice. Keep suspicion separate from confirmed damage and closure.

[KAN-8](https://jasonryanhello.atlassian.net/browse/KAN-8) · [KAN-59](https://jasonryanhello.atlassian.net/browse/KAN-59) · [KAN-60](https://jasonryanhello.atlassian.net/browse/KAN-60)

### 8. Improve · Conditional

`private_home_plans`, `property_people`, `budget_calculations`, `property_tasks`

A private plan holds text. Budget calculations are separate. Neither is an agreed contractor brief.

Test a structured project brief with scope, priorities, budget visibility and revisions before adding storage. Reuse orders for delivery and keep personal constraints out of contractor payloads.

**Verify** — Revise the budget after sharing a scope. Only a new explicit disclosure can reveal it.

[KAN-7](https://jasonryanhello.atlassian.net/browse/KAN-7) · [KAN-63](https://jasonryanhello.atlassian.net/browse/KAN-63)

### 9. Look back · Extend

`property_concerns`, `concern_associations`, `concern_association_revisions`, `evidence_sources`, `property_tasks`, `work_evidence_links`

The concern account distinguishes reported work and limited inspection. No single source establishes every stage.

Join order and visit evidence by reviewed revision. Derive the authorised timeline on read. No second timeline database.

**Verify** — Remove access to the invoice and introduce conflicting findings. Today and Ask must change together.

[KAN-56](https://jasonryanhello.atlassian.net/browse/KAN-56) · [KAN-62](https://jasonryanhello.atlassian.net/browse/KAN-62) · [KAN-70](https://jasonryanhello.atlassian.net/browse/KAN-70)

### 10. Sell & hand over · Extend

`handover_fields`, `handover_approvals`, `home_handovers`, `handover_offer_fields`, `handover_authorities`, `handover_field_links`

Field-specific approval, offer, acceptance and withdrawal exist. A survey finding requires its own meaning and limits.

Pin the disclosed statement to the reviewed revision. Extend observation support and retain current authority and audience checks.

**Verify** — Compare buyer preview with the accepted view. Withdraw and check private costs and documents remain hidden.

[KAN-55](https://jasonryanhello.atlassian.net/browse/KAN-55) · [KAN-62](https://jasonryanhello.atlassian.net/browse/KAN-62) · [KAN-70](https://jasonryanhello.atlassian.net/browse/KAN-70)

### 11. Move on · Conditional

`profile_preferences`, `private_home_plans`, `property_people`, `property_record_audiences`, `chat_histories`

Communication preferences belong to the person. A home plan belongs to a relationship. Personal priorities do not automatically apply to a new home.

Start fresh. If selective carry-forward is validated, record choice, target, provenance, expiry and withdrawal. Never clone private history across homes.

**Verify** — End a relationship, switch home and ask about an old repair. Check source access and the new home’s suggestions.

[KAN-55](https://jasonryanhello.atlassian.net/browse/KAN-55) · [KAN-49](https://jasonryanhello.atlassian.net/browse/KAN-49)

### 12. Partner & operator · Reuse

`partner_programme_accesses`, `partner_campaigns`, `consent_records`, `pilot_events`, `partner_access_audit_events`

Programme reporting is permissioned and aggregate. A role or a campaign does not give access to household repair history.

Verify metric coverage, suppression, withdrawal and export parity. Add a new metric only after purpose and event definitions are approved.

**Verify** — Compare sponsor, analyst, auditor and operator with a suppressed group and a withdrawn participant.

[KAN-12](https://jasonryanhello.atlassian.net/browse/KAN-12) · [KAN-48](https://jasonryanhello.atlassian.net/browse/KAN-48) · [KAN-57](https://jasonryanhello.atlassian.net/browse/KAN-57) · [KAN-60](https://jasonryanhello.atlassian.net/browse/KAN-60)
