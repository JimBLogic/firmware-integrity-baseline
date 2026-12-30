# FIB · Run six fictional practical cases

[Español](README.es.md) · [Project home](../../README.md) · [Human practice guide](../../guides/practical-cases.en.md)

**Offline exercise, not a device check.** In 5–10 minutes, compare fictional observations and decide what to record, investigate or escalate. Start with the human guide's `LESSON-01`–`LESSON-06` if you prefer to work without Python: those are separate exercises, not the automated `CASE-01`–`CASE-06` below.

This program accepts no arguments. All observations, alerts and digest inputs are fixed in the reviewed [source code](cases.py). It obtains no device inventory, reads no firmware, installs nothing, contacts no network service and changes no security setting. It never outputs a physical-device integrity verdict. The fixed version examples assume a common fictional subject/component label; equal scope and method are still required. This is not a general comparator for arbitrary devices.

## 1. Check prerequisites first

Use Python **3.12** and a local copy of this repository, obtained from its [official project page](https://github.com/JimBLogic/firmware-integrity-baseline). From the repository root, confirm the runner file exists and the interpreter reports version 3.12 before continuing.

First-time setup: on GitHub use **Code → Download ZIP**, extract the archive to a local folder, then open the folder containing `README.md` and `experiments/`. Open PowerShell (Windows) or Terminal (Linux) in that folder. No administrator mode is needed for this lab. The first Windows check must display `True`; Linux must display `Runner found`. In both cases the interpreter must report `Python 3.12.x`. If the file check or version fails, stop and fix the location or prerequisite using the guidance below.

**Windows PowerShell** (with the Python launcher):

```powershell
Test-Path .\experiments\practical-cases\cases.py
py -3.12 --version
```

If `py` is unavailable, check `python --version`; use `python` instead of `py -3.12` in the commands below only if it reports Python 3.12. If neither works, install Python from [python.org/downloads](https://www.python.org/downloads/) and reopen your terminal. Do not ignore a missing runner file or a failed prerequisite.

**Debian/Linux, Raspberry Pi OS or WSL2**:

```sh
test -f experiments/practical-cases/cases.py && echo "Runner found"
python3 --version
```

If Python 3.12 is not available, use an appropriate supported distribution or a trusted Python 3.12 environment. Do not replace the operating system's own interpreter just for this exercise. Python 3.12 is the tested runtime, not a claim that every OS image has that version installed.

No pip packages or administrative privileges are needed. Acquiring Python/the repository may require connectivity; the exercise itself is offline.

## 2. Run the fixed lab

Optional one-step launcher (checks the Python 3.12 prerequisite, runs the lab's own unit tests, then emits the same fixed JSON; no installation, arguments or device inspection). Run from the repository root or use its full path. The Windows launcher requires an already installed `py` launcher.

- Windows PowerShell: `& .\experiments\practical-cases\Run-PracticalCases.cmd` ([launcher](Run-PracticalCases.cmd)).
- Debian/Linux/WSL2: `sh experiments/practical-cases/run-practical-cases.sh` ([launcher](run-practical-cases.sh)).

If a prerequisite or test fails, the launcher stops without a report. Diagnostics may be printed to stderr; JSON is stdout only.

Use only the command matching your working interpreter.

Windows PowerShell:

```powershell
py -3.12 -B experiments/practical-cases/cases.py
py -3.12 -B -m unittest discover -s experiments/practical-cases -p "test_*.py" -v
```

Linux / Raspberry Pi OS / WSL2:

```sh
python3 -B experiments/practical-cases/cases.py
python3 -B -m unittest discover -s experiments/practical-cases -p "test_*.py" -v
```

The first command returns English JSON with six `cases`; the second tests the fixed exercise and its command line. The `-B` option prevents writing Python bytecode cache files. Do not add a real file path or other input: a nonzero exit means stop and investigate the exercise's prerequisites or source, not a real-device finding.

## 3. Interpret the report

Before reading the answer, try each case's `question`. The `outcome` names the observation, and `next_step` is a teaching recommendation, not an automatically executed action.

| Case · fictional evidence | Expected outcome | What an analyst should do |
| --- | --- | --- |
| CASE-01 · same reported version/method | `reported_agreement` | Record agreement; do not claim independent verification. |
| CASE-02 · changed reported version | `reported_difference` | Review authorized maintenance and the exact vendor/model reference. |
| CASE-03 · later value unavailable | `unknown` | Record the gap; neither zero nor clean. |
| CASE-04 · host versus guest | `incomparable` | Compare the same scope, not matching text alone. |
| CASE-05 · different training digests | `training_digest_mismatch` | Do not install; review the trusted reference. |
| CASE-06 · changed report plus unresolved alert | `reported_difference_unresolved` | Stop and seek authorized support from a trusted device. |

CASE-05 additionally contrasts three examples without increasing the six-case count:

- `training_digest_match`: the two fixed text literals in this comparison are known to be identical and their SHA-256 digests match. Record digest agreement only; that is not proof of authenticity.
- `training_digest_mismatch`: two deliberately different text literals produce different digests. This is a stop condition if reviewing a real download against an independently trusted reference, not a malware verdict.
- `reference_missing`: without a trusted reference, there is nothing authoritative against which to compare the observed digest.

These are SHA-256 calculations of harmless text literals, not downloaded or installed firmware. A matching digest is strong evidence consistent with byte agreement, not mathematical proof of identity, a signature, or an authenticity claim.

The report must always say `kind: synthetic-only`, `firmware_integrity: NOT_VERIFIED`, `collects_device_information: false` and `device_changes_performed: false`. Every case must say `independent_firmware_verification: false`.

## 4. Check the exercise's evidence

Locally verified on Linux x86_64 with Python 3.12.16: **18/18** [regression tests](test_cases.py) passed. Coverage includes:

- All six decisions, unknown and incomparable states, escalation precedence, and three digest contrasts.
- Exact digests of the fixed text literals and validation failure for an invalid mismatch example.
- Deterministic CLI output from a separate empty directory, no files created there, argument rejection with exit code 2 and no JSON, and a guarded subprocess that rejects audited file opens, directory listing, socket access, process spawning and selected mutations during `main` after imports.
- Exact canonical structured JSON SHA-256 (sorted keys, compact separators, ASCII encoding, no trailing newline):  
  `4519873052617550d7e1759278a46dd118166ab41b3beef6abb504ae45068ae2`

The digest is checked by the unit tests, avoiding dependence on console indentation or line endings. This test evidence does not establish a general sandbox, absence of side effects on arbitrary systems, or physical Windows, Debian or Raspberry Pi validation. See the [dated verification record](../../guides/practical-validation.en.md) and [CI checks](https://github.com/JimBLogic/firmware-integrity-baseline/actions) for hosted-runner evidence and the [main project status](../../README.md#what-is-and-is-not-demonstrated) for physical milestones.

## Next step

Apply the human practice lessons without running any code, or review the [separate comparison lab](../synthetic-comparison/README.md). If you later examine an authorized real device, follow the relevant read-only guide and keep real evidence private. Do not use the fixed lab to diagnose malware, authenticate firmware, bypass protection or perform repairs.

Sources: [FIB sources and attribution](../../guides/sources.en.md), [Python 3.12 hashlib](https://docs.python.org/3.12/library/hashlib.html), [NIST SP 800-193](https://csrc.nist.gov/pubs/sp/800/193/final). FIB is an educational example, not a NIST certification.
