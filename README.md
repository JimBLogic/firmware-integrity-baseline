# Firmware Integrity Baseline (FIB)

<picture>
  <source media="(max-width: 979px)" srcset="media/banner.compact.en.svg">
  <img src="media/banner.en.svg" alt="Firmware Integrity Baseline — project banner">
</picture>

[Open full-size illustration](media/banner.en.svg)

[English](README.md) · [Español](README.es.md) · [JimBLogic portfolio](https://jimblogic.github.io/)

> **Experimental research · public synthetic demo (2026-12-30).** An offline program compares only its bundled fictional observations. No executable device collector, real inventories, private records, or firmware images are distributed here. This is not a malware detector or an integrity attestation.

## Why this exists

Firmware is difficult to assess with ordinary operating-system tools. FIB explores how to document what a computer reports, compare observations over time and determine when to consult official manufacturer documentation or a specialist. It does not claim that a device is safe or infected.

**Start here:** [Three-minute introduction](guides/intro.en.md) · [Glossary](guides/glossary.en.md) · [Try the synthetic comparison lab](experiments/synthetic-comparison/README.md).

## Choose your path

| Path | Time | Outcome |
| --- | --- | --- |
| [Introduction for everyone](guides/intro.en.md) | 3 min | Distinguish firmware, software and uncertainty. |
| [Review Windows 11](guides/windows-review.en.md) | 15–25 min | Local reported identity, Secure Boot, TPM, GPU and disk. |
| [Debian and Raspberry Pi](guides/linux-pi-review.en.md) | 15–25 min | Distinguish physical hardware from WSL/VM and review observations. |
| [Packages and digests](guides/package-review.en.md) | 15–20 min | Check provenance, file and limits; no installation. |
| [Reproducible synthetic lab](experiments/synthetic-comparison/README.md) | 5–10 min | Compare fictional records; Python 3.12. |

[Free and open-source tools](guides/tools.en.md) · [Local worksheet](guides/worksheet.en.md) · [Sources and attribution](guides/sources.en.md)

**Educational update:** new manual review paths, not a native collector or new physical evidence. Official reference screenshot visuals identify their provenance and distinguish them from the reader's actual device. Conceptual diagrams remain labeled as such.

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

## What is and is not demonstrated

| Evidence | Status |
| --- | --- |
| Conceptual workflow and bilingual documentation | Published in this preview |
| Public synthetic comparison | 22/22 offline unit tests and exact CLI report verified on Linux; 9 fictional results. [Evidence, commands and limits](experiments/synthetic-comparison/README.md) |
| Earlier research candidate | 129 offline tests reported; 123,500 non-unique synthetic samples in a historical synthetic exercise. This publication does not independently reproduce those results. |
| Windows 11 / Debian / Raspberry Pi physical-device checks Q01–Q10 | Pending |
| Installed firmware authenticity, malicious persistence or absence of compromise | Not established |
| Automated elevation, firmware flashing, repair or remediation | Not provided |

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

This public research release contains original educational documentation and a bounded synthetic comparison demo. No open-source license has been assigned yet.
