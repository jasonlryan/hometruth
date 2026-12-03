# KAN-8 — incident and roof memory contract proof

Discovery only, 3 December 2026. Run `python3 docs/discovery/kan8/proof.py`.
Eleven tests pass using Python's standard-library, ephemeral SQLite database. No
application, migration, UI, deployed database, vector index or orchestration is
changed or verified. All people, sources, dates and observations are synthetic.

This is the first executable data-model experiment for the
[scalable memory architecture](../../product/scalable-memory-architecture.md),
following [KAN-50](../kan50/README.md). Ticket:
[KAN-8](https://jasonryanhello.atlassian.net/browse/KAN-8).
[KAN-51](https://jasonryanhello.atlassian.net/browse/KAN-51) separately repairs
real application current-source access; this proof does not implement that fix.

## Physical mapping and decision

Docs proof base: `7c01dbb`; publication base: `1ac6a74`; inspected backend main:
`33367f50f0b48a27bd65504bdb3734684e893e9b`. Models inspected include
`property`, `propertyPerson`, `propertyFact`, `propertyDocument`,
`userDocument`, `evidenceSource` and `homeItemEvidence`. No live database was
inspected. KAN-50 documents the wider task/quote mapping.

| Fixture record | Existing storage / proposed gap |
| --- | --- |
| `home`, `person`, `relationship` | Abbreviated `properties`, `users`, `property_people`; real relationship status, permissions and effective dates exist. |
| `source` | Abbreviated join of personal `userDocuments`, `property_documents` and `evidence_sources`. Actual document owner, link activity, exact locator/digest and source permissions must be resolved separately. The combined `active` switch models denial, not a new real column. |
| `assertion` | `property_facts` supports one evidence source, JSON value, dates, confidence and verification state. Typed author identity, immutable source revision, explicit supersession/reason and assertion semantics in this experiment are **proposed**, not implemented columns. Source author differs from extraction actor, link actor and uploader. |
| `issue`, `issue_link` | **Proposed** stable property-scoped Issue and reviewed typed association. Composite FKs enforce same-home source/assertion/issue references in SQLite. Neither a task nor HomeItem history is relabelled as an implemented Issue. |
| `grant_read` | **Proposed illustrative policy**, not a claim that document grants exist. Only current relationship plus uploader ownership or an explicit source/purpose grant permits fixture reads. Property scope alone gives no document entitlement. |

Decision: existing facts can store individual reports and causes, but their
single source FK and arbitrary JSON do not establish a typed grouping,
occurrence-to-cause relation or correction contract. Recommend reviewing stable
Issue identity and typed links rather than introducing an incident-specific
memory silo. Both roof and incident use exactly the same schema and reader.
Issue descriptions and statements carry the affected area in this small proof;
structured area/date windows, full accountable writes, confidence/review rules,
retention, idempotency, concurrent revision checks and migration shape require
the next design increment. This is not a proposed production schema or seed.

## Results and limits

The roof account distinguishes the owner's damp-ceiling report from an
inspector's broken-tile report, retains the inspector's correction to failed
flashing, and links an attributed contractor completion record. Its result is
`recorded_as_done`, never independently verified resolution, payment or future
performance. Withdraw completion evidence and resolution is unestablished.

The incident account keeps a utility street-main report separate from an
owner-reported kitchen flood. A street report alone returns occurrence unknown.
The owner suspects the main; the utility disputes boundary reach then corrects
that limited statement. Both originals remain source-linked and dated. Cause
remains disputed; reaching a boundary does not prove internal entry or causation.
Unknown owner-cause event date stays null. Source date and event date differ.

Tests cover explicit reviewed links, same-home unlinked decoys, cross-home FK
rejection even when the same person controls both homes, source ownership versus
property access, purpose-limited grants and revocation, relationship end/move,
source withdrawal/revision change, retained independent sources, and initially
missing evidence. The latter safely returns no claims, then simulates evidence
arrival; it does not execute a real search or guarantee source availability.
Every output is a fresh derived projection; no account summary is persisted.

The source revision comparison and current permission gate suppress stale
fixture claims at the next read. They do not test a real PDF digest/locator,
document deletion cascade, cache, Qdrant, outbox, background race, production
authorisation or long-running ODO workflow. A correction withdrawn from view
does not leak its private text or inaccessible predecessor identifier. A
non-content supersession marker keeps the earlier accessible statement
historical and excludes it from current occurrence/cause/completion summaries.
A regression verifies an inaccessible completion correction cannot resurrect
a recorded-as-done summary. Unsupported purposes deny even the controller.
The printed claims include internal discovery metadata; they are not UI copy. Database
rows retaining provenance in this ephemeral experiment do not define a real
deletion/retention policy. Moving person 7 ends their access to home 1 without
moving its history or granting private evidence to person 9, the new occupant.

Owner-readable output is the only intended operation. Buyer/partner disclosure,
responsibility, insurance pricing and underwriting remain outside scope.
