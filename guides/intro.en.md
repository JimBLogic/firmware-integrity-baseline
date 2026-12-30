# What does this project do? For everyone

[Home](../README.md) · [Español](intro.es.md)

**Three-minute read. No installation or computer expertise needed.**

Want to learn by doing? [Solve fictional practical cases](practical-cases.en.md). No device access, terminal or configuration changes required.

Imagine buying a second-hand car. You can look at its dashboard, check
the model and consult its maintenance history. That helps you identify
things worth checking. It does not mean you know every part inside the engine.

Computers are similar. FIB organizes these checks; it does not promise that
a computer is free of viruses.

## What does it look at?

- What parts the computer reports: motherboard, processor, memory,
  graphics card and drives.
- Whether some startup protections are reported as on or off.
- Whether the manufacturer has relevant information for that exact model.
- Whether data cannot be checked using the available tools.

**Firmware** is the small internal program that makes many components work.
It is not the same thing as Windows or an application you install.

## A simple example

Suppose the computer reports a certain firmware version. You visit the
manufacturer's website and find a newer version.

| What you see | What it means |
| --- | --- |
| Older version | Review whether the manufacturer's notice applies. It does not prove infection. |
| Downloaded update file matches an official reference | You checked that downloaded file, not what is installed inside the computer. |
| Information cannot be read | **We do not know.** It does not mean the component is damaged or safe. |

The published demos use fictional data only. They do not update a component, erase your files, automatically ask for administrative privileges or diagnose your hardware or software.

## When can I use it, and when should I stop?

If the computer works normally, you can start by reviewing manufacturer guidance
on your own device. Do not change things you do not understand. Stop and
ask for help if unsure. You do not need to make every result positive.

If you have a credible infection alert, lose access to an account, or have
independent indications that something is wrong, do not improvise repairs.
Consult an appropriate specialist from a trusted device. FIB is not a
substitute for antivirus or a professional investigation.

## Three questions to check understanding

1. If a protection cannot be checked, does that mean there is a virus?
2. If a downloaded file is correct, do we know that file is installed
   inside the component?
3. Should the computer automatically be updated because an advisory appears?

<details>
<summary>Answers</summary>

No to all three. Some data can be unknown. A downloaded file and an installed
internal program are different. Any decision to update requires separate
review and authorization.

</details>

If you want to explore further, [see the conceptual diagrams](../README.md#visual-overview).
If you do not want to use a terminal, you do not need to run the lab:
understanding these differences is already useful.

## Choose your next step

- [Read practical cases without a terminal](practical-cases.en.md).
- [Try the optional fixed-case lab](../experiments/practical-cases/README.md).
- [Try the fictional comparison lab](../experiments/synthetic-comparison/README.md).

The exercises provide no evidence about your own computer. Native physical-device checks Q01–Q10 (Windows 11, Debian and Raspberry Pi) are still pending.

[Home](../README.md) · [Glossary](glossary.en.md)
