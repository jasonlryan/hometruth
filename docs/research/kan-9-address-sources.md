# UK address sources and the HomeTruth property register

Evidence reviewed on 6 December 2026 for [KAN-9](https://jasonryanhello.atlassian.net/browse/KAN-9). The [domain model](../product/hometruth-domain-model.md) already allows an unclaimed Property. The design question is how to recognise one dwelling reliably as supplier records change, then verify a person's claim independently.

## Source contract

| Source | Relevant fields and coverage | Use in HomeTruth |
| --- | --- | --- |
| OS National Geographic Database, GB Built Address schema 3.0 | Required persistent UPRN, version date, version availability, change type, address components and classification. The Address theme also has historic and pre-build features. | Candidate bulk reference feed. Pin the feature type and schema version. Retain version dates so a delayed update cannot overwrite a newer label. [Field definitions](https://docs.os.uk/osngd/data-structure/address/gb-address/built-address) · [Address theme](https://docs.os.uk/osngd/data-structure/address) |
| OS AddressBase Premium | England, Wales and Scotland. Basic Land and Property Unit (BLPU) identified by UPRN, local address (LPI), delivery point address (DPA), street identified by USRN, and successor records. | An alternative product with its own record layout. Join the supplied records before counting homes. [Technical specification](https://docs.os.uk/os-downloads/products/addresses-and-names-portfolio/addressbase-premium/addressbase-premium-technical-specification) · [Structure](https://docs.os.uk/os-downloads/products/addresses-and-names-portfolio/addressbase-premium/addressbase-premium-technical-specification/addressbase-premium-structure) |
| OS Places API | Local-authority and postal representations are available through the LPI and DPA datasets. A property may lack a postal representation. | Candidate on-demand search source. Preserve the returned UPRN, dataset and representation identifiers. [Datasets](https://docs.os.uk/os-apis/accessing-os-apis/os-places-api/datasets) |
| Royal Mail PAF | UDPRN identifies a delivery point. Multiple Residence adds detail where dwellings share a delivery point. | Preserve the postal identifier and unit detail. A shared delivery point requires further evidence to resolve a specific dwelling. [Programmer’s guide](https://www.poweredbypaf.com/wp-content/uploads/2024/11/Latest-Programmers_guide_Edition-7-Version-6-2.pdf) |
| OS Open UPRN | UPRN and coordinates. Address labels require another source. | Cross-reference for location. Preserve coordinate reference system during conversion. [Specification](https://www.ordnancesurvey.co.uk/documents/product-support/tech-spec/os-open-uprn-technical-specification.pdf) |

## Reconciliation against OS example records

Parsed the published AddressBase Premium CSV examples with a CSV reader after removing document line wraps. The examples are illustrative. Their identifiers demonstrate the joins and carry no evidence of occupancy. [OS example rows](https://docs.os.uk/os-downloads/products/addresses-and-names-portfolio/addressbase-premium/addressbase-premium-technical-specification/example-records/csv)

- The BLPU (21), LPI (24) and delivery address (28) all carry UPRN 100100077917. The expected result is one addressable object with two address representations. The postal row has its own UDPRN 4201646.
- The LPI carries USRN 5801201. Both the street (11) and its descriptor (15) carry that USRN. The street identifier must never be used as a dwelling identifier.
- Row type 30 illustrates succession between UPRNs. Retain the relationship and dates supplied. A successor requires fresh evaluation before carrying over property facts or access.
- Reproduce the first two checks by comparing CSV column 4 on rows 21, 24 and 28, then column 4 on rows 11 and 15 with the USRN in row 24. Column numbers start at one. Use the published product layout for production parsing.

## Proposed ontology and data flow

1. Represent the supplier's addressable object independently of a person's account. Use the UPRN when supplied. Record parent UPRN for building and unit hierarchy where available. Keep source product, schema version, record identifier, source dates and classification. Domestic units may link to an existing Property. Buildings and non-residential objects can serve as reference records without creating homeowner profiles.
2. Attach address representations with their own identifiers, language, unit, building, street, locality, postcode and validity. Index the normalised postcode for candidate lookup. Group candidates by UPRN and show enough unit detail to distinguish siblings. A postcode or shared delivery point alone cannot select a dwelling.
3. Reconcile a new label on the same UPRN as address history. Replaying the same supplier version must produce the same result. A split or merger records a relationship between identities. A missing address returns an unresolved result.
4. A search returns public address fields. A claim needs an applicant, target Property, claimed role, verification evidence reference, decision and audit history. A competing claim stays pending review. An authorised decision creates or updates Property Person. Existing backend manual creation grants its caller admin access in the same transaction, so ingestion and lookup require independent entry points. [Backend creation flow](https://github.com/jasonlryan/HomeTruth-be/blob/main/services/propertyRecordService.js)
5. Proposed ontology additions for review are supplier addressable object and representation provenance, building/unit and succession relationships, source licence, and claim/decision history. Reuse Property, Property Address and Property Person for their existing roles.

## Remaining discovery gates

The Brighton fixture has 1,000 rows and 999 distinct postcodes. Add explicit synthetic cases for sibling flats, shared delivery, a renamed address, retirement, repeated and out-of-order updates, and two competing applicants. Verify the selected UPRN, object count, address history and absence of new access grants after each step. The published joins above were checked independently of the running application.

Before choosing a production source, confirm Northern Ireland coverage and identifiers, bulk versus lookup rights, caching and permanent retention, subscriber display, partner redistribution, refresh frequency, deletion on termination and price for the intended use. Record dated evidence per supplier. The meeting estimate is unverified. Land Registry title identifiers and evidence of claim authority require separate investigation.

## Synthetic reconciliation results

Run `python3 docs/research/examples/kan9_address_rehearsal.py` from the repository root. The [rehearsal](examples/kan9_address_rehearsal.py) uses temporary in-memory tables and synthetic identifiers. It tests the proposed data flow independently of the application.

| Case | Observed result |
| --- | --- |
| Two flats and their building share one delivery point | Postcode lookup returned both dwellings. Supplying the flat selected one. Unknown postcode returned zero. All three lookups created zero grants. |
| A house is renumbered, followed by a replay and an older update | The current label remained the newest. Earlier labels were retained as revisions. Replaying identical rows added zero revisions. |
| Two people submit claims against one home | Both pending claims coexisted with zero grants. The subsequent approval in the fixture represents an independent decision. Verification of applicant evidence is outside this model. |
| A previously claimed house splits into two dwellings | Search returned the two successors. Both succession links survived. The original grant stayed scoped to the original record. |

Backend reference examined at [28d137e](https://github.com/jasonlryan/HomeTruth-be/tree/28d137eeb42f7a756d6eeb2ae26a9636584d4eef). The existing manual property creation transaction grants admin access. The first implementation slice should expose read-only lookup against synthetic supplier records, with tests asserting a stable dwelling ID, safe ambiguity and zero writes to person relationships. A separate verified claim decision must precede any access grant. Applicant evidence policy, production source rights, UK coverage and price remain open.

## How a resident claims a home

The applicant selects the exact dwelling, signs in, and confirms their role. HomeTruth checks evidence the applicant has already authorised it to use. Where evidence is missing, ask for one role-specific proof. For this rehearsal an independently checked, current tenancy agreement identifies the named tenant and exact flat. An owner claim would require separately verified ownership evidence linking the applicant and dwelling. A postal code sent to the home can help establish access to mail. Ownership needs additional evidence.

Proposed ontology addition: **Property Claim**, with applicant, resolved property, requested relationship, evidence references, status and timestamps. The applicant sees only their own claim and status. A designated reviewer can examine the claim and its restricted evidence. The decision records reviewer, time, evidence, reason and scope. A pending or disputed claim creates no Property Person. Compatible roles such as owner and tenant can coexist. Conflicting evidence goes to review; arrival order confers no priority. A verified role does not confer access to another person's documents, memories or the applicant evidence for a competing claim.

Approval should bind the trusted dwelling identity, applicant and role to one audited decision and its scoped relationship in one transaction. Concurrent or repeated decisions must not duplicate grants. Where authority already exists, reuse its lifecycle controls and preserve any revocation. Recheck time-limited roles when their evidence expires. Neither lookup identifiers nor client-supplied property IDs alone establish the identity mapping. The existing manual creation service creates a self-confirmed admin relationship and must stay outside the claim flow.

The [two-applicant rehearsal](examples/kan9_claim_rehearsal.py) uses only controlled identities and evidence. Maya claims tenancy and Ben claims ownership of the same synthetic flat. A reviewer accepts Maya's tenancy evidence; Ben's claim stays private and pending. Repeated submission and approval produce one decision and one scoped grant. This is an executable policy example. Authentication, real evidence verification, document retention, concurrent decisions and enforcement on actual property routes require implementation and integration tests before rollout.
