![AWS AI Business Automation](assets/banner.png)

# AWS AI Business Automation Platform

**Review sales approvals and consent before connecting a CRM or sending messages.**

Architecture V2 · Series 07/07 · Engineering preview 0.2.0 · Target 1.0.0

[Español](README.es.md)

An inspectable local foundation for evaluating lead handling, response preparation, human review and simulated delivery. The first edition provides persistent execution history and repeatable sales scenarios.

## Business value

For sales operations teams and consultants who need to inspect lead capture, response ownership and decision evidence before integrating a real CRM or delivery channel.

| Decision to evaluate | Evidence available in v0.2.0 |
| --- | --- |
| What happens when an event is repeated? | One persistent contact and one simulated delivery per proposal |
| What authorizes a response? | A proposal bound to content, expiry, consent and a distinct local reviewer |
| Can work continue after review? | Durable execution with pause, resume and HTML/JSON export |

**Evaluation outcome:** an inspectable local sales workflow and a concrete list of rules and connections needed for the buyer's process. Review actors are simulated and deliveries remain local.

[Commercial brief and evaluation](COMMERCIAL-BRIEF.md) · [Choose another solution](https://github.com/griffin-it-consulting/griffin-it-consulting/blob/main/SOLUTIONS.md)

### How many proposals still need attention?

The local overview counts pending, approved, expired, opted-out, denied and simulated delivered proposals. It omits names, emails and message bodies. A fresh database returns zero counts. Detailed reports remain separate and contain contact data.

**Run locally** · Python 3.10+ · [Implementation](automation_platform/engine.py) · [Tests](tests/test_overview.py)

```sh
python -m automation_platform overview
```

## Architecture

```mermaid
flowchart LR
    Lead --> Validation --> CRM --> Proposal --> Approval
    Approval --> SimulatedDelivery --> Followup --> Report
    CRM --- SQLite
    Approval --- SQLite
```

[Architecture and trust boundaries](architecture/README.md) · [Editable diagram](architecture/local-sales.mmd)

## Current delivery

| Component | Status |
| --- | --- |
| Local Sales Kit | Implemented Python CLI and SQLite workflow |
| Human approval | Hash, expiry, independent simulated reviewer and consent checks |
| Reports | Generated HTML and JSON |
| Additional four kits | Planned |
| React command center and FastAPI | Planned |
| Eight Terraform stacks | Planned |
| External CRM, WhatsApp, n8n and AI providers | Planned |

[Implementation status](IMPLEMENTATION-STATUS.md) · [Full target specification](docs/TARGET-DIRECTIVE.md)

## Quick start

Python 3.10+ from the project root.

```bash
python -m automation_platform demo
```

Open `.local/report.html`. Running the same demo again preserves one contact and one simulated delivery. The demo uses synthetic records and fixed response templates. Local reviewer names represent test actors.

[Installation and CLI](QUICKSTART.md) · [Demo guide](commercial/DEMO-GUIDE.md)

## Local report preview

![Synthetic local sales report](assets/sales-report.png)

The screenshot shows this project's generated local report with synthetic data.

## Configurable workflows

Version 0.2.0 adds versioned JSON workflows, configurable qualification intents, approval lifetimes and durable pause/resume. Run `python -m automation_platform configure`, validate the generated configuration and resume the same run after approval. [Workflow guide](docs/WORKFLOWS.md) · [Configuration example](config/sales-workflow.json)

## Validation

Eighteen local acceptance tests cover replay across restart, concurrency, rejected/expired approvals, changed payloads, consent revocation and input validation. [Recorded evidence](VALIDATION.md)

```bash
python -m unittest discover -s tests -v
python scripts/package.py
```

## Delivery and commercial enquiries

The source package includes the local Sales Kit, tests, installation scripts, architecture documentation and SHA-256 checksums. The complete platform remains under development. [Product scope](PRODUCT.md) · [Roadmap](COMMERCIAL-ROADMAP.md) · [License](LICENSE.md)

For implementation and licensing discussions, contact [Emanuel Gonzalez Michea](https://www.linkedin.com/in/emanuel-gonzalez-michea/). Specify your intended workflow, customer systems and acceptance requirements.

## Source and security

[Python runtime](automation_platform/) · [Tests](tests/) · [Security](SECURITY.md) · [Privacy](PRIVACY.md) · [Costs](COST-ESTIMATION.md) · [Integration status](INTEGRATION-COMPATIBILITY.md)

## Author and credentials

**Emanuel Gonzalez Michea** · [GitHub](https://github.com/griffin-it-consulting) · [LinkedIn](https://www.linkedin.com/in/emanuel-gonzalez-michea/)

<a href="https://www.credly.com/badges/c7b45e88-75bf-41cf-9637-da95e00c4543"><img src="assets/aws-developer.png" width="126" alt="AWS Certified Developer – Associate"></a>
<a href="https://www.credly.com/badges/896d0fff-96f8-4eb8-8428-bc3d9430b7ce"><img src="assets/security-plus.png" width="126" alt="CompTIA Security+ ce"></a>
