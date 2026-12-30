# FIB · synthetic comparison lab

[Español](README.es.md) · [Project overview](../../README.md) · [Three-minute introduction](../../guides/intro.en.md)

**Fictional practice only.** This program compares two bundled, fixed fictional records. It does not collect device information, read installed firmware, verify manufacturer signatures, or assess your computer. It is not a malware detector or an integrity attestation.

## Start here

Firmware is built into a device. A reported value is not independent proof of what is physically installed. The exercise makes you think like an investigator: inspect the scope and provenance of evidence, compare only like with like, and preserve uncertainty.

```mermaid
flowchart TD
    A["Two fixed fictional records"] --> B{"Valid schema and chronology?"}
    B -- No --> X["Reject the fixture"]
    B -- Yes --> C{"Both observations present?"}
    C -- No --> M["Missing: no conclusion"]
    C -- Yes --> D{"Same subject, component, method and scope?"}
    D -- No --> N["Incomparable"]
    D -- Yes --> E{"Values known?"}
    E -- No --> U["Unknown"]
    E -- Yes --> F{"Recorded values agree?"}
    F -- Yes --> G["Equal: agreement only"]
    F -- No --> H["Changed: investigate context"]
```

## How to read the results

| Output | What it means | What it does not mean |
| --- | --- | --- |
| `equal` | Comparable reported version and digest agree | Firmware is authentic or clean |
| `changed` | A comparable reported value differs | Malware was detected |
| `unknown` | Evidence is not available or known | A zero value or proof of health |
| `incomparable` | Subject, component or evidence scope/method/algorithm is not comparable | A valid measured change |
| `missing-earlier` / `missing-later` | A component record is missing from one snapshot | Hardware definitely appeared/disappeared |
| Rejected input | Schema, provenance, chronology or fixture integrity invalid | A diagnosis of the device |

A SHA-256 digest fingerprints bytes; equal digests are evidence that recorded values agree, not a proof of an authentic source. The program checks the bundle's expected byte digests to reject accidentally modified fixtures. It does not verify installed firmware bytes, a signature, an independent measurement or a root of trust.

## Run locally

You only need Python 3.12 from [python.org](https://www.python.org/downloads/). No pip packages, administrative privileges, device scans or network calls are needed during the demo. From the repository root, use one of these alternatives.

Linux/macOS or WSL2:

```sh
python3 --version
python3 -B experiments/synthetic-comparison/compare.py
python3 -B -m unittest discover -s experiments/synthetic-comparison -p "test_*.py" -v
```

Windows PowerShell (Python launcher installed):

```powershell
py -3.12 --version
py -3.12 -B experiments/synthetic-comparison/compare.py
py -3.12 -B -m unittest discover -s experiments/synthetic-comparison -p "test_*.py" -v
```

The CLI accepts no custom paths or arguments. This is a fixed-fixture interface, not a security sandbox; the Python functions can be called with in-memory synthetic-schema data. The bundled records are [earlier](fixtures/earlier.json) and [later](fixtures/later.json). Inspect the [comparison code](compare.py) and [unit tests](test_compare.py). A failure must be investigated, not silently turned into a successful diagnosis.

## Verified result · 30 December 2026

Linux x86_64, Python 3.12.16; exact candidate [9415314](https://github.com/JimBLogic/firmware-integrity-baseline/tree/9415314666b1b64c486f9c4db1f58526444a816c/experiments/synthetic-comparison). **22/22 unit tests passed**, including the exact CLI report and argument refusal. The direct CLI returned the nine fictional records below:

| Result | Count |
| --- | ---: |
| equal | 1 |
| changed | 2 (one version-only with unchanged digest) |
| unknown | 1 |
| incomparable | 3 |
| missing-earlier | 1 |
| missing-later | 1 |

A separate test makes all nine records incomparable when fictional subjects differ. Invalid timestamps, duplicate records/JSON keys, malformed values and altered fixture bytes are rejected. The result is not nine physical measurements or a malware verdict.

Exact SHA-256 of bundled inputs:
- Earlier: `6d66bb0756c94f11a91dd4822bded457d24247f6d6abab9feb672326d8c8feea`
- Later: `1c934ff7b19fe594eb39e9494b9bb57a62b32d18deea4835496317aa39d80129`

## Three questions

1. Could two reports agree but rely on the same incomplete source? Yes. Agreement is not independent verification.
2. Does a difference prove malware? No. A legitimate change, mistaken reference, or differing evidence method may explain it.
3. If a value cannot be read, should it be considered clean? No. Preserve the unknown state.

For each case, record: observation, provenance, why it is comparable (or not), expected versus observed result, uncertainty and next safe step. Never upload real device identifiers, private paths, raw logs or screenshots.

## Limits

This public experiment does not reproduce the private research candidate's reported test counts. Physical checks Q01–Q10 on the owner's Windows 11 / Debian / Raspberry Pi remain pending. No flashing, repair, privileged collection or device changes. It does not implement NIST SP 800-193; see [NIST's platform firmware resiliency guidelines](https://csrc.nist.gov/pubs/sp/800/193/final) for the broader protection, detection and recovery context, and [Python hashlib](https://docs.python.org/3.12/library/hashlib.html) for the digest primitive.
