# KAN-19 reporting coverage and privacy review pack

Date: 3 December 2026. Status: technical review prepared; human acceptance and target-environment rehearsal pending. Jira master: https://jasonryanhello.atlassian.net/browse/KAN-19. Related: KAN-12 (HT-331), KAN-16 (HT-319 consent withdrawal and deletion), KAN-17 (HT-320 launch rehearsal). This document grants no product/privacy approval.

## Evidence and scope

Inspected backend clean merged checkout /private/tmp/ht362-be-base at ced41a0a22be5b3b6f16208cf693f79b0d89943d: services/partnerEvidenceContract.js, services/partnerEvidenceService.js, services/pilotAnalyticsService.js, adminPilotRoutes and event producers. The older ht360 feature checkout does not contain the merged partner evidence implementation; it must not be mistaken for the reviewed runtime.

KAN-12 records October implementation review (backend PR 8, frontend PR 6), 27 November main integration, and real synthetic analyst export followed by privacy-auditor 403. The retained pack at /Users/jasonryan/Developer/HomeTruth/output/kan12-evidence/programme-evidence-2026-10.json was generated 3 December for observation month October, not an October generation or production deployment. Retained desktop/mobile/unrelated-account images sit beside it.

Ontology: Partner → PartnerProgramme → PartnerCampaign → PartnerCohort → CohortMember; programme access is PartnerProgrammeAccess, reporting basis is ConsentRecord, activity is PilotEvent bound to partner/programme/campaign/cohort/member/user. Participant is the reporting unit. PropertyTask and PropertyTaskStatusEvent exist separately; this report does not infer maintenance completion or deduplicate homes from task records.

## Metric-by-metric reconciliation

Admin cohort report uses selected rolling period/all event history with current membership counts, integer rounded rates and no partner small-cell policy. It is administrator-only. Partner report uses complete fixed UTC months and eligible current participants D, one campaign partition per response section; rates round to one decimal. Repeated events count once per member except the admin event-volume measures below.

| Measure / source | Admin pilot numerator / denominator | Partner monthly numerator / denominator | Accepted meaning still to decide |
| --- | --- | --- | --- |
| Activation: signup_completed | distinct signup members / invitedMembers (all cohort members count) | distinct eligible members with event / D | Partner activation is monthly signup participation, not invite conversion; cannot apply 60% pilot threshold directly. |
| Property setup: property_setup_completed | distinct setup members / distinct signup members | distinct eligible setup members / D | 70% signup-to-property threshold is an admin funnel target. |
| Consent: consent_recorded | distinct event members / distinct signup members; aggregateConsentGranted counts granted rows | no displayed consent completion measure; current three-scope consent is eligibility | Counts of historical consent events or rows do not prove current consent. |
| Documents: document_linked | event count / distinct signup members (one decimal), plus distinct linked members | distinct eligible members with at least one event / D | 2+ documents per activated user cannot be assessed from partner participant percentage. |
| Task generation: tasks_generated | event volume plus distinct members | distinct eligible members with event / D | Generated is not viewed. The target of 1+ generated action viewed per activated user lacks a task-view event/measure. |
| Task engagement: task_completed, task_dismissed, task_not_relevant | distinct actioning members / distinct signup members; taskCompletionRate separately divides completion event count by all three status event counts | distinct eligible members with any of those events / D | Partner 50% means some recorded task engagement; it does not mean completed maintenance. 25% pilot target uses another denominator. |
| Property questions: property_chat_question | distinct questioning members / distinct signup members | distinct eligible questioning members / D | 20% pilot target is not directly a monthly partner threshold; no question content. |
| Repeat use: pilot_daily_activity | members with >=2 distinct UTC dates / distinct signup members | eligible members with >=2 distinct UTC activity_date values in month / D | Two days indicates activity, not a retention or benefit guarantee. |
| Feedback: user_feedback_submitted | arithmetic mean of finite rating metadata across feedback events, not distinct raters; null if none | distinct eligible submitting members / D; ratings/content excluded | 4/5 satisfaction cannot be inferred from feedback participation. |

Other draft measures: invite failures, document-upload failure, support issue categories and zero-task-generation per completed property need their own validated event definitions and denominators before a launch trigger or external claim. Existing counts/dropOff fields alone do not prove those rates. Admin subtraction drop-offs use distinct populations, not evidence that a single tracked journey traversed every step. Admin metricCoverage labels taskGeneration measured but does not instrument task views. Do not export the old draft admin pack as the implemented partner pack.

Event producers inspected: partnerOnboardingService (signup/property setup), propertyDocumentService (document link), propertyTaskService (generation/status), Controllers/AI/ai_chat (property question), PilotAnalyticsService (feedback/daily activity). Instrumented means a source exists; it does not establish complete real-world capture.

## Eligibility, consent and disclosure

D includes onboarded/active/completed memberships linked to a user and joined before month end in programme campaign cohorts with aggregate_only reporting. Ambiguous duplicate user enrolments across the programme are excluded. It is distinct eligible participants, not distinct homes.

All current scopes hometruth_processing, aggregate_analytics and partner_reporting must be granted with a nonfuture granted_at. Latest recorded_at/id matching member/user/cohort/partner evidence wins; withdrawn, expired and superseded statuses exclude. Expiry here is a stored status, not an automatic expiry date evaluator. A withdrawn participant's historical activity disappears from later partner recalculation; downloaded files cannot be recalled. Consent granted after the observation month can satisfy current eligibility: privacy/product owners must explicitly accept this current-consent retrospective model.

Queried events require matching partner/programme/cohort/member, aggregate consent context, partner_context_allowed, approved name and occurred_at within [month start,next month start). Service validates user/cohort/campaign and monthly activity_date. Access, population, consent, campaign and reporting settings are rechecked before return; detected changes produce retryable 409.

Population 0: no_data; population 1–9: suppressed; neither returns population or metrics. D>=10: any positive numerator or complement 1–4 suppresses count and rate to null. Zero and all-participant counts remain visible. No programme rollup. No event rows, homeowner/property identifiers, documents, facts, task descriptions, chats, feedback text or ratings. Programme/campaign identifiers and names are deliberately present; reviewer must distinguish these from household IDs.

Active assigned sponsor/programme_manager/analyst can read evidence and export for their exact active programme/partner. Privacy auditor gets definitions only. Admin role confers no partner access. Export reauthorizes independently. Unknown/arbitrary date filters are rejected; no-store response and audit events apply. Reporting defaults off and programme allowlisting is an operational gate, never proof of approval.

Important admin boundary: getCohortReport counts historical partner_context_allowed events, does not apply the partner current-consent eligibility pipeline or suppression, and its readiness consent_boundary label is not privacy sign-off. Never route that admin report directly to a partner.

## October synthetic pack expectations and limits

Retained measured campaign: D=10; activation 10/100%; property setup 5/50%; task generation 5/50%; task engagement 5/50%; repeat use 5/50%; feedback 0/0%; documents and questions suppressed (no count/rate). Empty campaign no_data; small campaign suppressed with no population. These visible values do not establish the hidden numerators. A 10/10 activation fixture is distinct from the older 10-member/5-activation integration fixture.

Task engagement can support discussing a cohort-wide reminder hypothesis with the partner. It cannot determine who needs a reminder, overdue maintenance, verified completion, claims reduction, underwriting, pricing, credit, valuation or financial outcomes. Those need separately approved purpose, operational task type/lifecycle linkage and eligible denominator; no individual targeting is authorized by this pack.

## Runnable checks and results

On ced41a0a22be5b3b6f16208cf693f79b0d89943d, run from backend:

- node scripts/verifyPartnerEvidence.js — PASS 3 December: fixed calendar filters, dedupe, repeat days, empty/small/cell/complement suppression and coverage.
- node scripts/verifyPilotReportingCoverage.js — PASS 3 December: representative mocked service/dependency checks. This is not a real database or HTTP smoke.
- node scripts/verifyPartnerAccessPolicy.js — PASS 3 December with synthetic required env placeholders and AUTO_SYNC_DB disabled/default. Four roles/four partner types, lifecycle, individual-data denials, admin separation and safe response policy. Initial invocation without env failed on missing PORT; rerun passed without connecting to DB.

These checks open no server, mutate no real partner grants, and leave the existing 3000/8360 demo untouched. No production secrets or real reporting allowlist was used. Existing smokePartnerEvidence.js is a runnable real-MySQL follow-up: run only against a confirmed isolated synthetic database using its normal migrations; verify fixture cleanup. KAN-12 prior MySQL/browser evidence is historical evidence, not a new target-environment pass.

## Decisions, owners and completion gates

1. Jason Ryan, interim product/pilot owner: approve or revise pilot targets and the admin-versus-monthly interpretation table; resolve action-view measurement gap, feedback-rating omission and maintenance reminder wording. Explicitly select the permitted external pack version.
2. Named privacy/compliance reviewer (Jason to appoint; external legal/privacy review retained): accept or revise threshold 10/cell 5, visible zero/all cells, differencing across exports/months and partner background knowledge; current-consent retrospective eligibility; withdrawal/export retention; allowed purpose and exact pack schema. Aggregate output is not a formal anonymity guarantee.
3. KAN-16 governance owner: supply approved consent copy/version, withdrawal/deletion policy, identity verification, retention and handling/incident ownership. Reuse the same scope contract; do not independently approve it here.
4. Deployment/technical owner: identify a real target environment and complete migrations, authorization/consent/withdrawal/race/exports and full journey rehearsal on exact deployed SHAs. Local folder suffix staging is historical; no hosted staging/production exists per current environment-status.
5. Product/pilot owner records external release decision only after the signed decisions and environment evidence above. KAN-19 stays open; real programme allowlisting remains disabled.

No backend or frontend code changes are required to prepare this review. If owners retain the missing task-view/failure/support measures, create concrete scoped follow-ups and use the feature branch/PR review loop before claiming coverage. A metric source existing is not acceptance of its interpretation.

Concrete missing-view source follow-up created after duplicate search: [KAN-48](https://jasonryanhello.atlassian.net/browse/KAN-48). Product must approve retirement/rewording or a precise view source and implementation; this planning ticket does not itself approve collection.

### Reproduce access policy check without service credentials

From the reviewed backend checkout (dependencies installed), the following launches only the policy verifier with synthetic configuration. It does not launch HTTP, enable reporting or migrate/sync a database.

```python
import os, subprocess
env = os.environ.copy()
values = {
    "PORT": "18362", "DB_PORT": "3306", "DB_HOST": "127.0.0.1",
    "DB_NAME": "synthetic_no_connection", "NODE_ENV": "test",
    "SENDGRID_API_KEY": "SG.synthetic.synthetic", "AUTO_SYNC_DB": "false",
}
for key in ["PORT", "DB_PORT", "DB_HOST", "DB_NAME", "DB_USER", "JWT_SECRET",
            "SENDGRID_API_KEY", "OPENAI_API_KEY", "FRONTEND_URL", "APP_NAME",
            "SERVER_BASE_URL", "AGENCY_REF", "CLIENT_ID", "CLIENT_SECRET", "NODE_ENV"]:
    env[key] = values.get(key, "synthetic-check-only")
env["AUTO_SYNC_DB"] = "false"
subprocess.run(["node", "scripts/verifyPartnerAccessPolicy.js"], env=env, check=True)
```
