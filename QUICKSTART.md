# Quick start

Use Python 3.10 or later from the extracted repository root.

```bash
python -m automation_platform demo
python -m unittest discover -s tests -v
python scripts/package.py
```

Open `.local/report.html` in a browser. The command completes without starting a server. The JSON report is `.local/report.json`. Repeat the demo to verify replay handling.

Windows installation uses `powershell -File scripts/install.ps1`. Bash uses `bash scripts/install.sh`. Both create a workspace-local virtual environment. GitHub Actions tests both installers on every change.

## Supplied synthetic input

Create a JSON object with exactly `id`, `email`, `name`, `consent` (boolean), and `intent`. Use a new event identifier for new content. Intent values `quote`, `purchase` and `demo` qualify the lead. Other values require human review.

```bash
python -m automation_platform receive example.json
python -m automation_platform approve PROPOSAL_ID --reviewer local-reviewer
python -m automation_platform deliver PROPOSAL_ID
python -m automation_platform report
```

Use `approve --deny` for rejection. Local reviewer names are test actors. Delivery appends a local simulation record. The global `--database PATH` option selects a separate local workspace.

## Configurable workflows

See [the workflow guide](docs/WORKFLOWS.md) for configure, validate, run and approval resumption.
