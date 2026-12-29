import argparse
import html
import json
from pathlib import Path

from .engine import SalesEngine
from .workflows import DEFAULT, WorkflowEngine, load


def main():
    parser = argparse.ArgumentParser(description="Sales approval workflow (local demo)")
    parser.add_argument("--database", default=".local/sales.db")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("demo")
    commands.add_parser("report")
    commands.add_parser("overview", help="Print aggregate proposal counts without creating detailed reports")
    receive = commands.add_parser("receive")
    receive.add_argument("file")
    approve = commands.add_parser("approve")
    approve.add_argument("proposal")
    approve.add_argument("--reviewer", required=True)
    approve.add_argument("--deny", action="store_true")
    deliver = commands.add_parser("deliver")
    deliver.add_argument("proposal")
    configure = commands.add_parser("configure")
    configure.add_argument("--output", default="workflow.local.json")
    validate = commands.add_parser("validate")
    validate.add_argument("file")
    run = commands.add_parser("run")
    run.add_argument("file")
    run.add_argument("--workflow", default="config/sales-workflow.json")
    run.add_argument("--run-id", required=True)
    args = parser.parse_args()
    if args.command == "configure":
        try:
            with Path(args.output).open("x", encoding="utf-8") as stream:
                json.dump(DEFAULT, stream, indent=2)
        except OSError as error:
            parser.exit(2, str(error) + "\n")
        print(args.output)
        return
    if args.command == "validate":
        try:
            load(args.file)
        except (ValueError, OSError) as error:
            parser.exit(2, str(error) + "\n")
        print("Workflow valid")
        return
    engine = SalesEngine(args.database)
    try:
        if args.command == "overview":
            print(json.dumps(engine.overview(), indent=2))
            return
        if args.command == "run":
            with Path(args.file).open("rb") as stream:
                raw = stream.read(65537)
            if len(raw) > 65536:
                raise ValueError("Input exceeds 64 KiB")
            result = WorkflowEngine(engine).run(args.run_id, load(args.workflow), json.loads(raw))
            print(json.dumps(result))
            return
        if args.command == "demo":
            proposal = engine.receive({"id": "synthetic-demo-v1", "name": "Alex Example", "email": "alex@example.invalid", "consent": True, "intent": "demo"})
            state = next(p["status"] for p in engine.report()["proposals"] if p["id"] == proposal)
            if state == "pending":
                engine.decide(proposal, "synthetic-reviewer")
            engine.deliver(proposal)
        elif args.command == "receive":
            source = Path(args.file)
            if source.stat().st_size > 65536:
                raise ValueError("Input exceeds 64 KiB")
            print(engine.receive(json.loads(source.read_text(encoding="utf-8"))))
            return
        elif args.command == "approve":
            engine.decide(args.proposal, args.reviewer, approve=not args.deny)
        elif args.command == "deliver":
            engine.deliver(args.proposal)
        report = engine.report()
        destination = Path(args.database).parent
        (destination / "report.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
        cards = "".join(f'<section><strong>{len(report[key])}</strong><span>{html.escape(label)}</span></section>' for key, label in (
            ("contacts", "Contacts"), ("proposals", "Proposals"), ("deliveries", "Simulated deliveries"), ("followups", "Follow-ups")))
        rows = "".join(f'<tr><td>{html.escape(p["id"])}</td><td>{html.escape(p["status"])}</td><td>{html.escape(p["reviewer"] or "Pending")}</td></tr>' for p in report["proposals"])
        page = '''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Sales approval workflow (local demo)</title><style>body{font:16px system-ui;background:#f5f6f8;color:#172033;margin:0}header{background:#12182b;color:white;padding:32px}main{max-width:1100px;margin:auto;padding:24px}.cards{display:flex;gap:16px;flex-wrap:wrap}section{background:white;padding:24px;border:1px solid #dce1e8;border-radius:8px;min-width:150px}strong{display:block;font-size:36px;color:#82600e}table{border-collapse:collapse;width:100%;background:white}td,th{padding:14px;text-align:left;border-bottom:1px solid #ddd;overflow-wrap:anywhere}h1{margin:8px 0}small{color:#efbe54}</style><header><small>LOCAL DEMO</small><h1>Sales approval workflow</h1><p>Fictitious data · No AI, no AWS</p></header><main><h2>Execution overview</h2><div class="cards">''' + cards + '''</div><h2>Approval history</h2><table><thead><tr><th>Proposal</th><th>Status</th><th>Local reviewer</th></tr></thead><tbody>''' + rows + '''</tbody></table><p>Deliveries are simulated. Reviewer names represent local test actors. The JSON report contains the execution history.</p></main></html>'''
        (destination / "report.html").write_text(page, encoding="utf-8")
        print(json.dumps({"report": str(destination / "report.html"), "contacts": len(report["contacts"]), "simulated_deliveries": len(report["deliveries"])}))
    except (ValueError, OSError, json.JSONDecodeError) as error:
        parser.exit(2, str(error) + "\n")
    finally:
        engine.close()


if __name__ == "__main__":
    main()
