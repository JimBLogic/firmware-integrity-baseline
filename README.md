# Firmware Integrity Baseline (FIB)

<picture>
  <source media="(max-width: 979px)" srcset="media/banner.compact.en.svg">
  <img src="media/banner.en.svg" alt="Firmware Integrity Baseline — project banner">
</picture>

[Open full-size illustration](media/banner.en.svg)

[English](README.md) · [Español](README.es.md) · [JimBLogic portfolio](https://jimblogic.github.io/)

> **Experimental research · public synthetic demo (2026-12-30).** The offline demos use only their bundled fictional observations. No executable device collector, real inventories, private records, or firmware images are distributed here. This is not a malware detector or an integrity attestation.

## Why this exists

Firmware is difficult to assess with ordinary operating-system tools. FIB explores how to document what a computer reports, compare observations over time and determine when to consult official manufacturer documentation or a specialist. It does not claim that a device is safe or infected.

**New to firmware?** [Three-minute introduction](guides/intro.en.md). **Ready to practise?** [Practical cases you can solve without a terminal](guides/practical-cases.en.md) · [Glossary](guides/glossary.en.md).

Learn to distinguish what you observed, what you verified and what you still do not know. The practical cases require no access to a device, installation, or configuration changes. They diagnose neither hardware nor software.

## Choose your path

| Path | Time | Outcome |
| --- | --- | --- |
| [Introduction for everyone](guides/intro.en.md) | 3 min | Distinguish firmware, software and uncertainty. |
| [Practical cases for everyone](guides/practical-cases.en.md) | 15–20 min | Decide what the fictional evidence can and cannot tell you. |
| [Optional fixed-case lab (Python 3.12)](experiments/practical-cases/README.md) | 5–10 min | Evaluate only the bundled fictional cases; no device access. |
| [Case notebook and interview practice](guides/case-notebook.en.md) | 15–20 min | Document a fictional finding and explain its limits. |
| [Advanced reasoning challenges](guides/case-challenges.en.md) | 10–15 min | Resolve conflicting evidence, without changing a device. |
| [Reproducible synthetic comparison lab](experiments/synthetic-comparison/README.md) | 5–10 min | Compare fictional records; Python 3.12. |

## What is and is not demonstrated

[![Synthetic CI on main](https://github.com/JimBLogic/firmware-integrity-baseline/actions/workflows/synthetic-comparison.yml/badge.svg?branch=main)](https://github.com/JimBLogic/firmware-integrity-baseline/actions/workflows/synthetic-comparison.yml) · [Practical-case verification record](guides/practical-validation.en.md). This badge refers to synthetic software checks only.

| Evidence | Status |
| --- | --- |
| Conceptual workflow and bilingual documentation | Published in this preview |
| Public synthetic comparison | 22/22 offline unit tests and exact CLI report verified on Linux; 9 fictional results. [Evidence, commands and limits](experiments/synthetic-comparison/README.md) |
| Practical cases and optional lab | Six beginner lessons, four advanced challenges; six fixed software cases. The full suite passed 53/53 tests per hosted platform (Ubuntu x64 / ARM64, Windows x64). [Case guide](guides/practical-cases.en.md) · [fixed-case lab](experiments/practical-cases/README.md). No measurement of a physical device. |
| Earlier research candidate | 129 offline tests reported; 123,500 non-unique synthetic samples in a historical synthetic exercise. This publication does not independently reproduce those results. |
| Windows 11 / Debian / Raspberry Pi physical-device checks Q01–Q10 | Pending |
| Installed firmware authenticity, malicious persistence or absence of compromise | Not established |
| Automated elevation, firmware flashing, repair or remediation | Not provided |

## Go deeper: manual review on your own device

| Path | Time | Outcome |
| --- | --- | --- |
| [Review Windows 11](guides/windows-review.en.md) | 15–25 min | Local reported identity, Secure Boot, TPM, GPU and disk. |
| [Debian and Raspberry Pi](guides/linux-pi-review.en.md) | 15–25 min | Distinguish physical hardware from WSL/VM and review observations. |
| [Packages and digests](guides/package-review.en.md) | 15–20 min | Check provenance, file and limits; no installation. |

[Free and open-source tools](guides/tools.en.md) · [Local worksheet](guides/worksheet.en.md) · [Sources and attribution](guides/sources.en.md)

**Educational scope:** practical cases, fixed synthetic labs and manual review paths, not a native collector or new physical evidence. Official reference screenshot visuals identify their provenance and distinguish them from the reader's actual device. Conceptual diagrams remain labeled as such.

## Visual overview

On small screens, simplified vertical diagrams use larger labels. The full-size link under each diagram preserves all desktop details.

The four diagrams below are repository-local, conceptual SVG illustrations (English and Spanish variants); they are not vendor screenshots, official certification diagrams, or measured hardware evidence. The applicable conceptual guidance is [NIST SP 800-193](https://csrc.nist.gov/pubs/sp/800/193/final); FIB's review model is not a NIST certification.

<picture>
  <source media="(max-width: 979px)" srcset="media/layers.compact.en.svg">
  <img src="media/layers.en.svg" alt="Hardware, firmware, operating system and applications are distinct layers.">
</picture>

[Open full-size illustration](media/layers.en.svg)

<picture>
  <source media="(max-width: 979px)" srcset="media/evidence.compact.en.svg">
  <img src="media/evidence.en.svg" alt="Evidence scope and trust boundaries.">
</picture>

[Open full-size illustration](media/evidence.en.svg)

<picture>
  <source media="(max-width: 979px)" srcset="media/workflow.compact.en.svg">
  <img src="media/workflow.en.svg" alt="Read-only evidence review: observation, comparison and next decision.">
</picture>

[Open full-size illustration](media/workflow.en.svg)

<picture>
  <source media="(max-width: 979px)" srcset="media/comparison.compact.en.svg">
  <img src="media/comparison.en.svg" alt="Comparable observations over time do not prove physical integrity.">
</picture>

[Open full-size illustration](media/comparison.en.svg)

## Intended next milestones

1. Public synthetic comparison demonstration: complete. A separately reviewed, restricted native collector is not yet published.
2. Run native-device checks on authorized Windows, Debian and Raspberry Pi devices. Record only minimized and sanitized evidence.
3. Review false positives, missing data and limitations before claiming any operational capability.

Do not upload real inventories, logs, serial numbers, keys, or device-specific screenshots to public issues. When in doubt, use a trusted device to contact an appropriate specialist. Any maintenance or firmware update is a separate, manufacturer-supported decision.

## Further reading

- [NIST SP 800-193 — Platform Firmware Resiliency Guidelines](https://csrc.nist.gov/pubs/sp/800/193/final)
- [Microsoft Windows Security documentation](https://learn.microsoft.com/en-us/windows/security/)
- [Linux kernel documentation](https://docs.kernel.org/)
- [Raspberry Pi documentation](https://www.raspberrypi.com/documentation/)

This public research release contains original educational documentation and bounded synthetic demos. No open-source license has been assigned yet.
