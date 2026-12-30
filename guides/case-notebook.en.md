# Case notebook: evidence before conclusions

[Español](case-notebook.es.md) · [Home](../README.md) · [Practical lessons](practical-cases.en.md) · [Fixed case lab](../experiments/practical-cases/README.md) · [Local worksheet](worksheet.en.md)

**15–20 minutes · fictional evidence only.** Practise the reasoning a junior defensive analyst needs to explain a finding without overclaiming it. Use only fictional evidence, not your personal machine. No administrator access, equipment changes, network activity or sensitive data is required.

## Copyable worksheet

Choose a `LESSON` (no terminal), `CHALLENGE` (no terminal) or `CASE` (optional software lab). Keep its exact identifier, and complete one copy of this worksheet for each exercise. Leave uncertain fields as unknown. Do not copy real logs, screenshots, identifiers or recovery keys. A physical-device review would require a separately authorized scope and the [private local worksheet](worksheet.en.md).

| Field | Your notes |
| --- | --- |
| Case ID and fictional scope (host, guest, downloaded text) | |
| Earlier / later observation (if applicable) | |
| Reporting method and source/reference | |
| Comparable? Why or why not? | |
| Finding supported by the evidence | |
| What remains unknown? | |
| Next safe step, and why | |
| Condition for stopping or escalating | |

## Worked example — CASE-04

| Field | Example answer (fictional) |
| --- | --- |
| Scope | Earlier: fictional physical host; later: fictional guest. |
| Observation | Both report `fixture-v1.2.0`. |
| Method/source | Fixed training records, fictional OS reporting method. No independent hardware reading or manufacturer reference. |
| Comparable? | No; different scopes despite identical text. |
| Supported finding | The reported strings agree, but a guest cannot substitute for the physical host baseline. |
| Unknown | Installed firmware contents, authenticity and actual host configuration. |
| Next step | Record the scope difference; request a same-scope authorized observation if needed. |
| Stop/escalation | Do not infer the physical host's state or change its settings from guest evidence. Escalate unresolved credible concerns to authorized support. |

The distinction matters: [WSL 2 runs a Linux kernel inside a managed virtual machine](https://learn.microsoft.com/en-us/windows/wsl/compare-versions). In a real review, even a same-scope reported version is not independent proof of firmware authenticity.

## Interview practice (60 seconds)

> Two firmware version strings are identical, but one came from a guest and one from a physical-host report. A colleague concludes the physical firmware is genuine. What can you demonstrate, what remains unknown, and how would you proceed?

Answer in five steps: scope → evidence → supported finding → uncertainty → safe next step. Then explain why a matching downloaded-file digest would not resolve the installed-firmware question.

<details>
<summary>Example interview answer</summary>

The strings match, but they come from different contexts. I cannot compare them as a physical-host baseline or certify firmware. I would record both sources, identify what comparable authorized evidence is needed, and escalate a credible unresolved concern. A matching downloaded-file digest only supports agreement with the reference for that file. This is my reasoning in a fictional exercise, not a real incident I handled.

</details>

## Self-assessment rubric (0–2 per criterion)

| Criterion | 0 | 1 | 2 |
| --- | --- | --- | --- |
| Scope | Missing/wrong | Names the scope | Separates host, guest and file evidence |
| Provenance | Treats every value as trusted | Names the source | Distinguishes reported data from independent references |
| Finding | Claims safety/compromise without proof | Describes the observation | Draws a bounded conclusion and explains comparability |
| Uncertainty | Assumes missing means safe | Notes a gap | States what evidence is missing and cannot be inferred |
| Response | Proposes unsafe or unsupported changes | Suggests review | Explains a safe next step and clear stop condition |

**This is a practice rubric, not a security score or professional accreditation.** Any unsafe action or unsupported conclusion must be corrected before treating the exercise as complete, regardless of the total. A good answer demonstrates reasoning, not real incident response or independent verification of installed-firmware integrity.

Try the [advanced reasoning challenges](case-challenges.en.md), or continue with [Windows review](windows-review.en.md), [Linux/Pi review](linux-pi-review.en.md), or [package review](package-review.en.md). Those guides have separate boundaries and prerequisites; no physical tests were executed by this worksheet. [Sources](sources.en.md).
