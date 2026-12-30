# Six practical cases: think like a defensive analyst

[Español](practical-cases.es.md) · [Home](../README.md) · [Introduction](intro.en.md)

**15–20 minutes · fictional evidence only · no installation or device changes.**

Can you distinguish a useful observation from proof? In each case, read the evidence card, choose a decision and check the reasoning. The examples below are invented; they do not represent real devices, vendor releases or results of physical tests. The six human exercises are labeled LESSON-01–06; they complement the automated CASE-01–06 software tests, but use separate evidence and numbering (for example, LESSON-04 is about Raspberry Pi, not the lab’s CASE-04).

New to the terms? **Firmware** is software inside a component; **scope** is the device or environment the observation came from. Look up BIOS, UEFI, TPM, WSL2 and EEPROM in the [glossary](glossary.en.md), or start with the [three-minute introduction](intro.en.md).

## Start with three questions

![Decision tree: different evidence contexts are incomparable; missing values within comparable contexts remain unknown; compare known values only. Agreement is not authentication.](../media/practical-decision.en.svg)

[Open full-size illustration](../media/practical-decision.en.svg) · Conceptual diagram, not a device screenshot.

1. **What was actually observed?** Identify both the value and where it came from.
2. **Can this evidence be compared?** Check that both observations refer to the same subject, component, method and scope.
3. **What is the safest next decision?** Record what remains uncertain; do not convert uncertainty into a diagnosis.

| Decision | Meaning |
| --- | --- |
| Observed | A reported value is available, not independently authenticated. |
| Review | A discrepancy or evidence gap needs context. |
| Incomparable | The observations do not cover the same thing. |
| Unknown | Evidence is absent or insufficient. |
| Stop / escalate | Do not proceed with the proposed action; seek qualified help or authoritative guidance. |

## LESSON-01 · Windows: two protections reported as enabled

**Situation:** An owner wants to know whether the computer's startup protections are active.

| Fictional evidence card | Reported observation |
| --- | --- |
| System Information, Windows | BIOS mode: UEFI; Secure Boot State: On |
| Windows TPM management panel | TPM ready for use |
| Independent hardware measurements | Not supplied |

**Choose:** A. Firmware certified clean; B. Reported configuration observed; C. No conclusion of any kind.

<details>
<summary>Answer and reasoning</summary>

**B · Observed.** Record the two reported protections without certifying the device. Both are useful configuration observations; neither proves every firmware component's authenticity or excludes compromise. Independent measurement and a trusted reference are absent. The next safe step is to retain the limited record as a baseline, not to change boot settings.

</details>

Learn more: [Windows review](windows-review.en.md), [System Information](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/msinfo32) and [Microsoft Windows Secure Boot and Trusted Boot](https://learn.microsoft.com/en-us/windows/security/operating-system-security/system-security/trusted-boot).

## LESSON-02 · Two reported firmware versions differ

**Situation:** Two fictional dated reports refer to the same fictional physical device and board revision, using the same OS inventory method. An owner says there may have been maintenance but has no record.

| Earlier report | Later report |
| --- | --- |
| Board Example-A rev. 1 · Firmware 1.04 | Board Example-A rev. 1 · Firmware 1.05 |
| OS-reported | OS-reported |

**Choose:** A. The machine is infected; B. The value differs and needs context; C. The newer version is guaranteed authentic.

<details>
<summary>Answer and reasoning</summary>

**B · Review.** This is a comparable reported version change. It could be expected maintenance or a reporting difference, among other explanations; it is not proof of an unauthorized write. Record the date, exact model, reporting method and uncertainty. Consult the manufacturer's independently located guidance and maintenance record. Do not install anything as part of this exercise.

</details>

Learn more: [Package provenance](package-review.en.md) and [NIST SP 800-193 — Platform Firmware Resiliency Guidelines](https://csrc.nist.gov/pubs/sp/800/193/final).

## LESSON-03 · Debian reports nothing about the Windows host firmware

**Situation:** An owner launches Debian inside WSL2. Its guest environment does not expose a PC EFI interface. A separate Windows report says Secure Boot is on.

| Evidence A | Evidence B |
| --- | --- |
| WSL2 guest; EFI interface not visible | Windows host; Secure Boot reported on |
| Guest scope | Host OS-reported scope |

**Choose:** A. The host protection has failed; B. There is a contradiction that proves tampering; C. The records cover different scopes.

<details>
<summary>Answer and reasoning</summary>

**C · Incomparable.** A guest's missing EFI interface does not contradict a host's reported Secure Boot status. Neither record authenticates the physical firmware. Preserve the observed host status and the guest's limited visibility separately. The next safe step in a real, authorized review is to use the appropriate host path, without changing settings just to produce a value.

</details>

Learn more: [Linux/Pi review](linux-pi-review.en.md) and [Microsoft's WSL version comparison](https://learn.microsoft.com/en-us/windows/wsl/compare-versions).

## LESSON-04 · Raspberry Pi: a version is missing

**Situation:** The fictional inventory identifies a Raspberry Pi 4 Model B; the board revision and EEPROM bootloader version are not available in the evidence supplied.

| Fictional evidence card | Observation |
| --- | --- |
| Model | Raspberry Pi 4 Model B |
| Board revision | Not recorded |
| EEPROM bootloader version | Unavailable |

**Choose:** A. Unknown; B. Treat the absent version as zero; C. Treat it as proof of infection.

<details>
<summary>Answer and reasoning</summary>

**A · Unknown.** The model and the missing revision/version are separate facts. Not every system exposes the same firmware fields, and a missing value cannot establish a fault or safety. Consult the [official model-specific documentation](https://www.raspberrypi.com/documentation/computers/raspberry-pi.html) before considering any maintenance. A PC BIOS comparison is not an EEPROM integrity check.

</details>

Learn more: [Linux/Pi review](linux-pi-review.en.md).

## LESSON-05 · A downloaded package: equal, different or no reference?

**Situation:** A user compares a harmless fictional file against a fictional manufacturer's reference. Each row is a separate scenario, not a real firmware download. Full hashes are intentionally not represented by these labels.

| Scenario | Evidence | Choose |
| --- | --- | --- |
| 5A | Exact expected artifact, trusted independently obtained SHA-256 reference; digest matches | Record match / Install now? |
| 5B | Comparable SHA-256 reference; digest differs | Record discrepancy and stop / Install anyway? |
| 5C | No authoritative reference available | Record unknown / Assume valid? |

<details>
<summary>Answers and reasoning</summary>

- **5A · Observed:** the file digest agrees with the stated reference. This does not establish that the package is installed, that every reference is trustworthy, or that updating is appropriate.
- **5B · Stop / escalate:** do not execute or install. Determine whether the correct artifact and reference were selected; consult the official source or support.
- **5C · Unknown:** never invent a reference or silently convert a missing reference into a match. If authoritative verification cannot be established, the decision remains unresolved.

None of these results authenticates the installed firmware. A signature, where available, has its own trusted signer, scope and validation requirements.

</details>

Learn more: [Package provenance and digest guide](package-review.en.md), [PowerShell Get-FileHash](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.utility/get-filehash) and [GNU SHA-2 utilities](https://www.gnu.org/software/coreutils/manual/html_node/sha2-utilities.html).

## LESSON-06 · Recovery is not ready

**Situation:** A hypothetical advisory might apply to a computer, but its hardware revision is uncertain. Backup status is unknown and recovery-key access hasn't been confirmed. No credible independent compromise finding is supplied.

| Prerequisite | Status |
| --- | --- |
| Exact hardware and advisory match | Unknown |
| Recoverable backup | Unknown |
| Encryption recovery access, if applicable | Not confirmed |

**Choose:** A. Apply the package and hope for the best; B. Stop and establish the missing prerequisites; C. Mark all prerequisites as ready without checking.

<details>
<summary>Answer and reasoning</summary>

**B · Stop / escalate.** None of the missing prerequisites authorizes a hardware or firmware change. For routine maintenance, consult official support and establish the recovery arrangements separately. If there are credible signs of compromise, preserve evidence and contact an appropriate specialist from a trusted device; do not improvise a repair. Never send a recovery key, serial number or full screenshot to a public issue.

</details>

Learn more: [Recovery gate](package-review.en.md#3-recovery-gate-not-an-update-procedure) and [Microsoft BitLocker recovery guidance](https://support.microsoft.com/en-us/windows/security/encryption/find-your-bitlocker-recovery-key).

![Evidence boundaries: an OS-reported enabled control is not a firmware scan; a file digest match is not installed firmware; unknown recovery access means stop.](../media/practical-evidence.en.svg)

[Open full-size illustration](../media/practical-evidence.en.svg) · Conceptual summary of LESSON-01, LESSON-05 and LESSON-06.

## Advanced · record your reasoning, not a security score

Use this fictional training example as a model for your own notes; it is not a real incident.

| Field | Example from LESSON-02 |
| --- | --- |
| Observation and scope | Reported version 1.04 → 1.05; same fictional board and OS inventory method |
| Decision | Review; comparable reported change |
| What is not established | Cause, authenticity and installed firmware contents |
| Next safe step | Check official, model-specific guidance and maintenance history |
| Evidence to retain | Fictional dated records and reference notes |
| Device action taken | None |

Do not attach actual device identifiers or sensitive records to the repository. Try the [case notebook](case-notebook.en.md) with the fictional lessons; use a private, local [worksheet](worksheet.en.md) for an authorized machine. If a method is inaccessible, preserve the unknown state rather than treating it as a failure to be bypassed.

Want to reproduce software tests? The separate [fixed synthetic case lab](../experiments/practical-cases/README.md) and the [comparison experiment](../experiments/synthetic-comparison/README.md) exercise fictional cases only. Their passing tests establish software behavior, not physical-device findings. Windows, Debian and Raspberry Pi native validation remains pending unless recorded separately with evidence.

**Ready for more?** [Four advanced reasoning challenges](case-challenges.en.md) introduce conflicting scope, misidentified components and recovery limits.

[Home](../README.md) · [Sources](sources.en.md) · [Glossary](glossary.en.md)
