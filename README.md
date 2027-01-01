<img src="assets/banner.png" alt="Griffin IT Consulting™ · AWS SERIES 07 / 07 · Business Automation · Sales approval · Local Python demo · Emanuel G. Michea" width="100%">

# Sales approval workflow (local demo)

**English** · [Español](README.es.md) · [AWS portfolio](https://griffin-it-consulting.github.io/?lang=en#projects) · [![Checks](https://github.com/griffin-it-consulting/aws-ai-business-automation/actions/workflows/checks.yml/badge.svg?branch=main)](https://github.com/griffin-it-consulting/aws-ai-business-automation/actions/workflows/checks.yml)

> **It uses no artificial intelligence and no AWS.** The repository name comes from the original idea. What works today is a Python program on your computer, with fictitious contacts and simulated messages.

**The problem:** an automatic reply can go out twice, or go out without anyone reviewing it.<br>
**What I built:** a workflow that prepares the reply, waits for another person to approve it and records a single message.<br>
**With what:** Python without external dependencies, and SQLite.<br>
**What I got:** sending the same inquiry twice left one contact and one simulated message.<br>
**How far it goes:** there is no CRM, email, WhatsApp, web page or sign-in.

<a id="tested-locally"></a>

## The main test

[![Two runs of the same inquiry leave one contact and one simulated message](assets/evidence-1920/02-consulta-repetida.png)](assets/evidence-1920/02-consulta-repetida.png)

<details>
<summary>View all 4 screenshots · 1920 px</summary>

1. [Duplicate delivery prevention](assets/evidence-1920/02-consulta-repetida.png)
2. [Proposal tracking](assets/evidence-1920/04-informe.png)
3. [Sales workflow validation](assets/evidence-1920/03-pruebas.png)
4. [Pause for human review](assets/evidence-1920/01-pausa-y-aprobacion.png)

</details>

Run on December 26, 2026 on Windows. The 22 automated tests also run on Linux. [Record](VALIDATION.md) · [More screenshots](docs/DETAILS.md#tested-locally)

## Repeat it in a minute

With Git and Python 3.10 or later, and nothing else to install:

```bash
git clone https://github.com/griffin-it-consulting/aws-ai-business-automation.git
cd aws-ai-business-automation
python -m automation_platform demo
python -m automation_platform demo
python -m automation_platform overview
```

On some systems the command is `python3`. The report is saved in `.local/report.html`.

<a id="architecture"></a>

## How it works

![Synthetic leads pass through SQLite, consent and an independent review before simulated delivery. The AWS callback flow is conceptual.](assets/architecture-en.svg)

**Transaction scope.** SQLite records the simulated delivery and its audit entry in one transaction. Repeating the same inquiry produced one delivery. An external provider could accept a message just before the application loses the connection, leaving the outcome uncertain.

**Before connecting a provider.** The proposed AWS flow needs an authenticated approval callback. Use the proposal ID as an idempotency key and test a lost acknowledgement. A retry should resolve to the original delivery, with the provider's receipt linked to the [local audit record](automation_platform/engine.py).

[Open full size](assets/architecture-en.svg) · [Detailed views](architecture/diagrams/local-sales.svg) · [Implementation](automation_platform/engine.py) · [AWS Architecture Icons](https://aws.amazon.com/architecture/icons/)

## What I decided, and why

1. **An approval covers one exact text.** A fingerprint of the content is stored. If someone changes a word after approval, the message is blocked.
2. **The database prevents duplicates.** SQLite rejects the second insert. That is safer than checking first in code, because two processes can check at the same time.
3. **The conditions are checked again when sending.** Between approval and sending, the time limit can pass or consent can be withdrawn.

## Limits and next step

- Reviewer names are simulated. Anyone who can edit the database file can bypass the controls.
- Data is not encrypted: use fictitious data only.
- Sales and time savings were not measured.

The next useful step is to connect a test mailbox and check what happens if the provider does not confirm delivery. That case is not solved yet.

[Full detail](docs/DETAILS.md) · [Workflow guide](docs/WORKFLOWS.md) · [Decisions](ARCHITECTURE-DECISIONS.md) · [Privacy](PRIVACY.md)

[For evaluation only](LICENSE.md)

---

<a name="credentials"></a>
<p align="center"><strong>Emanuel G. Michea</strong> &nbsp;·&nbsp; Cloud Engineer</p>

<p align="center">
  <a href="https://www.credly.com/badges/c7b45e88-75bf-41cf-9637-da95e00c4543" title="AWS Certified Developer – Associate"><img src="assets/credentials/aws-developer-associate.png" width="46" align="middle" alt="AWS Certified Developer – Associate"></a>
  &nbsp;&nbsp;
  <a href="https://www.credly.com/badges/896d0fff-96f8-4eb8-8428-bc3d9430b7ce" title="CompTIA Security+ ce"><img src="assets/credentials/comptia-security-plus.png" width="51" align="middle" alt="CompTIA Security+ ce"></a>
  &nbsp;&nbsp;
  <a href="https://www.credly.com/badges/f972389d-ac86-4ac6-8838-763461348dc6" title="AMD ROCm Certified Associate"><img src="assets/credentials/amd-rocm-associate.png" width="44" align="middle" alt="AMD ROCm Certified Associate"></a>
</p>

<p align="center">
  <a href="https://www.linkedin.com/in/emanuel-g-michea-b6b202449/" title="LinkedIn"><img src="assets/credentials/linkedin.svg" width="20" align="absmiddle" alt="">&nbsp;LinkedIn</a>
  &nbsp;&nbsp;&nbsp;
  <a href="mailto:emanuelgm1998@gmail.com" title="Email"><img src="assets/credentials/email.svg" width="20" align="absmiddle" alt="">&nbsp;Email</a>
</p>
