# Compare official packages without installing them

[Español](package-review.es.md) · [Home](../README.md) · [Tools](tools.en.md)

**Time:** 15–20 minutes. Read-only review of the target identity, advisory, downloaded file and available verification metadata. No installation, flashing, execution or physical reading of internal chips.

<picture>
  <source media="(max-width: 979px)" srcset="../media/package-boundary.compact.en.svg">
  <img src="../media/package-boundary.en.svg" alt="Downloaded package versus installed firmware">
</picture>

[Open full-size illustration](../media/package-boundary.en.svg)

## 1. Match the exact device first

1. From [Windows](windows-review.en.md) or [Linux/Pi](linux-pi-review.en.md), note manufacturer, model, revision and OS-reported firmware version.
2. Go to the manufacturer's genuine support site independently. Locate the exact model and applicable revision, distinguish OEM vs retail versions, firmware vs ordinary drivers, stable vs beta and advisory vs release date.
3. Record the advisory URL, date, exact release, supported target and reason for reviewing it. Do not interpret newer as necessarily applicable.
4. If the vendor publishes a checksum or signature, find its official instructions and confirm the artifact covered (archive, executable, capsule or extracted image). Do not obtain an image from an unknown forum or generic firmware collection.

## 2. Check only a locally held ordinary file

You do not need a real firmware image to learn the procedure. Use two harmless text copies under a practice directory, then modify one with a text editor. This checks file bytes only.

Windows PowerShell:
```powershell
Get-Command Get-FileHash -ErrorAction SilentlyContinue
Get-FileHash -Algorithm SHA256 -LiteralPath '.\practice.txt'
```

Linux:
```sh
command -v sha256sum
sha256sum -- practice.txt
```

Run the hash command only after verifying it exists and the specific file is present. A missing file/tool is unknown. Use the same hash algorithm and exact artifact if comparing with the manufacturer's published reference. Ignore case of the hexadecimal representation, not differences in the bytes. [Get-FileHash](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.utility/get-filehash) · [GNU sha2 utilities](https://www.gnu.org/software/coreutils/manual/html_node/sha2-utilities.html).

| Result | Next step |
| --- | --- |
| Exact model and comparable digest agree | Record **downloaded file matches reference**; not proof of installed integrity. |
| Digest does not match | Stop. Do not execute/install; check official artifact and reference scope. |
| No authoritative digest/signature | Mark verification unavailable; do not make up a reference. |
| Signature verification failed or wrong signer | Stop; consult official support. |

An attacker who can replace both file and checksum can defeat a same-source hash check. A cryptographic signature adds authenticity only if its trusted key/signer, validation procedure and scope are independently correct. A valid package still does not authorize applying firmware to a mismatched model.

## 3. Recovery gate (not an update procedure)

<picture>
  <source media="(max-width: 979px)" srcset="../media/recovery.compact.en.svg">
  <img src="../media/recovery.en.svg" alt="Decision path: no automatic firmware changes">
</picture>

[Open full-size illustration](../media/recovery.en.svg)

- Is there a verified reason to update, a model-specific official procedure and applicable support?
- Are important files backed up, recovery access confirmed and device-specific rollback/recovery options understood? Firmware rollback may be restricted or unavailable.
- Can a qualified person help if the device will not boot? Would changes affect encryption recovery or a managed computer?

If any response is unknown, stop. Don't change firmware configuration, clear TPM, downgrade or perform forced writes on the basis of an inventory or hash. If you have credible evidence of an active compromise, preserve evidence and seek an appropriate specialist from a trusted device; blind reflashing can destroy evidence or make a device unbootable.

The conceptual framework is [NIST SP 800-193 — Platform Firmware Resiliency Guidelines](https://csrc.nist.gov/pubs/sp/800/193/final): protect against unauthorized changes, detect changes, and recover securely. FIB does not certify conformance or implement those mechanisms.

[Home](../README.md) · [Sources](sources.en.md)
