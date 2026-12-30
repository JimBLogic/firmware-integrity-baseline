"""Compare only the two repository-owned fictitious observations (no collector)."""
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import re
import sys

SCHEMA = "fib-synthetic-observation-v1"
REPORT_SCHEMA = "fib-synthetic-comparison-v1"
KIND = "synthetic-only"
ID_PATTERN = re.compile(r"fixture-[a-z][a-z0-9-]{0,40}")
VERSION_PATTERN = re.compile(r"fixture-v[1-9]\d{0,3}\.\d{1,4}\.\d{1,4}")
TIME_PATTERN = re.compile(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z")
ALGORITHMS = {"sha256": 64, "sha512": 128}
METHODS = {"synthetic-record-a", "synthetic-record-b"}
SCOPES = {"synthetic-scope-a", "synthetic-scope-b"}
STATUSES = ("equal", "changed", "unknown", "incomparable",
            "missing-earlier", "missing-later")
LIMIT_BYTES = 16_384
FIXTURE_DIGESTS = {
    "earlier.json": "6d66bb0756c94f11a91dd4822bded457d24247f6d6abab9feb672326d8c8feea",
    "later.json": "1c934ff7b19fe594eb39e9494b9bb57a62b32d18deea4835496317aa39d80129",
}


class InvalidFixture(ValueError):
    """Input is not a valid synthetic observation."""


def _require(condition, explanation):
    if not condition:
        raise InvalidFixture(explanation)


def _exact_keys(value, keys):
    return type(value) is dict and set(value) == keys


def _ident(value):
    return type(value) is str and ID_PATTERN.fullmatch(value) is not None


def _timestamp(value):
    _require(type(value) is str and TIME_PATTERN.fullmatch(value) is not None,
             "expected UTC timestamp")
    try:
        return datetime.strptime(value, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
    except ValueError as exc:
        raise InvalidFixture("invalid calendar timestamp") from exc


def _unique_pairs(pairs):
    result = {}
    for key, value in pairs:
        _require(key not in result, "duplicate JSON key")
        result[key] = value
    return result


def _no_constant(_value):
    raise InvalidFixture("non-finite JSON constant")


def validate_observation(value):
    """Validate an in-memory synthetic observation; returns validated timestamp."""
    _require(_exact_keys(value, {"schema", "kind", "observation_id",
                                "observed_at", "subject_id", "components"}), "invalid observation fields")
    _require(value["schema"] == SCHEMA and value["kind"] == KIND,
             "unsupported synthetic schema or kind")
    _require(_ident(value["observation_id"]), "invalid fixture observation ID")
    _require(_ident(value["subject_id"]), "invalid fixture subject ID")
    timestamp = _timestamp(value["observed_at"])
    rows = value["components"]
    _require(type(rows) is list and 0 < len(rows) <= 64, "invalid component list")
    seen = set()
    for row in rows:
        _require(_exact_keys(row, {"id", "method", "scope", "algorithm", "state", "digest", "version"}),
                 "invalid component fields")
        row_id = row["id"]
        _require(_ident(row_id), "invalid fixture component ID")
        _require(row_id not in seen, "duplicate component ID")
        seen.add(row_id)
        for key, choices in (("method", METHODS), ("scope", SCOPES),
                             ("algorithm", ALGORITHMS), ("state", ("known", "unknown"))):
            _require(type(row[key]) is str and row[key] in choices, "invalid " + key)
        digest = row["digest"]
        version = row["version"]
        if row["state"] == "unknown":
            _require(digest is None and version is None, "unknown state must have null digest and version")
        else:
            _require(type(version) is str and VERSION_PATTERN.fullmatch(version) is not None,
                     "invalid fictional version")
            width = ALGORITHMS[row["algorithm"]]
            _require(type(digest) is str and re.fullmatch(r"[0-9a-f]{%d}" % width, digest)
                     is not None, "invalid fictional digest")
    return timestamp


def decode_fixture(data, expected_sha256):
    """Verify exact fixture bytes, then decode with strict schema validation."""
    _require(type(data) is bytes and 0 < len(data) <= LIMIT_BYTES, "invalid fixture size")
    _require(type(expected_sha256) is str and
             re.fullmatch(r"[0-9a-f]{64}", expected_sha256) is not None,
             "invalid reference digest")
    _require(hashlib.sha256(data).hexdigest() == expected_sha256, "fixture digest mismatch")
    try:
        value = json.loads(data.decode("utf-8"), object_pairs_hook=_unique_pairs,
                           parse_constant=_no_constant)
    except (UnicodeDecodeError, json.JSONDecodeError, RecursionError) as exc:
        raise InvalidFixture("invalid fixture JSON") from exc
    validate_observation(value)
    return value


def compare(earlier, later):
    """Compare validated fictitious observations, not any device or firmware."""
    first = validate_observation(earlier)
    second = validate_observation(later)
    _require(second > first, "observations must be in strictly increasing UTC order")
    _require(earlier["observation_id"] != later["observation_id"],
             "duplicate observation ID")
    a = {row["id"]: row for row in earlier["components"]}
    b = {row["id"]: row for row in later["components"]}
    results = []
    counts = dict.fromkeys(STATUSES, 0)
    for row_id in sorted(a.keys() | b.keys()):
        if earlier["subject_id"] != later["subject_id"]:
            status = "incomparable"
        elif row_id not in a:
            status = "missing-earlier"
        elif row_id not in b:
            status = "missing-later"
        else:
            left, right = a[row_id], b[row_id]
            if any(left[k] != right[k] for k in ("method", "scope", "algorithm")):
                status = "incomparable"
            elif left["state"] == "unknown" or right["state"] == "unknown":
                status = "unknown"
            else:
                status = ("equal" if left["digest"] == right["digest"] and
                          left["version"] == right["version"] else "changed")
        counts[status] += 1
        results.append({"id": row_id, "status": status})
    return {
        "schema": REPORT_SCHEMA,
        "kind": KIND,
        "observations": {
            "earlier": {k: earlier[k] for k in ("observation_id", "observed_at", "subject_id")},
            "later": {k: later[k] for k in ("observation_id", "observed_at", "subject_id")},
        },
        "counts": counts,
        "results": results,
    }


def _load_fixture(name):
    """Only these exact fixture names are admitted; no path supplied by callers."""
    _require(name in FIXTURE_DIGESTS, "unsupported fixed fixture")
    directory = Path(__file__).absolute().parent / "fixtures"
    path = directory / name
    _require(not directory.is_symlink() and not path.is_symlink() and path.is_file(),
             "fixed fixture unavailable or not a regular file")
    with path.open("rb") as file:
        data = file.read(LIMIT_BYTES + 1)
    return decode_fixture(data, FIXTURE_DIGESTS[name])


def main():
    if len(sys.argv) != 1:
        print("Only the bundled synthetic fixtures are supported; no arguments.", file=sys.stderr)
        return 2
    try:
        report = compare(_load_fixture("earlier.json"), _load_fixture("later.json"))
    except (InvalidFixture, OSError):
        print("Fixed synthetic fixture validation failed.", file=sys.stderr)
        return 2
    # These are hashes of the verified JSON file bytes, not of actual firmware.
    report["fixture_sha256"] = FIXTURE_DIGESTS
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
