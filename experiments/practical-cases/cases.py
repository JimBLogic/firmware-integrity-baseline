"""Six fixed fictional FIB exercises. Not a device assessor or firmware verifier."""

from dataclasses import dataclass
import hashlib
import json
import sys


SCHEMA = "fib-practical-cases-v1"
SCOPES = ("fictional-physical-host", "fictional-guest")
METHODS = ("fictional-os-report",)
VALUES = ("fixture-v1.2.0", "fixture-v1.3.0", "fixture-v2.0.0")
STOP = "stop_and_seek_authorized_support"

# These are harmless text literals, not firmware files or vendor packages.
REFERENCE_BYTES = b"FIB fictional training reference A\n"
DIFFERENT_BYTES = b"FIB fictional training reference B\n"


@dataclass(frozen=True)
class _Observation:
    scope: str
    method: str
    value: str | None


def _validate_observation(entry):
    if (type(entry) is not _Observation
            or type(entry.scope) is not str or entry.scope not in SCOPES
            or type(entry.method) is not str or entry.method not in METHODS
            or (entry.value is not None
                and (type(entry.value) is not str or entry.value not in VALUES))):
        raise ValueError("Invalid fictional observation")


def _compare(first, second, *, unresolved_alert=False):
    """Classify a teaching example, never infer physical integrity."""
    _validate_observation(first)
    _validate_observation(second)
    if type(unresolved_alert) is not bool:
        raise ValueError("Invalid fictional alert")
    if (first.scope, first.method) != (second.scope, second.method):
        return "incomparable", STOP if unresolved_alert else "compare_same_scope"
    if first.value is None or second.value is None:
        return "unknown", STOP if unresolved_alert else "record_gap"
    if first.value == second.value:
        return "reported_agreement", STOP if unresolved_alert else "record_observation"
    if unresolved_alert:
        return "reported_difference_unresolved", STOP
    return "reported_difference", "review_authorized_change_and_vendor_reference"


def _digest_relation(reference, observed):
    """Classify a digest comparison, not authenticity."""
    if reference is None:
        return "reference_missing"
    return "training_digest_match" if reference == observed else "training_digest_mismatch"


def _compare_training_bytes():
    """Compute real SHA-256 values of two small, fixed, non-firmware literals."""
    expected = hashlib.sha256(REFERENCE_BYTES).hexdigest()
    observed = hashlib.sha256(DIFFERENT_BYTES).hexdigest()
    if _digest_relation(expected, observed) != "training_digest_mismatch":
        raise ValueError("The fixed mismatch exercise must contain distinct digests")
    return {"reference_sha256": expected, "observed_sha256": observed}


def _digest_contrasts(digests):
    """Contrast the primary mismatch with agreement and unavailable reference."""
    expected = digests["reference_sha256"]
    different = digests["observed_sha256"]
    same = hashlib.sha256(REFERENCE_BYTES).hexdigest()
    contrasts = (
        ("identical-training-bytes", expected, same, "record_digest_agreement_only"),
        ("different-training-bytes", expected, different, "do_not_install_review_reference"),
        ("missing-reference", None, different, "record_gap_seek_trusted_reference"),
    )
    return [
        {
            "example": name,
            "reference_sha256": reference,
            "observed_sha256": observed,
            "outcome": _digest_relation(reference, observed),
            "next_step": next_step,
        }
        for name, reference, observed, next_step in contrasts
    ]


def _observation(value, *, scope="fictional-physical-host"):
    return _Observation(scope, "fictional-os-report", value)


def _case(case_id, title, first, second, question, explanation, *, unresolved_alert=False):
    outcome, next_step = _compare(first, second, unresolved_alert=unresolved_alert)
    return {
        "id": case_id,
        "title": title,
        "observations": {
            "earlier": {"scope": first.scope, "method": first.method, "value": first.value},
            "later": {"scope": second.scope, "method": second.method, "value": second.value},
            "unresolved_alert": unresolved_alert,
        },
        "question": question,
        "outcome": outcome,
        "explanation": explanation,
        "next_step": next_step,
        "independent_firmware_verification": False,
    }


def _package_case():
    digests = _compare_training_bytes()
    return {
        "id": "CASE-05",
        "title": "The package digest differs",
        "observations": {
            "scope": "fictional-download-file",
            "method": "sha256-of-fixed-non-firmware-training-bytes",
            **digests,
        },
        "contrasts": _digest_contrasts(digests),
        "question": "Can this file be treated as the same bytes as the reference?",
        "outcome": "training_digest_mismatch",
        "explanation": (
            "The two fixed text literals produce different SHA-256 values. "
            "In a real review, a difference from an independently trusted reference "
            "is a stop condition, not proof of malicious intent. "
            "Matching digests are strong evidence consistent with byte agreement, not proof of authenticity. "
            "Without a trusted reference, "
            "a file digest has nothing authoritative to compare against. "
            "This exercise does not check a vendor signature or installed firmware."
        ),
        "next_step": "do_not_install_review_reference",
        "independent_firmware_verification": False,
    }


def report():
    """Return a fresh report of bundled fictional scenarios, with no external input."""
    cases = [
        _case(
            "CASE-01", "Two reports agree",
            _observation("fixture-v1.2.0"), _observation("fixture-v1.2.0"),
            "Does agreement from the same reporting method independently verify firmware?",
            "No. The comparable reported values agree, but a common source may be incomplete.",
        ),
        _case(
            "CASE-02", "The reported version changes",
            _observation("fixture-v1.2.0"), _observation("fixture-v1.3.0"),
            "Does a version difference establish compromise?",
            "No. Review the authorized maintenance record and exact vendor/model reference. "
            "The fictional reported version change alone proves neither legitimacy nor compromise.",
        ),
        _case(
            "CASE-03", "A later value is unavailable",
            _observation("fixture-v1.2.0"), _observation(None),
            "Should an absent field count as a clean result?",
            "No. The missing value is unknown, not zero, unchanged, secure, or insecure.",
        ),
        _case(
            "CASE-04", "Host and guest are different scopes",
            _observation("fixture-v1.2.0"),
            _observation("fixture-v1.2.0", scope="fictional-guest"),
            "Do identical text values establish a comparable physical-host baseline?",
            "No. A guest observation must not be substituted for an observation of the physical host.",
        ),
        _package_case(),
        _case(
            "CASE-06", "An unexplained difference with an unresolved alert",
            _observation("fixture-v1.2.0"), _observation("fixture-v2.0.0"),
            "Should an investigator change device settings to force the expected result?",
            "No. Preserve the observation and uncertainty; contact an authorized specialist "
            "from a trusted device. Do not ignore the alert or change firmware settings "
            "just to obtain a matching report.",
            unresolved_alert=True,
        ),
    ]
    return {
        "schema": SCHEMA,
        "kind": "synthetic-only",
        "case_count": len(cases),
        "collects_device_information": False,
        "device_changes_performed": False,
        "firmware_integrity": "NOT_VERIFIED",
        "comparison_scope": (
            "Fixed version examples use a common fictional subject/component label. "
            "Scope and method must still match. This is not a general device comparator."
        ),
        "cases": cases,
    }


def main():
    if len(sys.argv) != 1:
        print("Only the six fixed fictional cases are supported; no arguments.", file=sys.stderr)
        return 2
    try:
        result = report()
    except ValueError:
        print("Fixed fictional case validation failed.", file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
