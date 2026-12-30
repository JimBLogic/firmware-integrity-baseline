"""Offline unit tests of the two-fictional-fixture comparison boundary."""
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import unittest

import compare as demo


def _digest(data):
    return hashlib.sha256(data).hexdigest()


class FixtureTests(unittest.TestCase):
    def setUp(self):
        self.earlier = demo._load_fixture("earlier.json")
        self.later = demo._load_fixture("later.json")

    def test_exact_statuses(self):
        report = demo.compare(self.earlier, self.later)
        self.assertEqual(report["schema"], "fib-synthetic-comparison-v1")
        self.assertEqual(report["kind"], "synthetic-only")
        self.assertEqual(report["counts"], {
            "equal": 1, "changed": 2, "unknown": 1, "incomparable": 3,
            "missing-earlier": 1, "missing-later": 1,
        })
        self.assertEqual(report["results"], [
            {"id": "fixture-algorithm", "status": "incomparable"},
            {"id": "fixture-changed", "status": "changed"},
            {"id": "fixture-equal", "status": "equal"},
            {"id": "fixture-method", "status": "incomparable"},
            {"id": "fixture-only-earlier", "status": "missing-later"},
            {"id": "fixture-only-later", "status": "missing-earlier"},
            {"id": "fixture-scope", "status": "incomparable"},
            {"id": "fixture-unknown", "status": "unknown"},
            {"id": "fixture-version-only", "status": "changed"},
        ])

    def test_unknown_both_is_not_equal(self):
        a, b = deepcopy(self.earlier), deepcopy(self.later)
        b["components"][2]["state"], b["components"][2]["digest"], b["components"][2]["version"] = "unknown", None, None
        self.assertEqual(demo.compare(a,b)["counts"]["unknown"], 1)

    def test_known_zero_digest_is_not_unknown(self):
        a, b = deepcopy(self.earlier), deepcopy(self.later)
        a["components"][0]["digest"] = b["components"][0]["digest"] = "0"*64
        self.assertEqual(demo.compare(a,b)["counts"]["equal"], 1)


    def test_same_digest_with_version_only_change_is_changed(self):
        left = next(r for r in self.earlier["components"] if r["id"] == "fixture-version-only")
        right = next(r for r in self.later["components"] if r["id"] == "fixture-version-only")
        self.assertEqual(left["digest"], right["digest"])
        self.assertNotEqual(left["version"], right["version"])
        report = demo.compare(self.earlier, self.later)
        self.assertIn({"id": "fixture-version-only", "status": "changed"}, report["results"])

    def test_different_subjects_are_entirely_incomparable(self):
        self.later["subject_id"] = "fixture-device-b"
        report = demo.compare(self.earlier,self.later)
        self.assertEqual(report["counts"]["incomparable"],9)
        self.assertEqual(sum(report["counts"].values()),9)
        self.assertTrue(all(row["status"]=="incomparable" for row in report["results"]))

    def test_fictional_versions_only(self):
        for bad in (None, "1.0.0", "fixture-v01.0.0", [], 4):
            with self.subTest(bad=bad):
                later = deepcopy(self.later)
                later["components"][0]["version"] = bad
                with self.assertRaises(demo.InvalidFixture):
                    demo.compare(self.earlier,later)
        unknown = self.earlier["components"][2]
        unknown["version"] = "fixture-v1.0.0"
        with self.assertRaises(demo.InvalidFixture):
            demo.compare(self.earlier,self.later)

    def test_invalid_fictional_subject_rejected(self):
        self.later["subject_id"] = "real-device"
        with self.assertRaises(demo.InvalidFixture):
            demo.compare(self.earlier,self.later)

    def test_compared_input_is_not_mutated(self):
        a, b = deepcopy(self.earlier), deepcopy(self.later)
        demo.compare(a,b)
        self.assertEqual(a,self.earlier)
        self.assertEqual(b,self.later)

    def test_duplicate_component_rejected(self):
        self.earlier["components"].append(deepcopy(self.earlier["components"][0]))
        with self.assertRaises(demo.InvalidFixture):
            demo.compare(self.earlier,self.later)

    def test_observation_duplicate_rejected(self):
        self.later["observation_id"] = self.earlier["observation_id"]
        with self.assertRaises(demo.InvalidFixture):
            demo.compare(self.earlier,self.later)

    def test_reversed_or_equal_utc_rejected(self):
        with self.assertRaises(demo.InvalidFixture):
            demo.compare(self.later,self.earlier)
        self.later["observed_at"] = self.earlier["observed_at"]
        with self.assertRaises(demo.InvalidFixture):
            demo.compare(self.earlier,self.later)

    def test_invalid_calendar_and_noncanonical_utc_rejected(self):
        for timestamp in ("2026-02-30T00:00:00Z","2026-01-02T10:00:00+00:00",
                          "2026-1-2T10:00:00Z","2026-01-02T10:00:00.0Z",None):
            with self.subTest(timestamp=timestamp):
                self.later["observed_at"] = timestamp
                with self.assertRaises(demo.InvalidFixture):
                    demo.compare(self.earlier,self.later)

    def test_schema_or_kind_rejected(self):
        for key in ("schema","kind"):
            with self.subTest(key=key):
                later = deepcopy(self.later)
                later[key] = "unsupported"
                with self.assertRaises(demo.InvalidFixture):
                    demo.compare(self.earlier,later)

    def test_extra_or_missing_fields_rejected(self):
        for case in ("extra","missing","extra-row","missing-row"):
            with self.subTest(case=case):
                later = deepcopy(self.later)
                if case == "extra": later["extra"] = "fiction"
                if case == "missing": del later["observed_at"]
                if case == "extra-row": later["components"][0]["extra"] = "fiction"
                if case == "missing-row": del later["components"][0]["digest"]
                with self.assertRaises(demo.InvalidFixture):
                    demo.compare(self.earlier,later)

    def test_unsupported_method_scope_algorithm_state_rejected(self):
        for field in ("method","scope","algorithm","state"):
            for bad in ("outside-allowlist", [], None, 4):
                with self.subTest(field=field,bad=bad):
                    later = deepcopy(self.later)
                    later["components"][0][field] = bad
                    with self.assertRaises(demo.InvalidFixture):
                        demo.compare(self.earlier,later)

    def test_invalid_known_or_unknown_digests_rejected(self):
        for bad in (None, "0"*63, "G"*64, "F"*64, 42):
            with self.subTest(bad=bad):
                later = deepcopy(self.later)
                later["components"][0]["digest"] = bad
                with self.assertRaises(demo.InvalidFixture):
                    demo.compare(self.earlier,later)
        self.later["components"][0]["state"] = "unknown"
        with self.assertRaises(demo.InvalidFixture):
            demo.compare(self.earlier,self.later)

    def test_nonfixture_ids_and_bad_component_list_rejected(self):
        for bad in ("unrelated", "fixture-../path", [], None):
            with self.subTest(bad=bad):
                later = deepcopy(self.later)
                later["components"][0]["id"] = bad
                with self.assertRaises(demo.InvalidFixture):
                    demo.compare(self.earlier,later)
        for bad in ([], {}, 0, None, [self.later["components"][0]]*65):
            with self.subTest(bad=bad):
                later = deepcopy(self.later)
                later["components"] = bad
                with self.assertRaises(demo.InvalidFixture):
                    demo.compare(self.earlier,later)

    def test_changed_bytes_fail_before_decode(self):
        fixed = (Path(demo.__file__).parent/"fixtures"/"earlier.json").read_bytes()
        with self.assertRaises(demo.InvalidFixture):
            demo.decode_fixture(fixed+b" ", demo.FIXTURE_DIGESTS["earlier.json"])

    def test_duplicate_json_keys_rejected_even_with_matching_hash(self):
        for data in (b'{"schema":"x","schema":"y"}', b'{"a":{"x":1,"x":2}}'):
            with self.subTest(data=data):
                with self.assertRaises(demo.InvalidFixture):
                    demo.decode_fixture(data,_digest(data))

    def test_malformed_bytes_rejected_even_with_matching_hash(self):
        for data in (b"{}",b"[",b"\xff",b'{"a":NaN}',b"x"*(demo.LIMIT_BYTES+1)):
            with self.subTest(size=len(data)):
                with self.assertRaises(demo.InvalidFixture):
                    demo.decode_fixture(data,_digest(data))

    def test_loader_refuses_other_names(self):
        with self.assertRaises(demo.InvalidFixture):
            demo._load_fixture("unexpected.json")

    def test_cli_exact_report_and_rejects_argument(self):
        script = str(Path(demo.__file__).absolute())
        p = subprocess.run([sys.executable,script],check=True,capture_output=True,text=True)
        self.assertEqual(p.stderr,"")
        expected = {
            "schema": "fib-synthetic-comparison-v1",
            "kind": "synthetic-only",
            "counts": {"equal":1,"changed":2,"unknown":1,"incomparable":3,
                       "missing-earlier":1,"missing-later":1},
            "fixture_sha256": {
                "earlier.json":"6d66bb0756c94f11a91dd4822bded457d24247f6d6abab9feb672326d8c8feea",
                "later.json":"1c934ff7b19fe594eb39e9494b9bb57a62b32d18deea4835496317aa39d80129"},
            "observations": {
                "earlier":{"observation_id":"fixture-observation-a","observed_at":"2026-01-01T10:00:00Z","subject_id":"fixture-device-a"},
                "later":{"observation_id":"fixture-observation-b","observed_at":"2026-01-02T10:00:00Z","subject_id":"fixture-device-a"}},
            "results":[
                {"id":"fixture-algorithm","status":"incomparable"},
                {"id":"fixture-changed","status":"changed"},
                {"id":"fixture-equal","status":"equal"},
                {"id":"fixture-method","status":"incomparable"},
                {"id":"fixture-only-earlier","status":"missing-later"},
                {"id":"fixture-only-later","status":"missing-earlier"},
                {"id":"fixture-scope","status":"incomparable"},
                {"id":"fixture-unknown","status":"unknown"},
                {"id":"fixture-version-only","status":"changed"}],
        }
        self.assertEqual(p.stdout,json.dumps(expected,indent=2,sort_keys=True)+"\n")
        denied = subprocess.run([sys.executable,script,"--anything"],capture_output=True,text=True)
        self.assertEqual(denied.returncode,2)
        self.assertEqual(denied.stdout,"")
        self.assertEqual(denied.stderr,"Only the bundled synthetic fixtures are supported; no arguments.\n")


if __name__ == "__main__":
    unittest.main()
