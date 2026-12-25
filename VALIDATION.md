# Validation

Executed locally on Windows with Python 3.10 on 2026-12-10.

`python -m unittest discover -s tests -v` passed 10 tests. Covered replay across restart, concurrent delivery, event-content conflicts, contact deduplication, consent revocation, pending/denied approval, self-approval, expiration at approval and delivery, payload changes and invalid input.

The demo ran twice against the same database. Both runs reported one contact and one simulated delivery.

An initial SQL placeholder-count error was corrected before rerunning the suite successfully.

Terraform, cloud integrations, React, external identity and security scanners are pending implementation or validation. Linux-native installation is untested. Reviewer separation is simulated locally.

## Distribution acceptance

Two equivalent ZIP builds produced matching SHA-256 hashes. After extraction into a new temporary directory, every manifest entry matched, all ten tests passed, and the PowerShell installer succeeded twice. The HTML report was opened in Chrome and captured in assets/sales-report.png.

## Version 0.2.0 — 2026-12-11

All 18 tests passed on Windows/Python 3.10. Eight new workflow checks cover persistent approval resumption after restart, run/input binding, denial, altered payloads, configurable qualification, restricted actions, transaction rollback and configuration independence. The ten original 0.1.0 acceptance tests also passed after savepoint integration.

The 0.2.0 source ZIP was extracted into a fresh temporary directory. Every manifest entry matched. All 18 tests passed there. Clean and repeated Windows installation succeeded. The extracted CLI completed configure, validate, run, approval, resume and replay. Equivalent package builds matched SHA-256.

## Hosted checks — 2026-12-24

[GitHub Actions run](https://github.com/griffin-it-consulting/aws-ai-business-automation/actions/runs/51613913068) on Linux and Windows: 21 Python tests, the demo, the overview and source packaging passed.

## Not implemented

- AI models or agents, AWS infrastructure and any network connection.
- External CRM, WhatsApp, email, calendar and n8n adapters.
- Web application, API, sign-in and separation between customers. Reviewer names are simulated.
- General workflow branching, retry policies and YAML configuration.
- Security scanners in the automated checks.
