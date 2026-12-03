# Property follow-ups capability, version 1

**Outcome.** “What needs following up at my home?” The caller can display a useful answer from one read. HomeTruth resolves the subject, checks evidence and returns accessible actions with known dates and limitations. This defines the semantic contract across transports. Existing first-party HTTP response shapes remain supported. External publication is planned.

## Caller and inputs

The application supplies trusted caller context after authentication: acting person and operation, plus client identity and active grant for a delegated call. A requested home is a selector, never proof of authority. A client cannot set the acting person or widen purpose through tool arguments. Scope is a single home per invocation. Resolve an unambiguous authorised home, or return a clarification containing only permitted choices. A selected inaccessible home yields the same unavailable outcome as an unknown home.

## Resolution

1. Verify the person's current relationship and permission for the home and operation. For delegated access additionally require the active grant, named recipient, purpose and applicable evidence/disclosure scope. Missing delegated authority denies the call.
2. Resolve Property Task and any Property Fact or Evidence Source it derives from. Follow the original property-document association to the active upload and its current rights. Apply the decision to derived titles, deadlines, metadata, history and citations before grouping, counting or limiting. Preserve deliberately property-visible records.
3. Return a bounded set of permitted follow-ups. A citation identifies supporting evidence and requires a fresh access check on open. A retry or later request re-evaluates authority. Retrieved documents are evidence only. This operation has no domain side effects.

## Result and errors

The proposed adapter result is versioned independently of internal storage. A successful result has an array of follow-ups. Each contains a scoped reference, action text, known due date or null, and zero or more permitted citations. Include a qualification when it changes how the recipient should understand the action. A citation contains an opaque reference and a permitted label. Use server-enforced page bounds; any continuation must preserve the caller and home scope and recheck current permissions. No hidden-row totals or private source identifiers enter the result. An empty array means there are no visible matching follow-ups. It says nothing about other people's records.

Example of an authorised first-party result (illustrative values):

```json
{"version":1,"outcome":"answered","followUps":[{"ref":"action-A","action":"Arrange a roof inspection","dueDate":null,"qualification":"The surveyor could not inspect the roof void.","citations":[{"ref":"evidence-A","label":"Building survey, page 2"}]}]}
```

Other outcomes are clarification for an ambiguous authorised subject, unavailable for inaccessible or missing targets, and temporary failure when the read cannot be completed. Never turn a dependency failure into a successful empty list. An out-of-scope action such as booking requires a separate operation.

## Acceptance and ownership

Use the same synthetic home with one private survey follow-up and one shared task. The uploader sees both; a co-owner sees the shared task only. Repeat after unlinking and after the relationship ends. Check grouped views, task history and direct passage lookup. For delegated v1, additionally test a client granted shared follow-ups only, a wrong home, and grant revocation while the token remains valid. Reopening a citation must respect the same boundary. Reject writes. Neither client receives evidence it cannot disclose onward.

KAN-52 implements first-party read parity using existing API contracts. KAN-28 owns delegated identity and grants, KAN-29 owns the versioned MCP adapter and wire schema, and KAN-13 owns named-client validation. [Platform architecture](platform-agent-access.md).
