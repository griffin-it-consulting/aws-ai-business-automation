# AI Business Automation — commercial brief

[Español](COMMERCIAL-BRIEF.es.md) · [Technical documentation](README.md) · [Solution selector](https://github.com/griffin-it-consulting/griffin-it-consulting/blob/main/SOLUTIONS.md)

## When this is the right starting point

A sales operations team or consultant needs to evaluate lead intake, response review and follow-up evidence before choosing external integrations. Published version 0.2.0 provides a local Sales Kit: Python CLI, SQLite CRM, fixed response templates, human review with simulated actors, durable workflow execution and HTML/JSON reports.

The name describes the platform direction. This preview does not call an AI model, send real messages or connect an external CRM. The other four kits and cloud platform are not part of the published functional delivery.

## A focused workflow evaluation

Use a synthetic lead and the published [workflow guide](docs/WORKFLOWS.md). Agree the qualifying intents, consent rule, approval owner and approval lifetime before running the scenario.

| Review activity | Evidence available locally |
| --- | --- |
| Capture a lead and prepare a response | Persisted contact, event and payload-bound proposal |
| Run until a reviewer acts | A durable waiting state and proposal identifier |
| Approve with a distinct local actor and resume | One simulated delivery and a follow-up record |
| Repeat the same execution | No duplicate delivery; original workflow and input remain bound |
| Try rejected, expired or altered content | Blocked delivery covered by the acceptance tests |
| Export the result | HTML/JSON records for the evaluation discussion |

Review names are test actors, not authenticated organizational identities. Production separation of duties requires an identity and authorization implementation.

## Acceptance and next implementation scope

The recorded evidence comprises eighteen local acceptance tests; see [validation](VALIDATION.md). A local pilot should produce an agreed sales process, sample inputs, decision records and a list of integration gaps.

For a real channel or CRM, agree consent handling, credential ownership, provider contracts, identity, delivery reconciliation and failure recovery. Those integrations need separate implementation and acceptance; local simulation does not prove provider delivery or customer conversion.

## Commercial scope

Define one lead source, one response scenario and the evidence required before widening the engagement. Licensing, implementation, provider charges and support are separate terms; see [license status](LICENSE.md). No sales uplift, labor savings or SLA is guaranteed by this preview.

## Discuss a scoped pilot

[Contact Emanuel Gonzalez Michea](https://www.linkedin.com/in/emanuel-gonzalez-michea/) with the lead source, review process, intended CRM/channel and success criteria. Use synthetic examples and keep customer data and credentials out of public channels.
