<div align="center">

<a href="https://github.com/griffin-it-consulting"><img src="assets/banner.png" alt="AWS 07/07 · AWS AI Business Automation Platform" width="100%"></a>

# AWS AI Business Automation Platform

**Can a repeated inquiry trigger a second delivery after human approval?**

[![Check status](https://github.com/griffin-it-consulting/aws-ai-business-automation/actions/workflows/checks.yml/badge.svg?branch=main)](https://github.com/griffin-it-consulting/aws-ai-business-automation/actions/workflows/checks.yml)

[Español](README.es.md) · [Test evidence (4)](#tested-locally) · [Architecture](#architecture) · [Try it](#try-it) · [Scope](#scope) · [Contact](#contact)

</div>

## Tested locally

The workflow waited for approval. Two runs against SQLite left **one contact and one simulated delivery**.

26 Dec 2026 · Windows · Python 3.10.11 · Base revision [`043333e`](https://github.com/griffin-it-consulting/aws-ai-business-automation/commit/043333e32ed17488f5a5ff682eeed5b49f6cb2a2)

<p><a href="assets/local-test/02-consulta-repetida.png">
  <picture>
    <source media="(max-width: 700px)" srcset="assets/evidence-mobile-en.svg">
    <img src="assets/evidence-en.svg" width="100%" alt="Test summary · LOCAL SIMULATION · 1 simulated delivery. Runs 2. Contacts 1. Proposals 1.">
  </picture>
</a></p>

[Original screenshot · 1280 × 706](https://raw.githubusercontent.com/griffin-it-consulting/aws-ai-business-automation/main/assets/local-test/02-consulta-repetida.png) · [Cinema mode](https://griffin-it-consulting.github.io/?lang=en#evidence-ai-business-automation) · [Validation record](VALIDATION.md#local-run-with-screenshots--2026-12-26)

<details>
<summary><b>View all 4 original screenshots</b></summary>

**01 · Two runs with the same inquiry**

[![PowerShell shows one simulated delivery after each run and one proposal in the final count.](assets/local-test/02-consulta-repetida.png)](https://raw.githubusercontent.com/griffin-it-consulting/aws-ai-business-automation/main/assets/local-test/02-consulta-repetida.png)

[PNG · 1280 × 706](assets/local-test/02-consulta-repetida.png) · [Cinema mode](https://griffin-it-consulting.github.io/?lang=en#evidence-ai-business-automation)

**02 · Sample report with synthetic data**

[![Sample report with synthetic data](assets/local-test/04-informe.png)](https://raw.githubusercontent.com/griffin-it-consulting/aws-ai-business-automation/main/assets/local-test/04-informe.png)

[PNG · 1280 × 900](assets/local-test/04-informe.png) · [Cinema mode](https://griffin-it-consulting.github.io/?lang=en#evidence-ai-business-automation/2)

**03 · Local tests at the original revision**

[![Local tests at the original revision](assets/local-test/03-pruebas.png)](https://raw.githubusercontent.com/griffin-it-consulting/aws-ai-business-automation/main/assets/local-test/03-pruebas.png)

[PNG · 1280 × 850](assets/local-test/03-pruebas.png) · [Cinema mode](https://griffin-it-consulting.github.io/?lang=en#evidence-ai-business-automation/3)

**More screenshots**

- [Pause and approval of the simulated delivery](assets/local-test/01-pausa-y-aprobacion.png) · 1698 × 1016

</details>

- **Tests** · The reference run passed 22 tests per operating system. [CI](https://github.com/griffin-it-consulting/aws-ai-business-automation/actions/runs/51962231628)
- **Security** · Secrets, Python code and GitHub Actions workflow syntax. [Scan](https://github.com/griffin-it-consulting/aws-ai-business-automation/actions/runs/52077184662)

> **Test boundary.** Delivery was simulated without AWS, AI models or customer messages. [Scope](#scope)

<details>
<summary><b>Results and test conditions</b></summary>

**Two runs produced one simulated delivery.** Running the same inquiry twice left one contact and one delivered proposal. The Windows demo used synthetic data, with no AWS services, AI models or outbound messages.

| What was tested | Result |
| --- | --- |
| Before approval | The process stops in `waiting_approval` with no deliveries |
| After approval | It completes with one simulated delivery |
| The same request repeated | Still one contact and one simulated delivery |
| Automated tests in the original screenshot | 21 passed |

Local test with synthetic data. See [Try it](#try-it) for the commands.

</details>

### GitHub Actions verification

[Automated checks](https://github.com/griffin-it-consulting/aws-ai-business-automation/actions/runs/52077184621) · [Security](https://github.com/griffin-it-consulting/aws-ai-business-automation/actions/runs/52077184662) · [e561737](https://github.com/griffin-it-consulting/aws-ai-business-automation/commit/e561737b173d99de978d68376f7d63599b987629)

<details>
<summary><b>Reference run and methodology</b></summary>

**GitHub Actions** · [Two runs against the same SQLite database on Ubuntu and Windows](https://github.com/griffin-it-consulting/aws-ai-business-automation/actions/runs/51962231628) · [e1e67df](https://github.com/griffin-it-consulting/aws-ai-business-automation/commit/e1e67df4e7a4e83598191d5b845a0c6908b3ab3b)

**22 tests passed on each operating system.** Two processes repeated the inquiry against one SQLite database. Delivery was simulated.

</details>

## Architecture

![Local test · two runs. Python CLI → SQLite → JSON report. Proposed AWS design · not deployed. Step Functions → AWS Lambda → DynamoDB.](assets/architecture-en.svg)

**Can a retry duplicate a delivery?** Two processes shared one SQLite database and preserved a single simulated delivery. The reviewer was synthetic. No customers were contacted and no AI model ran.

**Next validation.** In isolation, check that expired consent stops the operation and a retry preserves one decision even when the provider does not acknowledge delivery.

[Architecture view](assets/architecture-en.svg) · [Implementation](automation_platform/engine.py) · [Console test](tests/test_demo_replay.py) · [Related screenshot](assets/local-test/01-pausa-y-aprobacion.png)

Each step is saved in a SQLite database on your computer. The approval is tied to the exact text that was reviewed, and is checked again just before sending.

[Architecture and trust boundaries](architecture/README.md) · [Design decisions](ARCHITECTURE-DECISIONS.md) · [Local flow](architecture/local-sales.mmd)

<details>
<summary><b>Technical details</b></summary>

- **Engine.** Python, with no external dependencies or network connections.
- **Workflow.** A JSON contract with configurable qualification intents and approval lifetime. The order of the steps is fixed.
- **Control.** Content hash, expiry, a reviewer different from the requester, and current consent.
- **Integrations.** None connected. [Status of each one](INTEGRATION-COMPATIBILITY.md)

| Folder | Contents |
| --- | --- |
| [automation_platform](automation_platform/) | Engine, workflow and reports |
| [config](config/) / [examples](examples/) | Configuration and a sample enquiry |
| [tests](tests/) | Tests for repetition, approval, expiry and consent |

</details>

<details>
<summary><b>Problem, decisions and deliverables</b></summary>

## The problem

You want to reply faster to people who ask about your services. Before connecting a CRM or sending automatic messages, someone has to decide:

- Who reviews the reply before it goes out?
- What happens if the same enquiry arrives twice?
- Can you write to someone who withdrew their consent?
- How do you know later who approved what?

Automating without these rules can end in duplicate messages or replies that nobody reviewed.

## What this demonstration delivers

It is a complete sales workflow that runs on your computer, with fictitious contacts and simulated sending. It helps you agree the rules before connecting real systems.

**It does not use artificial intelligence or AWS.** The project name describes where it could grow. Today the replies come from fixed templates.

| Question | What you can look at |
| --- | --- |
| Who approves? | A pause that waits for a second reviewer before sending |
| What if it arrives twice? | The same enquiry creates no second contact and no second message |
| What if something changes? | Sending is blocked if the text changes, the approval expires or consent is withdrawn |
| What is still waiting? | A summary of proposals, without names or email addresses |
| What is recorded? | An HTML and JSON report with the history |

![Local report with fictitious data](assets/sales-report.png)

<div align="center"><sub>The demonstration's report, with fictitious data.</sub></div>

</details>

## Try it

Run the workflow twice against the same SQLite database. Check the contact and delivery counts after the second run.

<details>
<summary><b>Run the local test step by step</b></summary>

Everything here runs on your computer. You need Git and Python 3.10 or later, with nothing else to install. No AWS account is needed and no message is sent.

**Windows (PowerShell)**

```powershell
git clone https://github.com/griffin-it-consulting/aws-ai-business-automation.git
cd aws-ai-business-automation
python -m automation_platform demo
python -m automation_platform demo
python -m automation_platform overview
```

**Linux (Bash)**

```bash
git clone https://github.com/griffin-it-consulting/aws-ai-business-automation.git
cd aws-ai-business-automation
python3 -m automation_platform demo
python3 -m automation_platform demo
python3 -m automation_platform overview
```

The demonstration runs twice on purpose: the result is still **one contact and one simulated message**. Open `.local/report.html` to see the report.

To see the pause, follow the [workflow guide](docs/WORKFLOWS.md). The process stops at `waiting_approval` until someone else approves, then continues where it left off.

[All commands](QUICKSTART.md) · [Guide for presenting it](commercial/DEMO-GUIDE.md)

</details>

## Scope

[Full validation record](VALIDATION.md) · Coverage, risks and open checks

<details>
<summary><b>Coverage, previous checks and limitations</b></summary>

**This is a demonstration with fictitious data.** The contacts, messages and reviewers are examples. They do not come from a client, and this repository reports no sales or achieved results.

**What was checked.** On 25 December 2026, GitHub Actions passed [21 Python tests, the demonstration and both installers](https://github.com/griffin-it-consulting/aws-ai-business-automation/actions/runs/51781879304), on Linux and Windows. The [security scan](https://github.com/griffin-it-consulting/aws-ai-business-automation/actions/runs/51781879286) found no secrets. The same checks run on every change.

**What it does not include**

- Artificial intelligence models, AWS infrastructure or Terraform code.
- A connection to a CRM, WhatsApp, email, a calendar or n8n.
- A web application, sign-in or separation between companies.

Each real integration needs its own development and testing.

**Other limits**

- Reviewer names are simulated. Anyone who can edit the database can bypass the controls.
- The automated scan looks for secrets and code errors. It is not a security audit.

**Costs and safety.** The demonstration creates no AWS or model charges. A connected version would have [provider costs](COST-ESTIMATION.md). Data is stored unencrypted and the detailed report includes contact data: use only fictitious data. It does not guarantee more sales or less work. [Security](SECURITY.md) · [Privacy](PRIVACY.md)

</details>

## Contact

Choose one incoming channel and specify which responses need human approval.

**[Request a review](https://griffin-it-consulting.github.io/?lang=en#contacto)** · [Email](mailto:emanuelgm1998@gmail.com)

[Proposed pilot](COMMERCIAL-BRIEF.md) · [What it covers](PRODUCT.md) · [Compare solutions](https://github.com/griffin-it-consulting/griffin-it-consulting/blob/main/SOLUTIONS.md) · [Version 0.2.0 (pre-release)](https://github.com/griffin-it-consulting/aws-ai-business-automation/releases/tag/v0.2.0-preview)

**License.** [Evaluation only](LICENSE.md). You may read the code and try it in order to evaluate it. Commercial use, production use and redistribution require a written agreement with the author. This is not an open source license.

Scope, price and support are agreed separately. This repository does not include a managed service or a service-level agreement (SLA). The project is independent and is not affiliated with or endorsed by AWS.

## Author

**Emanuel G.Michea** · [GitHub](https://github.com/griffin-it-consulting) · [LinkedIn](https://www.linkedin.com/in/emanuel-g-michea-b6b202449/) · [Griffin IT Consulting](https://griffin-it-consulting.github.io/?lang=en)

<p>
<a href="https://www.credly.com/badges/c7b45e88-75bf-41cf-9637-da95e00c4543"><img src="assets/aws-developer.png" alt="" height="30" align="middle">&nbsp; AWS Certified Developer – Associate</a><br>
<a href="https://www.credly.com/badges/896d0fff-96f8-4eb8-8428-bc3d9430b7ce"><img src="assets/security-plus.png" alt="" height="30" align="middle">&nbsp; CompTIA Security+ ce</a><br>
<a href="https://www.credly.com/badges/f972389d-ac86-4ac6-8838-763461348dc6"><img src="assets/amd-rocm-associate.png" alt="" height="30" align="middle">&nbsp; AMD ROCm Certified Associate</a>
</p>

<p>
<a href="https://www.credly.com/users/emanuel-gonzalez-michea/badges/credly"><img src="assets/credly.png" alt="Credly by Pearson" height="17" align="middle"></a>
</p>

---

<div align="center">

[06 · Intelligent FinOps](https://github.com/griffin-it-consulting/aws-intelligent-finops) &nbsp; → &nbsp; **07 / 07**

</div>
