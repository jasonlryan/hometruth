# HomeTruth go-live plan

30 December 2026 · [KAN-74] · Planning only · No release approved

Start with [KAN-69] and [KAN-79] in parallel. Confirm who controls the existing site and bills before buying anything. Build the public journey against a test service while access is confirmed. Jason Ryan is the interim pilot decision owner. Record named engineering, operations, privacy and support leads on the epic before launch.

## Release decisions

| Release | Earliest planning window | Evidence required | Stop or reverse |
|---|---|---|---|
| A · Public website | Week 1–2 | A visitor joins once on mobile and desktop, receives an honest result and can contact support. Approved notice, deletion path, valid TLS, mail and rollback tests. | Restore previous web target if web or mail checks fail. Preserve accepted signups. |
| B · Private beta | Weeks 3–5 | 10–25 invited households only. Pass [KAN-84] on the intended release after security review, recovery and isolation tests. | Pause invites, disable affected features, contain data incidents under [KAN-15]. |
| C · Partner pilot | Week 6 onwards | [KAN-17] records a dated decision per wave, starting with 25 partner invitations and expanding to 50, 100 and up to 500. Reconcile [cohort targets](500-user-cohort-launch-plan.md) against actual use, support load and spend. | Hold expansion on unresolved privacy, safety, measurement or capacity gaps. Disable partner reports if privacy fails. |

These windows assume focused engineering, timely access and parallel review. Re-estimate after discovery. No automatic release on a date. Anonymous Ask needs a separate decision after [KAN-83]. Open registration, payments, new integrations and an investor demo move are outside scope.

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

## Launch spending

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
