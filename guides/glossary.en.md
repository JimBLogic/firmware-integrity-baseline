# Glossary: understand the output

[Home](../README.md) · [Español](glossary.es.md)

Commands, JSON keys and uppercase values are literal program identifiers.
**Do not translate them or edit them to change a result.** This page explains
their meaning; it does not change the data format.

## Common terminology

| Term | Plain-language meaning |
| --- | --- |
| Hardware | Physical components of a computer. |
| Firmware | Internal software controlling a component. |
| Driver | Software that lets the operating system communicate with a component. |
| BIOS / UEFI | Firmware that helps start compatible PCs. |
| Secure Boot | Policy restricting which boot software can run. [Microsoft: Secure Boot and Trusted Boot](https://learn.microsoft.com/en-us/windows/security/operating-system-security/system-security/trusted-boot). |
| TPM | Security processor/module protecting certain data and measurements. [Microsoft: TPM overview](https://learn.microsoft.com/en-us/windows/security/hardware-security/tpm/trusted-platform-module-overview). |
| OEM | Manufacturer of the specific device or component. |
| SHA-256 hash / digest | Fingerprint of bytes; matching hashes do not establish provenance. [Python hashlib reference](https://docs.python.org/3.12/library/hashlib.html). |
| Digital signature | Cryptographic evidence about covered content and the signer, if verified appropriately. |
| Advisory | Official security notice for a product or version. |
| Baseline | Initial report for comparing later observations. |
| Attestation | Evaluation of authenticated evidence against references and trust policy. FIB does not perform it. |
| WSL / VM | Linux environment inside Windows or virtual machine; not a physical host firmware assessment. [Microsoft: comparison of WSL versions](https://learn.microsoft.com/en-us/windows/wsl/compare-versions). |
| Scope | The subject and environment an observation refers to, such as a PC host, virtual guest or file. |
| EEPROM | Persistent rewritable memory; certain Raspberry Pi models use it for the bootloader. [Raspberry Pi hardware documentation](https://www.raspberrypi.com/documentation/computers/raspberry-pi.html). |
| VBIOS | Firmware on a graphics board; not the operating system graphics driver. [GPU review](windows-review.en.md). |
| Fixture | Fictional data prepared for a test. |
| Offline | No network services or physical-device queries during this testing phase. |
| JSON | Structured text format used by reports; preserve its literal field names. |

## Results from the published fictional labs

The [comparison lab](../experiments/synthetic-comparison/README.md) emits `equal`, `changed`, `unknown`, `incomparable`, `missing-earlier` or `missing-later`. These describe relationships between fictional recorded values, not the physical state of firmware.

The [fixed practical-case lab](../experiments/practical-cases/README.md) uses the following outcomes. `CASE-05` includes three digest examples; it is still one case.

| Literal value | Meaning |
| --- | --- |
| `reported_agreement` | Comparable reported values agree. |
| `reported_difference` | Comparable reported values differ; review context. |
| `unknown` | A comparable value is unavailable. |
| `incomparable` | Evidence contexts differ, even if values happen to agree. |
| `training_digest_match` / `training_digest_mismatch` | Digests of fixed training text agree / differ. |
| `reference_missing` | No comparison reference is present. |
| `reported_difference_unresolved` | A reported difference and unresolved alert; seek authorized support. |
| `NOT_VERIFIED` | The report does not verify installed firmware. |

## Advanced · unpublished research-candidate vocabulary

The following illustrative identifiers are retained for interpreting the earlier research design. They are **not** the output of either public fixed lab and do not imply that a native device collector has been released.

### Initial result

| Literal result | Meaning |
| --- | --- |
| `OBSERVED` | OS reported a value. Not intrinsically good or bad. |
| `NOT_VERIFIED` | Insufficient evidence to assert state. |
| `NOT_APPLICABLE` | Check does not apply within stated scope. |
| `MANUAL_REVIEW` | Human review required. |
| `ENABLED` / `DISABLED` | Enabled / disabled according to the source. |
| `YES` / `NO` / `VISIBLE` | Reported yes / no / visible within query scope. |
| `WINDOWS_OS_VIEW` | Windows OS view; not physical integrity. |
| `LINUX_OS_VIEW` | Generic Linux OS view, not proven bare metal. |
| `LINUX_GUEST_VIEW` | Detected guest scope. |
| `WSL_HOST_NOT_ACCESSIBLE` / `CONTAINER_HOST_NOT_ACCESSIBLE` | Physical host firmware cannot be observed. |
| `NOT_AN_INTEGRITY_ATTESTATION` | Top-level conclusion: not an integrity attestation. |
| `VALID_SCHEMA_ASSERTIONS_ONLY` | Valid structure; source authenticity not established. |

The fields `check`, `state`, `value`, `reason` describe the observation.
`origin`, `scope` and `conclusion` describe its context. An OS view and
physical device identity are not the same.

## Review and decisions

| Literal result | Meaning |
| --- | --- |
| `HOLD` | Pause: evidence missing or contradictory. |
| `REVIEW_CONFIGURATION` | Review configuration, do not automatically change it. |
| `UPDATE_CANDIDATE` | Review assertions meet the gate; no update authorization. |
| `REFER_TO_SPECIALIST` | Consult a specialist/OEM. |
| `NO_APPLICABLE_ADVISORY_IN_REVIEW` | Particular reviewed advisory does not apply; no blanket vulnerability claim. |
| `SHA256_MATCH` / `SHA256_MISMATCH` | Supplied digest matches / differs. A comparison concerns the supplied file, not installed firmware. |
| `NO_DIGEST_PUBLISHED` | No published reference established in the review. |
| `OS_REPORTED` / `TRUNCATED` | OS-reported metadata / bounded list. |
| `NO_ROWS_REPORTED` / `NOT_REQUESTED` | No rows reported / group not requested. |
| `NOT_EVALUATED` / `NOT_IN_COMPONENT_REVIEW` | Not evaluated / not part of this review record. |
| `VALID_REVIEW_ASSERTIONS_ONLY` | Review rules satisfied; evidence authenticity not proven. |

### Advanced plan

`privilege_guidance` is advice, not a permission grant:
`STANDARD_FIRST` = standard user first, `STANDARD_ONLY` = standard user only,
`MANUAL_ADMIN_READ_ONLY_IF_REQUIRED` = manually authorized administrator
only when necessary for a documented query, `SPECIALIST_OR_SEPARATELY_APPROVED_OEM_ACTION`
= specialist or separately authorized OEM action.

- `purpose`: why the query is proposed.
- `privacy_and_operational_risk`: privacy and operational impact.
- `stop_if`: when to stop.
- `automatic_elevation`, `device_access_performed`, `device_mutations_authorized`:
  always false for the static plan.

## Comparisons and runs

| Literal result | Meaning |
| --- | --- |
| `OBSERVED_VALUE_CHANGED` | Reported value differs between ordered reported dates. |
| `OBSERVATION_GAINED` / `OBSERVATION_LOST` | Evidence appears / disappears; the part itself may not have changed. |
| `MISSING_EVIDENCE_CHANGED` | Reason for missing evidence changed. |
| `SAME_REPORTED_TIMESTAMP_ORDER_UNPROVEN` | Equal reported dates; order not proven. |
| `PASS_OFFLINE_SUITE_ONLY` | Local tests, docs and workshop passed; not a PC assessment. |
| `STOP_OFFLINE_SUITE` / `COUNT_MISMATCH` | Runner stopped; review failed stage or declared count. |
| `PASS_SYNTHETIC_WORKSHOP_ONLY` | Fictional-data workshop completed. |
| `STOP` | Stop and review the message; do not force privileges or results. |

The public preview includes both fixed synthetic labs, not an executable device collector.
An understood result matters more than a screen full of green indicators.

[Home](../README.md) · [Español](glossary.es.md)
