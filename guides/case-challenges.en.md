# Four advanced reasoning challenges

[Español](case-challenges.es.md) · [Home](../README.md) · [Six beginner lessons](practical-cases.en.md) · [Case notebook](case-notebook.en.md)

**10–15 minutes · fictional evidence only · no terminal or hardware work.**

Ready to go beyond the beginner exercises? These separate CHALLENGE-01–04 examples are not automated software tests or findings from actual devices. For each one, explain four things in your own words: **the evidence, its scope, what remains unknown, and the next safe step**. Then compare your reasoning with the suggested answer.

## CHALLENGE-01 · Missing does not mean disabled

Two fictional reports contain different information:

| Report A | Report B |
| --- | --- |
| Windows host: Secure Boot reported off | Secure Boot status unavailable |
| Method and scope recorded | Scope and method not sufficiently documented |

Can you conclude the same thing about both systems? What additional evidence would make the comparison meaningful?

<details>
<summary>Suggested reasoning</summary>

- **Evidence:** A reports that the control is off. B has no usable status; it is not evidence that the control is off.
- **Scope:** A is a host OS report. B's method and scope need clarification. The two records do not establish a comparable change.
- **Unknown:** The true installed firmware contents and authenticity remain unknown, even for A. Neither report diagnoses compromise.
- **Next safe step:** Keep A's reported state and B's unknown state separately. Review the applicable manufacturer and operating-system guidance in the appropriate authorized context; do not change a setting to make the answer look better.

</details>

[Windows startup review](windows-review.en.md) · [Microsoft Secure Boot and Trusted Boot](https://learn.microsoft.com/en-us/windows/security/operating-system-security/system-security/trusted-boot)

## CHALLENGE-02 · GPU driver is not GPU firmware

A fictional graphics card has these two version labels:

| Display adapter properties | Board manufacturer's description |
| --- | --- |
| Graphics driver D-12.4 | VBIOS F-2.1 |
| OS driver information | Model-specific firmware release |

A colleague says F-2.1 is numerically lower than D-12.4, so the firmware is outdated. Explain the problem.

<details>
<summary>Suggested reasoning</summary>

- **Evidence:** One label identifies a graphics driver; the other identifies a VBIOS release. They are not two observations of the same version field.
- **Scope:** OS software and device firmware are distinct layers. A vendor description of a release is not a measurement of what's installed.
- **Unknown:** The installed VBIOS revision, its applicability and authenticity have not been independently established.
- **Next safe step:** Record each field separately, including method and exact model. Consult the card manufacturer's model-specific guidance. No maintenance decision follows from comparing the two version labels.

</details>

[GPU and storage review](windows-review.en.md) · [Microsoft Win32_VideoController reference](https://learn.microsoft.com/en-us/windows/win32/cimwin32prov/win32-videocontroller)

## CHALLENGE-03 · Same model name, wrong revision

A fictional system inventory reports a board family with the label Example-B and revision 2.0. The installed system is an OEM prebuilt computer. An official retail-board package states that it applies to Example-B revision 1.0; its downloaded-file digest agrees with the independently obtained reference.

Does the matching digest resolve the compatibility question?

<details>
<summary>Suggested reasoning</summary>

- **Evidence:** The package's matching digest supports a statement about that file and reference. The recorded target and release description differ in board revision and OEM/retail context.
- **Scope:** Package provenance and hardware compatibility are separate questions; neither authenticates the installed firmware.
- **Unknown:** Exact device applicability is not confirmed, despite the matching family label and file digest.
- **Next safe step:** Stop the proposed maintenance. Refer to the exact OEM system support and applicable model/revision documentation before making any separate maintenance decision. Never apply a package solely because a family name or digest matches.

</details>

[Windows model review](windows-review.en.md) · [Package review and recovery gate](package-review.en.md) · [Microsoft Win32_BaseBoard reference](https://learn.microsoft.com/en-us/windows/win32/cimwin32prov/win32-baseboard)

## CHALLENGE-04 · A clean OS installation does not resolve every alert

A fictional owner reinstalls the operating system. Its later inventory reports the same firmware version string as before. However, an independent security alert previously judged credible by authorized support remains unresolved.

What can the new report establish? What is the correct next step?

<details>
<summary>Suggested reasoning</summary>

- **Evidence:** The OS has reportedly been reinstalled and the recorded firmware version string has not changed. The credible alert has not been resolved by authorized support.
- **Scope:** The reinstall concerns OS software. The version string is a reported observation, not an independent measurement of physical firmware.
- **Unknown:** Whether compromise exists, the cause of the alert and installed firmware authenticity are unresolved.
- **Next safe step:** Do not pronounce the system clean or infected on this limited evidence. Preserve relevant records, avoid improvised changes, and contact qualified, authorized support from a trusted device. Let the investigation establish what evidence would be sufficient to resolve the alert.

</details>

[NIST SP 800-193 — Platform Firmware Resiliency Guidelines](https://csrc.nist.gov/pubs/sp/800/193/final) · [Recovery gate](package-review.en.md)

## Check your reasoning

Use the [case notebook](case-notebook.en.md) to record your answers and apply its educational rubric. A strong answer does not need to be certain: it needs to state a bounded finding, explain uncertainty, and avoid unsupported changes. This is training in reasoning, not a physical validation, security certification or incident response result.

[Return to six beginner lessons](practical-cases.en.md) · [Home](../README.md) · [Sources](sources.en.md)
