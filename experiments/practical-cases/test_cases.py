"""Regression tests for the six fixed fictional educational cases."""

from contextlib import redirect_stderr, redirect_stdout
import io
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

import cases


EXPECTED_CANONICAL_SHA256 = "4519873052617550d7e1759278a46dd118166ab41b3beef6abb504ae45068ae2"

EXPECTED = {
    "CASE-01": ("reported_agreement", "record_observation"),
    "CASE-02": ("reported_difference", "review_authorized_change_and_vendor_reference"),
    "CASE-03": ("unknown", "record_gap"),
    "CASE-04": ("incomparable", "compare_same_scope"),
    "CASE-05": ("training_digest_mismatch", "do_not_install_review_reference"),
    "CASE-06": ("reported_difference_unresolved", "stop_and_seek_authorized_support"),
}


class PracticalCasesTests(unittest.TestCase):
    def setUp(self):
        self.baseline = cases._observation("fixture-v1.2.0")
        self.changed = cases._observation("fixture-v1.3.0")

    def test_exact_case_decisions(self):
        actual = cases.report()
        found = {row["id"]: (row["outcome"], row["next_step"]) for row in actual["cases"]}
        self.assertEqual(found, EXPECTED)
        self.assertEqual(actual["case_count"], 6)
        self.assertEqual([row["id"] for row in actual["cases"]], sorted(EXPECTED))

    def test_explicit_report_boundary(self):
        actual = cases.report()
        self.assertEqual(actual["schema"], "fib-practical-cases-v1")
        self.assertEqual(actual["kind"], "synthetic-only")
        self.assertEqual(actual["firmware_integrity"], "NOT_VERIFIED")
        self.assertIs(actual["collects_device_information"], False)
        self.assertIs(actual["device_changes_performed"], False)
        for row in actual["cases"]:
            with self.subTest(case=row["id"]):
                self.assertIs(row["independent_firmware_verification"], False)
                self.assertTrue(row["question"])
                self.assertTrue(row["explanation"])

    def test_report_is_fresh_and_deterministic(self):
        first = cases.report()
        second = cases.report()
        self.assertEqual(first, second)
        first["cases"][0]["outcome"] = "modified-by-unit-test"
        self.assertEqual(cases.report(), second)

    def test_equal_observations(self):
        self.assertEqual(cases._compare(self.baseline, self.baseline),
                         EXPECTED["CASE-01"])

    def test_version_change_does_not_diagnose_firmware(self):
        self.assertEqual(cases._compare(self.baseline, self.changed),
                         EXPECTED["CASE-02"])

    def test_missing_earlier_later_and_both_preserve_unknown(self):
        unavailable = cases._observation(None)
        for first, second in [(unavailable, self.baseline),
                              (self.baseline, unavailable),
                              (unavailable, unavailable)]:
            with self.subTest(first=first, second=second):
                self.assertEqual(cases._compare(first, second), EXPECTED["CASE-03"])

    def test_guest_observation_not_comparable_even_with_equal_value(self):
        guest = cases._observation(self.baseline.value, scope="fictional-guest")
        self.assertEqual(cases._compare(self.baseline, guest), EXPECTED["CASE-04"])

    def test_different_scope_precedes_missing_or_changed_values(self):
        for value in (None, self.changed.value):
            guest = cases._observation(value, scope="fictional-guest")
            with self.subTest(value=value):
                self.assertEqual(cases._compare(self.baseline, guest), EXPECTED["CASE-04"])

    def test_unresolved_alert_always_requires_escalation(self):
        variants = (
            (self.baseline, "reported_agreement"),
            (self.changed, "reported_difference_unresolved"),
            (cases._observation(None), "unknown"),
            (cases._observation(self.baseline.value, scope="fictional-guest"), "incomparable"),
        )
        for other, expected_outcome in variants:
            with self.subTest(other=other):
                outcome, next_step = cases._compare(self.baseline, other, unresolved_alert=True)
                self.assertEqual(next_step, EXPECTED["CASE-06"][1])
                self.assertEqual(outcome, expected_outcome)

    def test_invalid_fictional_observations_are_rejected(self):
        invalid = (
            None, {}, 0, False,
            cases._Observation("host", self.baseline.method, self.baseline.value),
            cases._Observation([], self.baseline.method, self.baseline.value),
            cases._Observation(self.baseline.scope, "other", self.baseline.value),
            cases._Observation(self.baseline.scope, [], self.baseline.value),
            cases._Observation(self.baseline.scope, self.baseline.method, "2.0"),
            cases._Observation(self.baseline.scope, self.baseline.method, []),
            cases._Observation(self.baseline.scope, self.baseline.method, 0),
        )
        for entry in invalid:
            with self.subTest(entry=entry):
                for first, second in [(entry, self.baseline), (self.baseline, entry)]:
                    with self.assertRaises(ValueError):
                        cases._compare(first, second)

    def test_invalid_alert_flags_are_rejected(self):
        for flag in (1, 0, None, "true", [], {}):
            with self.subTest(flag=flag), self.assertRaises(ValueError):
                cases._compare(self.baseline, self.changed, unresolved_alert=flag)

    def test_exact_training_digests(self):
        # Independent reference digests for the two fixed text literals.
        self.assertEqual(cases._compare_training_bytes(), {
            "reference_sha256": "c4c87e7872657bbe3d607acc85d53327c2a0e924e13558669a25d0ea8b9e7ae1",
            "observed_sha256": "601eb37cdb0dbf809881e498274c11e57d509a002fb873ea75951ff7ae7a8b0f",
        })
        package = cases.report()["cases"][4]
        self.assertEqual(package["observations"]["method"],
                         "sha256-of-fixed-non-firmware-training-bytes")
        self.assertNotEqual(package["observations"]["reference_sha256"],
                            package["observations"]["observed_sha256"])

    def test_digest_contrasts(self):
        contrasts = cases.report()["cases"][4]["contrasts"]
        self.assertEqual([(row["outcome"], row["next_step"]) for row in contrasts], [
            ("training_digest_match", "record_digest_agreement_only"),
            ("training_digest_mismatch", "do_not_install_review_reference"),
            ("reference_missing", "record_gap_seek_trusted_reference"),
        ])
        self.assertEqual(contrasts[0]["reference_sha256"], contrasts[0]["observed_sha256"])
        self.assertNotEqual(contrasts[1]["reference_sha256"], contrasts[1]["observed_sha256"])
        self.assertIsNone(contrasts[2]["reference_sha256"])
        self.assertEqual(contrasts[2]["observed_sha256"], contrasts[1]["observed_sha256"])

    def test_invalid_mismatch_example_fails_closed(self):
        with patch.object(cases, "DIFFERENT_BYTES", cases.REFERENCE_BYTES):
            with self.assertRaises(ValueError):
                cases.report()
            stdout, stderr = io.StringIO(), io.StringIO()
            with patch.object(sys, "argv", ["cases.py"]):
                with redirect_stdout(stdout), redirect_stderr(stderr):
                    self.assertEqual(cases.main(), 2)
            self.assertEqual(stdout.getvalue(), "")
            self.assertIn("validation failed", stderr.getvalue())


class CliTests(unittest.TestCase):
    CLI = Path(__file__).absolute().with_name("cases.py")

    def run_cli(self, *args, cwd=None):
        return subprocess.run(
            [sys.executable, "-B", str(self.CLI), *args],
            cwd=cwd,
            text=True,
            encoding="utf-8",
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            timeout=15,
            check=False,
        )

    def test_cli_matches_report(self):
        execution = self.run_cli()
        self.assertEqual(execution.returncode, 0, execution.stderr)
        self.assertEqual(execution.stderr, "")
        decoded = json.loads(execution.stdout)
        self.assertEqual(decoded, cases.report())
        canonical = json.dumps(decoded, sort_keys=True, separators=(",", ":"), ensure_ascii=True)
        self.assertEqual(hashlib.sha256(canonical.encode("ascii")).hexdigest(),
                         EXPECTED_CANONICAL_SHA256)

    def test_main_performs_no_audited_data_access_after_import(self):
        # Preload code/imports. The exercised main must not open files, enumerate
        # directories, start processes or access sockets. Standard interpreter
        # initialization and module loading occur before installing the hook.
        guard = r"""
import sys
sys.path.insert(0, sys.argv[1])
import cases
def reject(event, args):
    if (event == "open" or event.startswith("socket.")
            or event.startswith("subprocess.") or event == "os.system"
            or event in {"os.listdir", "os.scandir", "os.remove", "os.rename",
                         "os.mkdir", "os.rmdir", "os.chmod", "os.chdir"}):
        raise RuntimeError("Unexpected audited access: " + event)
sys.addaudithook(reject)
try:
    open("unused-guard-check", "rb")
except RuntimeError as error:
    assert str(error) == "Unexpected audited access: open"
else:
    raise RuntimeError("Audit guard did not trigger")
sys.argv = ["cases.py"]
raise SystemExit(cases.main())
"""
        with tempfile.TemporaryDirectory() as directory:
            execution = subprocess.run(
                [sys.executable, "-B", "-c", guard, str(self.CLI.parent)],
                cwd=directory, text=True, encoding="utf-8", stdout=subprocess.PIPE,
                stderr=subprocess.PIPE, timeout=15, check=False,
            )
            self.assertEqual(execution.returncode, 0, execution.stderr)
            self.assertEqual(json.loads(execution.stdout), cases.report())
            self.assertEqual(execution.stderr, "")
            self.assertEqual(list(Path(directory).iterdir()), [])

    def test_cli_deterministic_from_empty_directory_no_files_created(self):
        baseline = self.run_cli()
        self.assertEqual(baseline.returncode, 0)
        with tempfile.TemporaryDirectory() as directory:
            execution = self.run_cli(cwd=directory)
            self.assertEqual(execution.returncode, 0, execution.stderr)
            self.assertEqual(execution.stdout, baseline.stdout)
            self.assertEqual(execution.stderr, "")
            self.assertEqual(list(Path(directory).iterdir()), [])

    def test_cli_rejects_all_arguments_without_a_report(self):
        for argument in ("--help", "--input", "arbitrary.json", "--native", ""):
            with self.subTest(argument=argument):
                execution = self.run_cli(argument)
                self.assertEqual(execution.returncode, 2)
                self.assertEqual(execution.stdout, "")
                self.assertIn("no arguments", execution.stderr)


if __name__ == "__main__":
    unittest.main()
