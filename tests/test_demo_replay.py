"""Exercise the console example twice across processes and inspect the saved result."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


class DemoReplayTests(unittest.TestCase):
    def test_second_run_preserves_one_simulated_delivery(self):
        with tempfile.TemporaryDirectory() as folder:
            database = Path(folder) / "sales.db"
            command = [sys.executable, "-m", "automation_platform", "--database", str(database)]
            first_report = None
            for run in (1, 2):
                output = subprocess.check_output([*command, "demo"], cwd=ROOT, timeout=30)
                summary = json.loads(output)
                report = json.loads((database.parent / "report.json").read_text(encoding="utf-8"))
                self.assertEqual(summary["contacts"], 1)
                self.assertEqual(summary["simulated_deliveries"], 1)
                for table in ("contacts", "proposals", "deliveries", "followups"):
                    self.assertEqual(len(report[table]), 1, table)
                if first_report is None:
                    first_report = report
                else:
                    self.assertEqual(report["deliveries"], first_report["deliveries"])
                    self.assertEqual(report["proposals"], first_report["proposals"])
                print(f"Demo run {run}: contacts={summary['contacts']}, simulated_deliveries={summary['simulated_deliveries']}")
            overview = json.loads(subprocess.check_output([*command, "overview"], cwd=ROOT, timeout=30))
            self.assertEqual(overview["mode"], "local-simulation")
            self.assertEqual(overview["total_proposals"], 1)
            self.assertEqual(overview["counts"]["delivered"], 1)
