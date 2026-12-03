# HomeTruth ODO review, 3 December 2026

This review used frontend main `2ebdb5c`, backend main `5afd547` and the descriptions and statuses of all 47 issues returned by the HomeTruth Jira project. It traced application entry points and the domain operations behind them. Runtime claims below distinguish the configured local rehearsal from source inspection. Jira owns subsequent delivery status.

## Findings and ownership

| Homeowner or operator goal | Behaviour on the reviewed revisions | Follow-through |
| --- | --- | --- |
| Ask a question about my home and return to it | The guest-to-Maya washer flow retained the question, clarified the home once and returned a cited saved manual. Ordinary Ask builds property facts, tasks and linked-document scope only when a property ID is supplied. Reopening a general conversation can lose that context. With web search enabled, the configured external search service can receive the question text. Verify that a private question stays local when its evidence is already available. | KAN-30 owns destination, resumption and distinguishing general advice from private questions. Test a two-home owner and access revocation. |
| Know what my survey flagged | Control Centre can open a saved passage. Document chat deliberately confines itself to one document. Vault omits the property ID from the upload form even when navigation supplies it. The backend already accepts that ID and has a PropertyDocument association; the global library intentionally lists the owner’s files. A partial failure can still produce HTTP 200. | KAN-36 owns scoped document association, evidence resolution and passage return. KAN-30 owns continuing the originating request. KAN-34 supplies existing evidence limits. |
| Understand or operate my appliance | Ask and item assistance reuse the appliance service. A registered reference can fail before another authorised source is tried. The older manual review and selected-record paths expose steps that can be mistaken for prerequisites. Reopening a specialist-assisted answer can lose the run reference. | KAN-42 owns source progression, KAN-31 owns the equipment entry point, KAN-39 owns safe result reuse, KAN-41 owns pilot verification. Identity conflicts and revoked access must stop retrieval or prompt an appropriate clarification. |
| Prepare a quote or repeat visit | A source-backed draft, explicit recipient/revision approval and idempotent simulated dispatch are appropriate. An earlier provider name alone does not prove a preferred or reachable contractor. | KAN-5, 6 and 49 describe the existing demo boundaries. Actual delivery, booking and payment require separate product decisions. |
| Understand partner programme results | Opening the programme loads evidence automatically. Choosing the reporting period or deliberately exporting the authorised pack serves the analyst's goal. Partner access is aggregate by default. | KAN-12, 19, 25 and 48 own the metric, privacy and pilot boundaries. A generated action is insufficient evidence of a view or of completing the homeowner's task. |
| Inspect or operate HomeTruth | Vault browsing, knowledge search, ontology exploration, data inspection, explicit exports and reset/import commands have a purpose when requested by their authorised user. The Operations walkthrough uses simulated state. | Keep the operator and investor boundaries in KAN-20, 44 and 45. Seeded, simulated and live paths need distinct rehearsal evidence. |

Code landmarks for reproduction include frontend `src/pages/AskAI.jsx`, `src/pages/Documents.jsx`, `src/features/items/ItemWorkspace.jsx`, `src/features/items/ManualAskAction.jsx` and `src/components/PartnerEvidencePanel.jsx`. Backend landmarks include `services/unifiedRetrievalService.js`, `Controllers/AI/ai_chat.js`, `Controllers/userDocumentChatController.js`, `services/applianceQuestionService.js`, `services/applianceConversation.js` and `services/quoteRequestService.js`.

## Jira coverage

Numbers in this table are HomeTruth KAN keys. The rows account for every issue returned. Each owning ticket retains its existing status and release boundaries.

| Jira keys | Review disposition |
| --- | --- |
| 4, 30, 31, 36, 39, 41, 42, 45 | Updated acceptance in Jira. These cover the portfolio gate, homeowner entry and resumption, evidence access, retrieval, replay, and demo and pilot proof. |
| 5, 6, 34, 49 | Delivered foundations. Preserve quote approval, source limits, service history and carried context. Relevant follow-up defects belong to the active owning issues above. |
| 7–11 | Project brief, incident, address rights, improvement value and area-context discovery already start with entities, source rights and an evidence or feasibility decision. No implementation implied by this review. |
| 13, 26–29 | External agent and OPDA work has separate scoped grants, revocation, provenance and pilot decisions. First prove one useful authorised read. |
| 32, 33, 35, 37, 38, 40, 43 | Provider readings, interpretation, homepage component reuse, runtime dispatch, run limits, delegation and troubleshooting video already have bounded purposes. A verified video is optional; a second agent needs a demonstrated task. |
| 12, 16–19, 21, 23–25, 48 | Partner evidence, privacy, reporting and readiness. Explicit grants, suppression and launch decisions are necessary controls. |
| 2, 14, 15, 20, 22, 44, 46, 47 | Jira onboarding, CI, support, corpus loading, mailbox validation, admin reference material and team coordination. Each has an operator or organisational deliverable. |

The configured saved-manual and direct survey-upload demonstrations establish only those outcomes. The cross-document survey answer, sustained context across private chat history, fresh paid lookup, external delivery and human usability acceptance require their own evidence.

## Repairs verified after the review

- [KAN-42 backend PR 32](https://github.com/jasonlryan/HomeTruth-be/pull/32) repairs recovery from a stale registered public manual. HomeTruth tries fresh official resolution and the existing bounded specialist path when permitted. Model conflicts and revoked access remain hard stops. The live missing-manual branch still needs a configured provider rehearsal.
- [KAN-36 frontend PR 39](https://github.com/jasonlryan/HomeTruth-fe/pull/39) and [backend PR 33](https://github.com/jasonlryan/HomeTruth-be/pull/33) preserve the explicit property on upload, commit the owned document and property link together, and distinguish stored files from complete, partial or unavailable search indexing. Search results are checked against current SQL ownership and relevant property access. Both changes reuse the existing schema.
- A Chrome rehearsal with Maya and an isolated MySQL database verified that a survey uploaded from her property profile belonged to property 1001 after reload. Direct Vault upload remained global. With indexing offline, the file remained available and the screen correctly reported that search was unavailable. The final candidates passed 151 frontend and 106 backend tests. This rehearsal did not exercise live embeddings or generate a survey answer.

“What did my survey flag?” subsequently passed against both an existing property-linked survey and a missing survey attached in Ask. The configured Chrome/MySQL rehearsal retained one chat turn through login, home and document clarification, attachment and cited answer. The selected-home Control Centre entry skipped home clarification. Removing the property link denied a subsequent read. See [KAN-30](https://jasonryanhello.atlassian.net/browse/KAN-30) and [KAN-36](https://jasonryanhello.atlassian.net/browse/KAN-36) for revisions and test evidence. This slice covers grounded findings in supported survey text; targeted interpretation and follow-up creation retain their own acceptance criteria.
