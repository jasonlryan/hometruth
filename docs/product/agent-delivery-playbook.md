# HomeTruth Agent Delivery Playbook

**Status:** Active working agreement
**Owner:** Jason Ryan
**Last updated:** 2026-08-02
**Applies to:** HT-328 onward and all subsequent HomeTruth work

## Ontology → database → feature

Every HomeTruth UI capability starts with a connected domain entity and a real data table. Apply this order before coding and again at review.

1. **Ontology.** Record the user outcome, owning person or programme, exact Admin concept IDs, relationship and access boundary in the ticket. Update the domain model and Admin ontology together whenever meaning changes. A planned concept cannot back a live feature.
2. **Database.** Identify the actual tables, columns, joins, constraints and migration. Verify them on an isolated migrated database. Prove authorised read, write where applicable, reload, missing data and denied access. If the connection is missing, implement and verify it first. Reuse existing storage when it expresses the meaning. Derived values must trace to their source records.
3. **Feature.** Bind the scoped service, route, response fields, UI entry points and regression tests. Register the binding in the frontend's `scripts/review/contracts.json`. Never use a fixture, hardcoded value, local storage or a client-side permission check as proof of durable state or authority.

Stop before implementing or approving a feature if any link is missing. Include the evidence in the PR. Run `npm run review` in the paired frontend checkout with an isolated migrated test database. Resolve blocking failures before marking ready. Review advisory findings individually. Preserve existing demo data and ports.

## Purpose

This is the persistent handoff for agents working in the HomeTruth workspace. It records the delivery flow already established here so that a new session can continue without recreating process, branch or review decisions.

## HomeTruth does the work behind a homeowner’s question

Treat the homeowner’s requested outcome as the unit of work. Carry the original question and authorised home or item through each step until HomeTruth can answer or explain which fact is missing. Use the ontology to identify the relevant records, then have the backend choose the tools, check permissions, retrieve evidence and verify its relevance. The interface presents the result, its source and any decision the homeowner genuinely needs to make.

For example, when someone asks how to use a setting on their washing machine, resolve the appliance, check its saved evidence, and find and read a suitable official manual if necessary. Give the instruction in the same conversation with a passage and source. A request for the manual itself should return the manual. The homeowner should never need to check Vault, choose a search provider, download a file or repeat the question to get an answer. If two machines match, ask which one and then continue automatically. If the source cannot be verified, explain precisely what could not be established.

Keep routine read-only retrieval separate from decisions such as keeping a document, sharing a private record or authorising a paid action. Reuse a valid scoped approval and ask once when a new decision is required. Permanent saving is optional for a read-only answer.

In ticket acceptance and code review, rehearse the same request with suitable evidence already held and with that evidence initially missing. Check that both reach the requested outcome, the source supports the answer, and each user interaction resolves a genuine ambiguity or decision. Record any manual steps still required.

### Architecture for adding a HomeTruth workflow

Apply the [platform decision for external agents and connectors](platform-agent-access.md) across domains. Define the domain operation independently of its first UI and record its intended audience. The platform owner separately approves which capabilities external clients can invoke.

**Outcome-driven orchestration (ODO)** is the HomeTruth design standard for new or materially changed workflows where the product can carry context, resolve evidence or prepare an action for the user. KAN-49 delivered the first two examples on main: cited appliance answers from Ask and the item page, and reviewed service quote drafts from Control Centre and item history. Quote delivery is simulated. Adoption elsewhere is incremental.

Specify ODO in the owning Jira ticket before changing the UI. Describe the user's outcome in their words, the context each entry point already has, the ontology entities and storage that supply the evidence, and the service responsible for returning the result. Identify exactly when progress requires a missing fact or approval. In review, demonstrate the journey from each supported entry point and identify any step where the user still has to find a record, repeat context or reconcile state.

| Owner | Responsibility |
| --- | --- |
| Entry point (Ask, an item, Control Centre or another authorised surface) | Carry the original request and known record identifiers. Render the response and resume the request after clarification. Treat client-provided context as a hint. |
| HomeTruth backend | Authenticate the caller, resolve their permitted scope, and route the intended operation to its domain service. A durable handoff identifies the operation explicitly so it can survive wording changes. |
| Domain service | Select and verify evidence, invoke tools, enforce domain rules, and return an answer with sources, a draft, a specific clarification, an approval request or an explanation of missing evidence. Recheck relevant access and source revisions before returning private evidence or committing an action. |
| Specialist runtime | Run a bounded specialist task through the existing dispatcher and SDK when needed. The calling service checks the result and applies HomeTruth's spend, access and persistence rules. Ordinary record lookups and updates can run directly. |
| Domain records | Own durable facts, provenance, approvals and revisions. Use stable identifiers for retries that can cause side effects. Scope approval to the recipient, evidence and revision where these affect the action. |

For each new workflow, start with an ontology and storage map. Trace the request through the authorised records and sources to its outcome, flag missing relationships and decide whether a compatible migration is needed. Specify what can happen automatically, what requires clarification and what requires approval. Reuse the same domain operation across entry points. Extract shared code when multiple implementations demonstrate the same responsibility.

For example, an appliance question may resolve a verified manual and return a citation without saving the PDF. A boiler reminder may resolve a service visit and prepare a quote draft. A previous provider name establishes neither a verified contact nor a homeowner preference. The quote service owns approval and dispatch. Partner and admin workflows must resolve their own authorised scope; a programme analyst's aggregate access confers no access to the underlying homeowner documents.

Verify each adopted workflow from its normal entry points with evidence present, missing, stale and inaccessible. Exercise ambiguity and resumption. For actions, also verify retry behaviour and reapproval after material changes. Record the implementation and rehearsal status in the owning Jira ticket.

### Survey acceptance example

“What did my survey flag?” starts with authorised property records and ends with a supported finding, its source, or a precise explanation of what is missing. Offer the source for inspection. If a file is needed, request it in context and resume the same question after processing. “Upload my survey” ends when the document has been accepted for the intended property and the homeowner receives confirmation. “Show me the survey” ends when the relevant document opens. All three use the same records but have different completion tests.

Before accepting a handoff, ask what information or permission the next screen supplies. Opening an evidence viewer is appropriate when the person wants to inspect evidence. Sending a homeowner there to identify a document HomeTruth can already resolve adds work. For multi-home accounts, resolve the intended property and check access before retrieving private evidence. Reopen the conversation and repeat after an account or permission change.

See the [3 December code and Jira review](odo-review-2026-12-03.md) for ownership and remaining verification.

## Current Environment

As confirmed on 19 November 2026, HomeTruth runs locally only. No hosted staging
or production environment exists. The `-staging` folder suffixes and old team
server references are historical, not deployment destinations. Use
[Environment status](environment-status.md) for current addresses and future
hosting safeguards. Do not describe local smoke tests as staging verification,
or GitHub merges and optimised builds as deployments.

## Workspace And Source Of Truth

| Repository | Role |
| --- | --- |
| HomeTruth_BE-staging | Backend implementation |
| HT_Frontend-staging | Frontend implementation |
| [HomeTruth Jira](https://jasonryanhello.atlassian.net/jira/software/projects/KAN/boards/2) | Authoritative work items, acceptance criteria, verification and delivery status |
| HomeTruth-tickets | Historical HT ticket sources and supporting references |
| hometruth DOCS | Product, strategy, technical and operating documentation |

Treat the ticket and linked product document as the contract for a workstream. Read the surrounding completed tickets and relevant implementation before changing code. Do not replace current product boundaries with assumptions from legacy product material.

## Reuse Jira issues before creating new ones

First look for an existing outcome that covers the work. Keep technical steps and checks in that issue. For a genuinely separate deliverable, search HomeTruth Jira with:

```jql
project = KAN AND labels = "available-for-reuse" AND statusCategory = "To Do" AND assignee IS EMPTY ORDER BY key ASC
```

Use the lowest available key of the appropriate issue type before creating anything new. Re-read it immediately before use. Confirm its placeholder title, empty description, no parent, no active dependencies, subtasks or intervening work. Do not repurpose an ordinary open ticket. Replace the placeholder with the outcome, scope, exclusions, acceptance and verification. Set the right parent and labels, remove the pool label and verify. Old activity belongs to the previous use. Cite dated revisions for historical evidence.

Keep available issues open and outside active epics. Exclude the pool from delivery counts with `AND (labels IS EMPTY OR labels NOT IN ("available-for-reuse"))`. Record why no suitable existing issue was available if a new one is needed.

## HT-328 Handoff

HT-328 is the active functional B2B partnership foundation. The authoritative product scope is [B2B2C Partner Programme Scope](b2b2c-partner-programme-scope.md).

Current state:

- the B2B2C scope, shared core, vertical-pack boundary and HT-329 through HT-334 backlog are documented
- an insurer is the reference pack because it reuses the existing partner/cohort/consent pilot foundation
- mortgage providers, home developers and other B2B clients must use the shared core rather than bespoke forks
- HT-328 remains open until its functional workstreams are implemented and merged

For HT-328:

1. Read the scope, HT-328 and its active workstream tickets before changing code.
2. Start the next uncompleted functional workstream on a ticket-named feature branch and use the complete PR review/fix loop.
3. Preserve homeowner-first value, aggregate-only default partner reporting and explicit consent for any individual sharing.
4. Do not build insurer-only architecture or defer mortgage-provider, home-developer and other B2B compatibility to a later rewrite.
5. Documentation/ticket-only changes go directly to main; every backend or frontend change uses the feature-branch PR loop.

HT-329 is the first planned code workstream.

## Branch And PR Policy

There are two distinct paths.

### Documentation And Tickets

- Documentation-only and ticket-only changes are committed and pushed directly to the relevant repository main branch.
- Do not create a PR solely for docs or ticket changes.
- Stage only intended files, run git diff --check, commit with the relevant HT number, push, and verify a clean status.
- Record decisions, verification, blockers and changed acceptance criteria in the ticket.

### Backend And Frontend Features

- Every code feature starts from a ticket with objective, scope, out-of-scope boundary, acceptance criteria and required verification.
- Use a ticket-named feature branch and one draft PR per feature.
- The branch is the only place code changes and review fixes are made.
- The pull request targets the repository-authoritative integration branch. Main is the current expected target for HomeTruth, but agents must inspect rather than assume; a repository may use dev in a different context.
- Never commit, push or repair feature code directly on the target branch.
- Never create a second PR to avoid reviewing or fixing the first.

## Required PR Review Loop

Use the installed pr-review-fix-loop skill for every HomeTruth code ticket. It is intentionally generic and must not be edited for HomeTruth-specific branch names.

1. Read current instructions, ticket and repository conventions.
2. Inspect git status, worktrees, branch/upstream, remotes, existing PRs and the target branch.
3. Identify a clean base-review worktree and a separate feature worktree. Preserve unrelated dirty work; never reset or discard it.
4. Fetch and fast-forward the base branch. Record its SHA.
5. Reconcile the base into the feature branch when it advances. Do not rebase a pushed feature branch unless Jason explicitly asks.
6. Implement and validate on the feature branch only.
7. Commit intentional files, push and create or update one draft PR.
8. Review the complete three-dot diff from the clean base worktree, including callers, migrations, authorization/privacy, regressions, UX and test quality.
9. Fix every actionable finding only on the feature branch. Add a regression sensor where appropriate. Push and repeat the base-to-feature review.
10. Keep the PR draft through the internal review/fix loop. Make it ready once, only after the final local gate passes; then inspect the resulting CI run.
11. Call a PR clear to merge only when it is current with its base, mergeable, reviewed with no actionable findings, clean, fully pushed, validated and supported by accurate ticket evidence.

After merge, switch the implementation worktree to the target branch, pull the merge result, verify the expected commit is present and update ticket evidence. Do not delete branches or worktrees that contain user changes.

## Tools And Skills

Use the smallest reliable tool for the job:

- rg and rg --files for repository discovery.
- git status -sb, git worktree list --porcelain, git log, git diff --check, and non-interactive git commands for repository state.
- The GitHub tools or gh for PR state, checks, review threads and mergeability.
- The pr-review-fix-loop skill for the complete feature-to-PR loop.
- github:gh-address-comments for actionable review feedback.
- github:gh-fix-ci for GitHub Actions failures.
- playwright or the browser-control skill for frontend feature validation. Bind any local server to the feature worktree and prove the tested browser is serving that exact head.

Use existing repository scripts for builds, migrations and tests. For any migration or retrieval change, test both the narrow logic and the real configured dependency path when credentials/services are available. Describe unavailable target-environment checks as gaps, never as passes.

## Review Standards

Reviews must lead with findings, in severity order and with precise file/line evidence. A statement of no findings means the full diff and surrounding behaviour were inspected; passing tests alone do not satisfy review.

Every review checks, where applicable:

- correctness and failure paths
- authorization, privacy and consent boundaries
- persistence, migration and rollback safety
- API and backward-compatibility contracts
- property/user/partner data isolation
- UI states, accessibility and exact-head browser behaviour
- observability, reporting accuracy and no-data behaviour
- scope discipline and test quality

## HomeTruth Product Guardrails

- Homeowner value comes first.
- A partner receives aggregate-only evidence by default.
- Individual property, document, task, profile or behavioural access requires explicit consent, approved purpose and a separate intentional product path.
- Do not introduce claims, underwriting, pricing, credit, valuation or regulated-advice assertions without approved evidence and copy.
- Build a common partner-programme core before vertical-specific customisation.
- Insurer is the first proposed pack; mortgage-provider and new-build packs remain future validation work, not parallel implementation.

## Completion Evidence

For every ticket, keep the ticket accurate:

- implementation and verification performed
- focused and broader checks with results
- PR URL and base/head SHA where code changed
- review result, follow-up fixes and CI outcome
- remaining limitations, target-environment gaps or external decisions

Do not mark a ticket complete, a PR clear to merge, or a release ready beyond the available evidence.

## Scalable memory architecture

Use the approved [scalable memory architecture](scalable-memory-architecture.md) for person, property and person-at-property memory, authoritative records, permissioned evidence, ODO run state and derived index lifecycle. It distinguishes existing implementation from the target contract. Rehearse the roof and street-leak fixtures and map ontology gaps before migrations. KAN-51 is the first focused implementation workstream for current-source authorisation in selected-home fact/task context.

## Main demo port reservation

Reserve localhost:3000 for the main HomeTruth demo at all times. The public homepage, Maya, Admin and Partner journeys share that origin and login switcher. Launch the frontend and core API only from the permanent demo-main/frontend and demo-main/backend main checkouts. Keep configuration, credentials and dependencies in persistent demo directories. The core API is local port 8360. Preserve the existing investor MySQL and Qdrant volumes.

Feature work belongs in isolated worktrees on other ports. Use separate fixtures and databases for feature writes. Integrate through a reviewed PR, merge to main, then fast-forward the permanent checkout and coordinate a single demo restart. A busy demo port is a reason to stop a preview launch. During presentations leave the running demo in place.

After a planned cutover verify a live homepage answer, Maya's populated Control Centre, Admin's Brighton Data Room, and the Partner programme logins through localhost:3000.
