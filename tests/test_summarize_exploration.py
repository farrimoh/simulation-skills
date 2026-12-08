"""Behavior checks for the portable evidence helper (standard library only)."""

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


SCRIPT = Path(__file__).resolve().parents[1] / "skills/simulation-evidence-review/scripts/summarize_exploration.py"


class EvidenceSummaryTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)

    def write(self, name, content):
        target = self.root / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8")
        return target

    def run_cli(self, *args):
        return subprocess.run([sys.executable, str(SCRIPT), *map(str, args)], capture_output=True, text=True)

    def test_ranking_ignores_nonfinite_and_supports_both_directions(self):
        self.write("submitted.csv", "rate,score\n0,nan\n1,inf\n2,-inf\n3,\n4,bad\n5,0.12\n6,0.27\n")
        for direction, expected in [("min", "0.12"), ("max", "0.27")]:
            with self.subTest(direction=direction):
                result = self.run_cli(self.root, "--objective", "score", "--direction", direction)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertIn(f"best score ({direction}): {expected}", result.stdout)
                self.assertIn("missing/invalid/nonfinite: 5", result.stdout)

    def test_partial_and_missing_outcomes_are_not_successes(self):
        self.write("replicates.csv", "state,accepted\n FINISHED ,PASS\nrunning,pass\nfinished,\n,pass\nfinished,fail\n")
        result = self.run_cli(self.root, "--seeds-name", "replicates.csv", "--status-column", "state",
                              "--completed-value", "finished", "--success-column", "accepted", "--success-value", "pass")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("completed seeds: 3", result.stdout)
        self.assertIn("successful completed seeds (accepted): 1/3", result.stdout)
        self.assertIn("completed seeds missing success value: 1", result.stdout)
        self.assertIn("other or missing status: 2 (missing: 1)", result.stdout)

    def test_custom_names_nested_directories_and_direct_file_deduplication(self):
        parent = self.write("metrics.json", '{"loss": 3}')
        child = self.write("nested/metrics.json", '{"loss": 2}')
        result = self.run_cli(self.root, parent, child, "--summary-name", "metrics.json")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.count("## "), 2)
        self.assertIn("loss: 2", result.stdout)

    def test_missing_objective_has_no_winner(self):
        self.write("submitted.csv", "other\n2\n")
        result = self.run_cli(self.root, "--objective", "score", "--direction", "min")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("no winner selected", result.stdout)

    def test_direction_must_be_explicit(self):
        self.write("summary.json", "{}")
        result = self.run_cli(self.root, "--objective", "score")
        self.assertEqual(result.returncode, 2)
        self.assertIn("must be supplied together", result.stderr)

    def test_malformed_artifacts_fail_without_partial_report(self):
        for name, content in [("summary.json", "[]"), ("summary.json", "{bad"),
                              ("submitted.csv", "score,score\n1,2\n"),
                              ("submitted.csv", "score,rate\n1\n")]:
            with self.subTest(content=content):
                with tempfile.TemporaryDirectory() as directory:
                    target = Path(directory) / name
                    target.write_text(content, encoding="utf-8")
                    result = self.run_cli(directory)
                    self.assertEqual(result.returncode, 2)
                    self.assertEqual(result.stdout, "")
                    self.assertIn("error:", result.stderr)

    def test_missing_path_fails_even_with_valid_input(self):
        self.write("summary.json", "{}")
        result = self.run_cli(self.root, self.root / "absent")
        self.assertEqual(result.returncode, 2)
        self.assertIn("does not exist", result.stderr)

    def test_empty_directory_fails(self):
        result = self.run_cli(self.root)
        self.assertEqual(result.returncode, 2)
        self.assertIn("no exploration artifacts", result.stderr)


if __name__ == "__main__":
    unittest.main()
