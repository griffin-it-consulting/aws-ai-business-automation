# Validation

Executed locally on Windows with Python 3.10 on 2026-12-10.

`python -m unittest discover -s tests -v` passed 10 tests. Covered replay across restart, concurrent delivery, event-content conflicts, contact deduplication, consent revocation, pending/denied approval, self-approval, expiration at approval and delivery, payload changes and invalid input.

The demo ran twice against the same database. Both runs reported one contact and one simulated delivery.

An initial SQL placeholder-count error was corrected before rerunning the suite successfully.

Terraform, cloud integrations, React and external identity are pending implementation. Reviewer separation is simulated locally.

## Distribution acceptance

Two equivalent ZIP builds produced matching SHA-256 hashes. After extraction into a new temporary directory, every manifest entry matched, all ten tests passed, and the PowerShell installer succeeded twice. The HTML report was opened in Chrome and captured in assets/sales-report.png.

## Version 0.2.0 — 2026-12-11

All 18 tests passed on Windows/Python 3.10. Eight new workflow checks cover persistent approval resumption after restart, run/input binding, denial, altered payloads, configurable qualification, restricted actions, transaction rollback and configuration independence. The ten original 0.1.0 acceptance tests also passed after savepoint integration.

The 0.2.0 source ZIP was extracted into a fresh temporary directory. Every manifest entry matched. All 18 tests passed there. Clean and repeated Windows installation succeeded. The extracted CLI completed configure, validate, run, approval, resume and replay. Equivalent package builds matched SHA-256.

## Local run with screenshots — 2026-12-26

Commit `043333e` was cloned from GitHub and run on Windows with Python 3.10.11 and fictitious data. This is not evidence of AWS or artificial intelligence: this version uses neither. No real message was sent. [Screenshots](README.md#tested-locally)

| What was tested | Result |
| --- | --- |
| Before approval | The process stops in `waiting_approval` with no deliveries |
| After approval | It completes with one simulated delivery |
| The same request repeated | Still one contact and one simulated delivery |
| Automated tests | 21 passed |

## Hosted checks — 2026-12-25

- [Checks](https://github.com/griffin-it-consulting/aws-ai-business-automation/actions/runs/51781879304) on Linux and Windows: 21 Python tests, the demo, the overview and source packaging passed. `install.sh` and `install.ps1` each completed twice on a clean runner.
- [Security](https://github.com/griffin-it-consulting/aws-ai-business-automation/actions/runs/51781879286): Gitleaks, actionlint and Ruff reported no findings. The project has no external dependencies to audit.

## Hosted checks — 2026-12-24

[GitHub Actions run](https://github.com/griffin-it-consulting/aws-ai-business-automation/actions/runs/51613913068) on Linux and Windows: 21 Python tests, the demo, the overview and source packaging passed.

## Not implemented

- AI models or agents, AWS infrastructure and any network connection.
- External CRM, WhatsApp, email, calendar and n8n adapters.
- Web application, API, sign-in and separation between customers. Reviewer names are simulated.
- General workflow branching, retry policies and YAML configuration.
