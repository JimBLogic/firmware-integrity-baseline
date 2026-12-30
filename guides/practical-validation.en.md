# Practical cases · verification record

[Español](practical-validation.es.md) · [Home](../README.md) · [Beginner lessons](practical-cases.en.md) · [Fixed case lab](../experiments/practical-cases/README.md)

**30 December 2026 · synthetic education, not firmware attestation.** The human exercises and software cases are separate artifacts. No physical Windows / Debian / Raspberry Pi test or actual compromise was demonstrated by this milestone.

## What the public change contains

| Artifact | Verified evidence |
| --- | --- |
| Six beginner lessons, four advanced challenges | EN/ES; separate `LESSON` and `CHALLENGE` identifiers and reasoning answers. |
| Fixed optional lab | Six `CASE` outputs; SHA-256 comparisons of harmless text, not firmware. |
| Case notebook | Fictional evidence template and interview practice, not professional accreditation. |
| Four new diagrams | Two EN/ES pairs, original SVGs; local rendering inspected at 320 and 880 px. |
| GitHub UI | Live desktop preview: loaded both diagrams in both languages; all 12 beginner and 8 advanced answer disclosures opened and closed by keyboard; reciprocal navigation, notebook and lab pages followed. No claim of actual mobile-device or accessibility certification. |

## Recorded software proof

[PR #4](https://github.com/JimBLogic/firmware-integrity-baseline/pull/4) merged at [99a4dcc](https://github.com/JimBLogic/firmware-integrity-baseline/commit/99a4dcc40b65f26d507a9443731560b07e073efe). The initial 24 changed file blobs were compared exactly with the local candidate; 65 previously tracked paths outside those changes were preserved.

| Check | Local Linux | Hosted Ubuntu | Hosted Windows |
| --- | ---: | ---: | ---: |
| Existing synthetic comparison tests | 22/22 | 22/22 | 22/22 |
| New fixed practical-case tests | 18/18 | 18/18 | 18/18 |
| Documentation checker tests | 9/9 | 9/9 | 9/9 |
| Launcher from separate directory / path with spaces, argument refusal | Pass | Pass | Pass |

The 49 unit tests per platform are not 49 physical-device checks. The fixed case program's canonical JSON SHA-256 is `4519873052617550d7e1759278a46dd118166ab41b3beef6abb504ae45068ae2` (sorted keys, compact separators, ASCII bytes, no newline). Its exact digest is tested independently of console line endings; its result remains `NOT_VERIFIED`.

At that commit, the documentation checker read 28 Markdown files, 308 local references, 14 reciprocal language pairs and 48 SVGs. This is a structural, offline result; it is not accumulated external URL uptime or proof of rendering on every device.

**CI evidence:** [initial run, Windows step failed](https://github.com/JimBLogic/firmware-integrity-baseline/actions/runs/52855704698) · [corrected candidate passed](https://github.com/JimBLogic/firmware-integrity-baseline/actions/runs/52855909308) · [published main passed](https://github.com/JimBLogic/firmware-integrity-baseline/actions/runs/52856017900).

The first hosted Windows run passed unit tests and the launcher's nested tests, then printed the expected argument refusal but the CI step returned failure. The correction made the PowerShell step explicitly exit successfully only after checking the intentional nonzero result and other assertions. GitHub documents its [PowerShell wrapper exit-code handling](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax). Both subsequent runs passed without changing the lab policy or launcher. The first run is retained as historical evidence, not silently counted as success; an individual file can still identify its earlier commit and failed check.

## Follow-up · three hosted architectures and launcher negatives

[PR #5](https://github.com/JimBLogic/firmware-integrity-baseline/pull/5) merged at [ad46168](https://github.com/JimBLogic/firmware-integrity-baseline/commit/ad461682e3414805b55616d6c66ab2bb3b63c911). It introduced four additional executable launcher regression groups and added the [standard hosted Ubuntu ARM64 runner](https://docs.github.com/en/actions/reference/runners/github-hosted-runners), without changing the fixed case policy, source, fixtures or launchers.

| Hosted environment | Python | Existing + cases + checks | Result |
| --- | --- | --- | --- |
| Ubuntu 24.04 x86_64 | 3.12.16 | 22 + 18 + 13 | 53/53 |
| Ubuntu 24.04 aarch64 | 3.12.16 | 22 + 18 + 13 | 53/53 |
| Windows AMD64 | 3.12.10 | 22 + 18 + 13 | 53/53 |

All four new launcher regression groups ran on all three hosted systems, including the missing interpreter negative in a restricted child environment. The checks verify exact report output, no report on a controlled unit-test failure, explicit empty and invalid argument refusal, and unchanged temp caller/source files. No runtime was removed or installed by these tests. The CLI's canonical JSON digest remained pinned and passed on each platform. They do not inspect the reader's machine.

[Candidate verification](https://github.com/JimBLogic/firmware-integrity-baseline/actions/runs/52856462195) · [Published main verification](https://github.com/JimBLogic/firmware-integrity-baseline/actions/runs/52856579556). ARM64 runner evidence is portability evidence for this Python software, **not** a physical Raspberry Pi validation. The tests use hosted virtual environments; the physical Q01–Q10 gates remain pending.

## Final source and navigation review

During the 30 December review, 60 distinct external documentation targets were checked before the final link normalization: 44 direct HTTP 200 responses and 14 HTTP 200 after redirects. Two Raspberry Pi official endpoints returned HTTP 403 to the direct client but their substantive official pages were readable via a separate web lookup ([documentation](https://www.raspberrypi.com/documentation/), [hardware guide](https://www.raspberrypi.com/documentation/computers/raspberry-pi.html)). No independently confirmed 404/410 was found. This is a point-in-time check, not an uptime guarantee; official sources can move or restrict automated clients. The final pass normalizes selected verified Microsoft redirects and uses the Spanish official pages where available.

A separate beginner-reader review placed introductory concepts before exercises, preserved the optional terminal route, and clarified actual public output vocabulary versus historical research identifiers. The evidence table is now above the full visual gallery so readers can see limitations without scrolling through every illustration. No image, historical fixture or runtime policy was changed by these wording and navigation improvements.

## What remains unverified

- Native physical Windows 11, Debian and Raspberry Pi checks Q01–Q10.
- Physical firmware authenticity, malicious persistence or absence of compromise.
- Independent attestation, hardware measurement and any repair procedure.

Keep physical-device evidence private and minimized. The public exercises are fixed fictional training only. [Sources and attribution](sources.en.md) · [Case notebook](case-notebook.en.md).
