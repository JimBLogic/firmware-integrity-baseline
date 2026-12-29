# Firmware Integrity Baseline (FIB)

[English](README.md) · [Español](README.es.md) · [JimBLogic portfolio](https://jimblogic.github.io/)

> **Experimental research · public documentation preview (2026-12-29).** No executable collector, device inventories, private records, or firmware images are distributed here. This is not a malware detector or an integrity attestation.

## Why this exists

Firmware is difficult to assess with ordinary operating-system tools. FIB explores how to document what a computer reports, compare observations over time and determine when to consult official manufacturer documentation or a specialist. It does not claim that a device is safe or infected.

**Start here:** [Three-minute introduction](guides/intro.en.md) · [Glossary](guides/glossary.en.md).

## Visual overview

![Hardware, firmware, operating system and applications are distinct layers.](media/layers.en.svg)

![Evidence scope and trust boundaries.](media/evidence.en.svg)

![Read-only evidence review: observation, comparison and next decision.](media/workflow.en.svg)

![Comparable observations over time do not prove physical integrity.](media/comparison.en.svg)

## What is and is not demonstrated

| Evidence | Status |
| --- | --- |
| Conceptual workflow and bilingual documentation | Published in this preview |
| Earlier research candidate | 129 offline tests reported; 123,500 non-unique synthetic samples in a historical synthetic exercise. This publication does not independently reproduce those results. |
| Windows 11 / Debian / Raspberry Pi physical-device checks Q01–Q10 | Pending |
| Installed firmware authenticity, malicious persistence or absence of compromise | Not established |
| Automated elevation, firmware flashing, repair or remediation | Not provided |

## Intended next milestones

1. Publish an independently reviewed, restricted read-only research implementation with synthetic tests.
2. Run native-device checks on authorized Windows, Debian and Raspberry Pi devices. Record only minimized and sanitized evidence.
3. Review false positives, missing data and limitations before claiming any operational capability.

Do not upload real inventories, logs, serial numbers, keys, or device-specific screenshots to public issues. When in doubt, use a trusted device to contact an appropriate specialist. Any maintenance or firmware update is a separate, manufacturer-supported decision.

## Further reading

- [NIST SP 800-193 — Platform Firmware Resiliency Guidelines](https://csrc.nist.gov/pubs/sp/800/193/final)
- [Microsoft Windows Security documentation](https://learn.microsoft.com/en-us/windows/security/)
- [Linux kernel documentation](https://docs.kernel.org/)
- [Raspberry Pi documentation](https://www.raspberrypi.com/documentation/)

This public preview is intentionally a fresh, curated documentation release. No open-source license has been assigned yet.
