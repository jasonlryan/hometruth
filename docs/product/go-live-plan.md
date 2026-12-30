# HomeTruth go-live plan

30 December 2026 · [KAN-74] · Planning only · No release approved

Start with [KAN-69] and [KAN-79] in parallel. Confirm who controls the existing site and bills before buying anything. Build the public journey against a test service while access is confirmed. Jason Ryan is the interim pilot decision owner. Record named engineering, operations, privacy and support leads on the epic before launch.

## Release decisions

| Release | Earliest planning window | Evidence required | Stop or reverse |
|---|---|---|---|
| A · Public website | Week 1–2 | A visitor joins once on mobile and desktop, receives an honest result and can contact support. Approved notice, deletion path, valid TLS, mail and rollback tests. | Restore previous web target if web or mail checks fail. Preserve accepted signups. |
| B · Private beta | Weeks 3–5 | 10–25 invited households only. Pass [KAN-84] on the intended release after security review, recovery and isolation tests. | Pause invites, disable affected features, contain data incidents under [KAN-15]. |
| R · Sale Readiness Report | Discovery from A, real files after B | [KAN-95] buyer brief, [KAN-96] owner review and [KAN-97] controlled professional access. | Freeze new orders and expire access on any unsupported claim or unauthorised disclosure. |
| C · Partner pilot | Week 6 onwards | [KAN-17] records a dated decision per wave, starting with 25 partner invitations and expanding to 50, 100 and up to 500. Reconcile [cohort targets](500-user-cohort-launch-plan.md) against actual use, support load and spend. | Hold expansion on unresolved privacy, safety, measurement or capacity gaps. Disable partner reports if privacy fails. |

These windows assume focused engineering, timely access and parallel review. Re-estimate after discovery. No automatic release on a date. Anonymous Ask needs a separate decision after [KAN-83]. Open registration, payments, new integrations and an investor demo move are outside scope.

## HomeTruth Reports · first paid file

30 December 2026 · Decision proposal for KAN-74. Keep the public waitlist independent. Sell one Sale Readiness Report to an England and Wales conveyancing practice before investing in insurance, mortgage or portfolio products. The professional pays to reduce evidence chasing. The homeowner approves a limited report for a named recipient. A sponsor sees only permitted group results.

| Decision | Owner and dependency | Evidence required | Additional paid cost |
|---|---|---|---:|
| R0 · Discover alongside A | Founder and product [KAN-95], with KAN-9 and KAN-27 | Five practice interviews, one synthetic file, current staff minutes and cost, confirmed rights, named budget owner and written willingness to trial £35–£75 per file. Stop at the example if demand is absent. | £400 |
| R1 · Build in isolation | Product [KAN-96] after R0 | Dated timeline, document index, unresolved questions and conflicts. Distinguish owner statements, quotes, invoices and verified completion. Review, correct and exclude before sharing. Use synthetic fixtures until B passes. | £2,000 |
| R2 · Paid pilot after B | Release owner and pilot firm [KAN-97] after R1, KAN-82, KAN-84 and signed scope | Named recipient, purpose, selected version, expiring access, withdrawal, audit and recovery tested. Reject wrong property, household, expired and forwarded links. Test ten files against ten comparable earlier matters. No downloads, automated decisions, legal conclusions or billing integration. | £2,400 |

Reuse KAN-50 and KAN-54 for provenance, KAN-55 for selective handover, KAN-56 for source-linked history, KAN-70 for the repair example and KAN-16/78 for deletion and recovery. Confirm current code and open dependencies before relying on them. Map fields to the ontology, storage, service and access rules before building. KAN-90 may add certificates later. KAN-19/48/57 are aggregate reporting work, never permission to read a file. No second charge for shared work.

**Stop or repeat.** Hold release on any unsupported assertion. On exposure, disable sharing, expire links, preserve audit history and invoke KAN-15/16. Require 100% attributable findings, zero unauthorised disclosures, positive repeat contribution and a repeat order. Compare median time chasing evidence, number of enquiries, days to first usable pack and corrections against the baseline. Record revenue collected less per-file review, support, licence and processing costs. At £50 per file and £60 per staff hour, 50 minutes saved covers the buyer’s fee on time alone. Ten orders yield £500 gross. The pilot tests demand and does not recover setup costs.

### Funding choices including R

| Cumulative scope | Paid delivery | Product in-house | Product and operations in-house | Remaining annual plan at paid cost |
|---|---:|---:|---:|---:|
| A · Public site | £1,925 | £1,525 | £625 | £150,615 |
| A + B · Private beta | £16,775 | £11,175 | £7,575 | £135,765 |
| A + B + R · First paid report pilot | £21,575 | £12,775 | £8,725 | £130,965 |
| Add C · First sponsor | £28,900 | £18,100 | £13,150 | £123,640 |
| Add D · First ten providers | £36,800 | £22,000 | £16,150 | £115,740 |
| Add E · Up to fifty providers | £40,800 | £26,000 | £20,150 | £111,740 |

R adds 64 product hours at £50 on line 1, one operations day at £450 on 1a, £1,000 specialist review on 3 and six hours at £25 on 6. KAN-95 owns eight hours, KAN-96 owns forty and KAN-97 owns the balance. Internal cases assume confirmed capacity. No quotes or cash approvals. R0 may start early, counted once within R. Same beta hosting window assumed. If C is deferred and R needs a further month, add £225 plus extra support, bringing the paid route to at least £21,800. Price external feeds, professional liability cover and extra remediation before contracting. Preserve the £8,000 Gate 2 reserve. No forecast revenue offsets costs.

**Line 3 decision for KAN-69.** A–E leaves £1,500 of £10,000 for governance. R leaves £500. The other £5,000 of governance commitments would leave a £4,500 gap if distinct. Confirm overlap and quotes. If all are needed, seek approval to move £4,500 from the deferred £10,000 bulk licence on 5c to line 3, bringing those envelopes to £5,500 and £14,500 respectively. This would defer the full licence. Spending that extra £5,000 would take total deployment to £45,800, leaving £106,740 including reserve. No transfer assumed in the base case.

The A–E figures elsewhere remain the comparison without Reports. R can run without C, D or E. Keep insurer and lender versions, independent verification at scale, enterprise data feeds, subscription billing and monitoring outside this allowance until separately scoped and approved. Review with KAN-17 before any wider wave.

[KAN-95]: https://jasonryanhello.atlassian.net/browse/KAN-95
[KAN-96]: https://jasonryanhello.atlassian.net/browse/KAN-96
[KAN-97]: https://jasonryanhello.atlassian.net/browse/KAN-97

## Delivery order

| AWS and domain | Prerequisite | Handoff |
|---|---|---|
| [KAN-69] · Inventory | Start now | Registrar, recovery access, DNS export, existing server and billing reconciliation. Confirm the earlier HTTPS timeout. |
| [KAN-75] · London environments | 69 and approved cap | Isolated staging and production, identities, secrets, audit and budget alerts. |
| [KAN-76] · Release pipeline | 75 and [KAN-14] workflow review | Repeatable build, HTTPS, production origins, rollback. A minimal waitlist API still needs durable storage. |
| [KAN-77] · Private stores | 75 | Clean MySQL migrations, Qdrant and encrypted S3. Required before A if using the full backend. |
| [KAN-78] · Recovery | 76 for A, also 77 for B | Prove waitlist recovery before A. Time full recovery and alert delivery before B. |
| [KAN-80] · DNS cutover | 69, 76, A checks in 78, 79 and 22 | Verify apex, www, TLS and mail before and after the switch. Record the rollback target. |

| Product | Existing work to reuse | Release test |
|---|---|---|
| [KAN-79] · Public waiting list | [KAN-35] shared journey, [KAN-22] monitored mailbox, [KAN-16] removal | No demo, registration, private routes or live Ask. Test duplicate, failure and removal. |
| [KAN-81] · Invites and isolation | [KAN-30] onboarding, [KAN-9] address licensing | Manual address fallback, safe recovery and denied cross-household access on 76/77. |
| [KAN-82] · Document lifecycle | [KAN-16] deletion, completed [KAN-71] previews and [KAN-34] evidence limits | Upload, read, revoke and delete across files, text and vectors on 77/81. |
| [KAN-83] · Ask limits | [KAN-38] agent limits | Prove bounded spend, evidence quality, safe failure and shutdown on 76. |
| [KAN-84] · Beta decision | [KAN-15] incidents, [KAN-16] withdrawal, [KAN-22] support, [KAN-30] first answer | After 78 and 81–83, rehearse a new household end to end and record independent review outcomes. |

For C, use [KAN-18] for cohort gaps, [KAN-48] for action measurement, [KAN-19] for aggregate privacy and [KAN-17] for production configuration and sign-off. Re-test completed [KAN-12] dashboard and [KAN-21] repeat-use tracking. No individual household reporting by default. Keep the [pilot review](pilot-go-no-go-review.md) at no-go until evidence is accepted.

## Launch spending without Reports

30 December 2026 · Proposed cash releases against the 10 December use-of-funds plan, revision 10. No spending approved. The calendar windows above describe delivery targets. The months below describe how long the cash covers. Start at zero new purchases with [KAN-69]. Confirm bills, domain access, obligations, cash available and people before commissioning work.

| Decision | Additional cash | Total to date | Coverage |
|---|---:|---:|---|
| A · Public waitlist | £1,925 | £1,925 | £1,300 delivery, £500 notice review and £125 for month 1 |
| B · Invite-only product | £14,850 | £16,775 | £7,900 delivery, £4,500 privacy and security, £2,000 data mapping and £450 for months 2–3 |
| C · First partner test | £7,325 | £24,100 | £2,900 delivery, £2,000 contract, £1,000 recruitment, £500 support, £250 optional lookup and £675 for months 4–6 |

C starts with 25 partner invitations targeting ten active homes. This precedes the 50/100/500 waves. Reprice with pilot evidence before expanding or promising a six-month partner service. Allow another £225 per extra month of comparable hosting and AI, plus actual support, on-call work and any higher usage.

### Ticket ownership

Amounts belong to one lead ticket only. A dash means no extra budget. Estimates assume £50 per product hour, £450 per operations day, £1,000 per data day and £25 per support hour. Replace estimates with quotes. No second charge for founder-led copy, interviews, support cover, project decisions or completed regression baselines.

| Lead or shared scope | A | B | C | Basis |
|---|---:|---:|---:|---|
| [KAN-69] | — | — | — | Founder inventory and quotes |
| [KAN-75] | £350 | £450 | £675 | Half day plus all running costs |
| [KAN-76] with [KAN-14] | £337.50 | £450 | — | 0.75 + 1 day |
| [KAN-77] | — | £900 | — | 2 days |
| [KAN-78] with [KAN-15] | £112.50 | £900 | — | 0.25 + 2 days |
| [KAN-80] | £225 | — | — | Half day |
| [KAN-79] with [KAN-35], [KAN-22], [KAN-16] | £900 | — | — | 8 hours plus £500 privacy |
| [KAN-81] with [KAN-30] | — | £1,200 | — | 24 hours |
| [KAN-82] with [KAN-16] | — | £4,000 | — | 40 hours plus 2 data days |
| [KAN-83] with [KAN-38] | — | £800 | — | 16 hours |
| [KAN-84] | — | £6,150 | — | 24 hours, 1 operations day, £2,500 privacy and £2,000 security test |
| [KAN-17] | — | — | £4,100 | 24 hours, 2 days and contract |
| [KAN-19] with [KAN-48] | — | — | £800 | 16 hours |
| [KAN-18], [KAN-15], [KAN-9] | — | — | £1,750 | £1,000 recruitment, 20 support hours and £250 lookup |

### What changes the decision

- The initial £125 assumes a minimal site and durable waitlist. If the full API needs the data stores immediately, move the £900 for [KAN-77] into A. A becomes £2,825 and B cumulative stays £16,775.
- Through B, qualified internal product delivery saves up to £5,600 in invoices for 112 hours. Internal operations coverage saves up to £3,600 for eight days. Both together bring the cash estimate to £7,575. Evidence and independent review requirements remain.
- Keep manual addresses until [KAN-9] confirms rights, price and demand. Release campaign spend only against a dated launch. Preserve separate product and operations allocations. Defer full retainers, additional seats, brand refresh and bulk data. Check essential insurance, contractor terms and company bills now.
- Before C, require useful, supported next steps for at least four of five households and a written pilot plan with a named partner owner. Hold the reserve until a signed paid order and measured delivery costs within the agreed ceiling. No assumed partner revenue or cloud credits.
- The governance detail exceeds its line by £2,000. Reconcile scope and duplication before commitments. Track the data protection fee once. Confirm outstanding liabilities, VAT treatment, recurring admin, founder expenses and any remediation separately. A cost outside these estimates may still fall due before launch.
- Use £125 infrastructure and £100 AI per active month for planning. These are within line 5. The range below is a sensitivity check. The original annual cloud and AI allowances must not be added again. Track unbilled orders, invoices and payments separately on [KAN-69]. Roll up each cost once to [KAN-74].

## Contractor network and Professional Centre

STR-004 is the commercial discussion source in the HomeTruth strategy library. It includes the investor case, sponsor and contractor copy, free homeowner boundary and illustrative economics. Do not promise live matching, paid work, verified businesses or partner results before delivery evidence. Never sell a ranking, approval or a household record.

### Sequence alongside the website and beta

1. During A, [KAN-85] interviews ten firms in Brighton and Hove across two trades with household demand. Use [KAN-22] for monitored contact. Do not start the six-month trial clock until a business can use the service. Agree what happens to free enquiries at conversion. No unsolicited launch campaign.
2. During B, [KAN-86] sets eligibility rules for each trade. Review identity, operator scope, insurance, two references, example evidence, service standards, complaints and appeals. Verify with independent evidence. Resolve terms and retention before collecting sensitive documents. Reuse [KAN-15] and [KAN-16].
3. Before professional access, [KAN-87] separates business identities and permissions from private homeowner contacts. [KAN-88] implements scoped Admin checks, expiry and suspension. [KAN-89] opens a restricted Professional Centre with Today, own customers, visits and certificate preparation. Preserve homeowner choice and keep the public directory closed.
4. After B safeguards, [KAN-90] tests one service visit with two businesses and unrelated households. Require deliberate acceptance, correct home, revocation, secure document access, optional reminders and a safe decline path. Reuse [KAN-6], [KAN-30], [KAN-81] and [KAN-82]. Start without quote matching if needed.
5. After [KAN-84] and the eligibility and complaint tests, [KAN-91] rehearses approved introductions. Start with synthetic proof. Before handling real requests, record named approval, permissions, duty cover, expiry and suspension tests, failure handling and rollback. Use an assisted process with up to three chosen providers. Approve each recipient and payload before sharing. Record real outcomes separately from simulations. Reuse [KAN-5], [KAN-49], [KAN-63] and [KAN-70]. The latter covers rehearsal only.
6. [KAN-92] decides whether to expand. Require at least two available firms per active trade, 14 of 20 genuine requests answered within two working days, ten evidenced completions, no unresolved safety issues and credible positive contribution after onboarding, vetting, free periods, complaints, support and refunds. Test whether someone will actually pay. Record anonymous counts, reasons for rejection and an owner’s dated decision. Pause on poor coverage, unsafe access or adverse economics.
7. Only then scope [KAN-93]. Price automated delivery, team accounts, extra enquiries, payments and reviews before implementation. Test subscription against accepted-enquiry fees without charging twice. No paid ranking. Keep Proven disabled pending published eligibility criteria and evidence. Commercial expansion is independent of the sponsor go/no-go in [KAN-17].

### Incremental contractor costs

D covers the first ten businesses. E expands towards fifty only after [KAN-92]. D can run alongside C. These figures assume the existing six operating months and no extra hosting commitments. Reprice additional months, retests, declines and recurring checks. Do not make the public waitlist contingent on contractor delivery.

| Owner | Revision 10 funding line | D | E |
|---|---|---:|---:|
| [KAN-85] | 7 recruitment page, 4 recruitment, 6 onboarding | £500 + £300 + £200 | £700 + £800 |
| [KAN-86] | 3 standards and terms, 4 checks at £50 per business and campaign contingency | £1,500 + £500 | £2,000 + £500 |
| [KAN-87], [KAN-88], [KAN-89], [KAN-90] | 1 product, 16 hours each at £50 | £3,200 | — |
| [KAN-91] | 1 product, 16 hours at £50 and 1a operations, 2 days at £450 | £1,700 | — |
| [KAN-92], [KAN-93] | Founder decision and later scoping only | — | — |
| **Total** | £7,000 campaign plus £4,900 assisted delivery | **£7,900** | **£4,000** |

The first ten use £3,000 of the campaign. The 80 product hours and two operations days are a feasibility allowance for an assisted workflow. Obtain estimates and narrow scope or stop if evidence controls cannot fit. No full marketplace is costed. Keep the £500 campaign contingency on line 4 and the £8,000 reserve on line 8 separate.

| Delivery assumption | A+B+C | Plus D | Plus D and E | Unallocated after E |
|---|---:|---:|---:|---:|
| Paid product and operations | £24,100 | £32,000 | £36,000 | £116,540 |
| Internal product, paid operations | £16,500 | £20,400 | £24,400 | £128,140 |
| Internal product and operations | £12,000 | £15,000 | £19,000 | £133,540 |

Unallocated amounts are portions of the £152,540 working proposal. No cash balance or spend is authorised. For B plus D without the partner pilot, paid delivery totals £24,675. With internal product and paid operations it totals £15,075. Track time even when internally covered. Do not deduct hypothetical revenue.

**Governance decision before D without Reports.** Line 3 uses £7,000 for A–C plus £1,500 for professional terms. The original remaining round and governance items total £5,000 against £1,500 left. If distinct, the gap rises from £2,000 to £3,500. [KAN-69] must resolve scope, obtain quotes and propose an explicit transfer or defer work before committing. One option is £2,500 of unused investor materials and £1,000 of unallocated validation. This transfer is not assumed. No release of reserve.

### Delivery controls

The Jira review found no reusable placeholder or existing professional network deliverable. Retain the existing maintenance, consent, account, partner and recovery owners. Record ontology, storage and service bindings before implementation. [KAN-63] owner records and simulated dispatch do not confer a professional identity or live messaging capability. Gate professional delivery separately. Roll back by pausing invitations and new matches, revoking affected sessions and preserving service evidence, complaint access and the original homeowner record.

## Operating budget

Use London Lightsail as a sizing hypothesis. Benchmark document processing, concurrent Ask latency, memory and disk on synthetic loads before committing. A single application server is a failure point. Review resilience and partner requirements before C.

| Incremental monthly allowance | Low | High | Running total |
|---|---:|---:|---:|
| Application and Qdrant | £35 | £35 | £35 |
| Encrypted managed MySQL | £24 | £24 | £59 |
| Private file storage | £2 | £8 | £61–67 |
| Backups | £5 | £15 | £66–82 |
| DNS, monitoring and transactional mail | £4 | £21 | £70–103 |
| Staging | £10 | £25 | £80–128 |
| Beta AI allowance | £100 | £100 | £180–228 |

Planning estimates before VAT, FX changes, labour and usage overruns. Proposed £250 monthly beta ceiling needs approval. Budget alerts alone do not cap usage. Track one-off security and privacy reviews separately (£2,250–7,500 provisional combined), plus actual annual renewals. No vendor commitments. [KAN-69] owns the baseline and [KAN-75] the monthly reconciliation. Record existing, replaced and incremental charges separately. Reforecast from cost per activated household before each expansion.

## Evidence and ownership

For every decision attach the named approver, environment, revision, migration status, test results, estimated and actual cost, unresolved risks, go/hold decision, rollback owner and next review date to Jira. Keep secrets and personal data out of tickets. Use isolated worktrees, reviewed code PRs and synthetic fixtures. Leave localhost ports 3000 and 8360 and investor volumes untouched.

Jira review on 30 December found no cross-stage epic. [KAN-69] was the only available placeholder. The pool was empty before creating the ten remaining distinct tasks. Existing work retains its original scope, parent and status.

[KAN-74]: https://jasonryanhello.atlassian.net/browse/KAN-74
[KAN-69]: https://jasonryanhello.atlassian.net/browse/KAN-69
[KAN-79]: https://jasonryanhello.atlassian.net/browse/KAN-79
[KAN-84]: https://jasonryanhello.atlassian.net/browse/KAN-84
[KAN-15]: https://jasonryanhello.atlassian.net/browse/KAN-15
[KAN-17]: https://jasonryanhello.atlassian.net/browse/KAN-17
[KAN-83]: https://jasonryanhello.atlassian.net/browse/KAN-83
[KAN-75]: https://jasonryanhello.atlassian.net/browse/KAN-75
[KAN-76]: https://jasonryanhello.atlassian.net/browse/KAN-76
[KAN-14]: https://jasonryanhello.atlassian.net/browse/KAN-14
[KAN-77]: https://jasonryanhello.atlassian.net/browse/KAN-77
[KAN-78]: https://jasonryanhello.atlassian.net/browse/KAN-78
[KAN-80]: https://jasonryanhello.atlassian.net/browse/KAN-80
[KAN-35]: https://jasonryanhello.atlassian.net/browse/KAN-35
[KAN-22]: https://jasonryanhello.atlassian.net/browse/KAN-22
[KAN-16]: https://jasonryanhello.atlassian.net/browse/KAN-16
[KAN-81]: https://jasonryanhello.atlassian.net/browse/KAN-81
[KAN-30]: https://jasonryanhello.atlassian.net/browse/KAN-30
[KAN-9]: https://jasonryanhello.atlassian.net/browse/KAN-9
[KAN-82]: https://jasonryanhello.atlassian.net/browse/KAN-82
[KAN-71]: https://jasonryanhello.atlassian.net/browse/KAN-71
[KAN-34]: https://jasonryanhello.atlassian.net/browse/KAN-34
[KAN-38]: https://jasonryanhello.atlassian.net/browse/KAN-38
[KAN-18]: https://jasonryanhello.atlassian.net/browse/KAN-18
[KAN-48]: https://jasonryanhello.atlassian.net/browse/KAN-48
[KAN-19]: https://jasonryanhello.atlassian.net/browse/KAN-19
[KAN-12]: https://jasonryanhello.atlassian.net/browse/KAN-12
[KAN-21]: https://jasonryanhello.atlassian.net/browse/KAN-21
[KAN-49]: https://jasonryanhello.atlassian.net/browse/KAN-49
[KAN-5]: https://jasonryanhello.atlassian.net/browse/KAN-5
[KAN-6]: https://jasonryanhello.atlassian.net/browse/KAN-6
[KAN-63]: https://jasonryanhello.atlassian.net/browse/KAN-63
[KAN-70]: https://jasonryanhello.atlassian.net/browse/KAN-70
[KAN-85]: https://jasonryanhello.atlassian.net/browse/KAN-85
[KAN-86]: https://jasonryanhello.atlassian.net/browse/KAN-86
[KAN-87]: https://jasonryanhello.atlassian.net/browse/KAN-87
[KAN-88]: https://jasonryanhello.atlassian.net/browse/KAN-88
[KAN-89]: https://jasonryanhello.atlassian.net/browse/KAN-89
[KAN-90]: https://jasonryanhello.atlassian.net/browse/KAN-90
[KAN-91]: https://jasonryanhello.atlassian.net/browse/KAN-91
[KAN-92]: https://jasonryanhello.atlassian.net/browse/KAN-92
[KAN-93]: https://jasonryanhello.atlassian.net/browse/KAN-93
