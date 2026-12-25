# Architecture

The implemented local sales workflow uses a single SQLite transaction for each business transition. Unique event identifiers prevent replay. A repeated identifier with changed content is rejected. Contacts use normalized email uniqueness. Each proposal binds its payload hash, requester, reviewer and expiration. Simulated delivery, follow-up creation and audit history commit atomically.

```mermaid
flowchart LR
    A[Synthetic lead] --> B[Validate and deduplicate]
    B --> C[Local CRM]
    C --> D[Deterministic response]
    D --> E[Pending approval]
    E --> F{Valid independent review}
    F -->|Approved, consent, unchanged, unexpired| G[Simulated delivery]
    F -->|Denied or invalid| H[Blocked]
    G --> I[Follow-up proposal]
    I --> J[HTML and JSON report]
    B -. Transactional persistence .-> K[(SQLite)]
    E -.-> K
    G -.-> K
```

## Requirements for a cloud version

No AWS infrastructure is included. A cloud version would need an approval callback that can wait for a person, for example Standard Step Functions, and event and action idempotency at each adapter. Local transactions validate only the local simulator. External delivery needs provider idempotency or reconciliation after ambiguous failures.

## Trust boundaries

Local reviewer names are simulated actors. The database and CLI are operated by one trusted local user. A user able to edit the database can bypass application controls. Production authentication, authorization, customer isolation, encryption and external action execution require further implementation.
