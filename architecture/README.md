# Architecture

The implemented local sales workflow uses a single SQLite transaction for each business transition. Unique event identifiers prevent replay. A repeated identifier with changed content is rejected. Contacts use normalized email uniqueness. Each proposal binds its payload hash, requester, reviewer and expiration. Simulated delivery, follow-up creation and audit history commit atomically.

![Local inquiry, approval and simulated delivery](diagrams/local-sales.svg)

[Editable flow](local-sales.mmd)

## Requirements for a cloud version

No AWS infrastructure is included. A cloud version would need an approval callback that can wait for a person, for example Standard Step Functions, and event and action idempotency at each adapter. Local transactions validate only the local simulator. External delivery needs provider idempotency or reconciliation after ambiguous failures.

## Trust boundaries

Local reviewer names are simulated actors. The database and CLI are operated by one trusted local user. A user able to edit the database can bypass application controls. Production authentication, authorization, customer isolation, encryption and external action execution require further implementation.
