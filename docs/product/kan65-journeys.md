# KAN-65 journey evidence

The eight source integrations use the existing KAN-64 ledger. For each J row, an authenticated review was persisted with no approved action. Two approval requests raced. MySQL held one approved action and the read returned the recorded state. A second user and stale source key were refused. A separate Chrome run approved each suggestion through its product screen. Outcome writes and read-back used the authenticated API. These checks used disposable MySQL on localhost and synthetic accounts.

| Story and input | Scope and verb | Decision and target | Outcome and database check | Negative case | Test and result |
|---|---|---|---|---|---|
| 1 · two saved annual charges | Personal · Decide | Select listing and reason | Private choice in approved_actions, remove other bookmark | Missing units or foreign currency | J comparison passed |
| 2 · claimed guest question | Personal · Request | Save service prompt | Exact claimed chat and private reply | No login, expired, replay, wrong claimant | J claim passed |
| 3 · accepted care field | Home · Verify | Create incoming owner check | Field revision retained, unknown date recorded, task completed | Withdrawn receipt, seller task visibility | J transfer passed with accepted fixture. Buyer flow awaits KAN-70 |
| 4 · matched manual | Home · Schedule | Choose reminder date | Dated task and care event in home_items history | Absent, wrong, replaced, ambiguous and disabled manuals | J item passed for linked manual. Full Ask retrieval variants remain to verify |
| 5 · survey observation | Home · Investigate | Approve task, simulate dispatch | Quote revisions and simulated delivery | Lost access | R service passed. KAN-70 product check pending |
| 6 · repair invoice | Home · Reconcile | Compare payment evidence | Visit, work, test, allocation and follow-up | Duplicate, dispute, stale edit, concurrent approval | R service passed. KAN-70 product check pending |
| 7 · simulated device event | Home · Verify | Create check, observe and confirm separately | Link reviewed observation in concern_task_links and record closure | Wrong evidence binding, out-of-order and corrected event | J event passed. No live device |
| 8 · private plan | Home · Record | Prepare brief, preview, separately approve simulation | Revised private budget leaves disclosure snapshot intact | Stale preview and excluded private fields | J plan passed. No recipient contacted |
| 9 · missing receipt | Home · Request | Look for payment evidence | Receipt and adjustments checked in repair flow | Access loss | R service passed. KAN-70 look-back pending |
| 10 · buyer handover | Home · Share | Review field disclosure | Requires seller-to-buyer database proof | Withdrawn disclosure | KAN-70 pending. Accepted fixture alone is insufficient |
| 11 · eligible settings | Personal · Decide | Select and confirm tone or format | Home-scoped result, no inherited task, Ask style removed on withdrawal | Missing target membership, ended relationship | J preference passed. Ask retrieval refused the old home and excluded prior details in the new context |
| 12 · measured metric | Programme · Investigate | Manager queues review and records decision | Aggregate-only outcome in approved_actions | Small group, withdrawn consent, other roles, revoked grant | J aggregate passed. Four-role screen and export checks matched before and after withdrawal. Print checked through PartnerEvidencePanel tests |

J uses [rehearse-journeys.js](https://github.com/jasonlryan/HomeTruth-be/blob/060123989efee0acc746b45ccf78718bd039bcab/scripts/rehearse-journeys.js) via the isolated verify-repair-http.js runner with --journeys. R uses the same runner without that option. The repair fixture substitutes external PDF classification and vector indexing. Both runners require a migrated disposable kan64_* schema on loopback. No live fixture writes.

The existing three-view atlas describes 81 tables. Versions, decisions and current outcomes use recommendations, recommendation_events and approved_actions. A source key includes actor, source identity, revision and authority. Private and programme work do not enter household task lists. The brief and alert pathways simulate external actions. The preference policy uses explicit opt-in, 90-day expiry and withdrawal. Unclaimed guest exchanges expire after 24 hours of inactivity. These defaults need product confirmation before general release.

Supplemental isolated checks used the same HTTP fixtures with local assertions for replaced and ambiguous manuals, the old and new home retrieval contexts, and authenticated reports and exports. Print protection was checked at the component level. Chrome submitted all eight approvals with keyboard focus, 320, 390 and 1440 pixel layouts, 200% review panel zoom and sampled body text contrast of 14.46 to 1. This was not a full accessibility audit.

The live local demo runs [backend #58](https://github.com/jasonlryan/HomeTruth-be/pull/58) and [frontend #61](https://github.com/jasonlryan/HomeTruth-fe/pull/61). Automatic approval review blocked live POST checks on the new action endpoint. Chrome excluded that endpoint from the live smoke test. The existing homepage answer, populated Maya record, original recommendations GET, repair record, Brighton, 12 Admin links and eight partner and preview logins passed. Investor row counts changed only for guest chat and partner audit activity.

Combined sign-off remains open for KAN-70 and the cross-surface checks listed above.
