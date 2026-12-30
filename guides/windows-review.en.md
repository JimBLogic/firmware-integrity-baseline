# Windows 11: identify and observe

[Español](windows-review.es.md) · [Home](../README.md) · [Tools](tools.en.md)

**Time:** 15–25 minutes. Use your own Windows machine or an explicitly authorized one. There is no need to install Python or a third-party detector for this path. All steps below are observation only.

## 1. Find the system and motherboard

[Official System Information example highlighting BIOS mode and Secure Boot state (Microsoft Learn)](https://learn.microsoft.com/en-us/troubleshoot/windows-client/windows-security/enforcing-bitlocker-policies-by-using-intune-known-issues). The vendor example is from an earlier Windows version, not the reader's device; this partial screenshot is not copied.

Open Start → type **System Information** (or `msinfo32`) → System Summary. Review System Manufacturer, System Model, BaseBoard Manufacturer/Product/Version, BIOS Version/Date, BIOS Mode and Secure Boot State. Menu labels may vary. Record the model and revision locally; exclude computer name, serials, system UUID and account names. [Official tool documentation](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/msinfo32).

If two fields conflict, record both sources and do not guess the physical board revision. An OEM prebuilt PC can require OEM-specific firmware even if it uses a similar retail board.

## 2. TPM and Secure Boot

<picture>
  <source media="(max-width: 979px)" srcset="../media/device-security.compact.en.svg">
  <img src="../media/device-security.en.svg" alt="Actual Device security window with external callouts">
</picture>

[Open full-size illustration](../media/device-security.en.svg)

*Complete official Microsoft reference, unmodified; callouts are outside the original image. Example states are not your PC's status. Used with permission from Microsoft. [Source and instructions](https://support.microsoft.com/en-us/windows/security/windows-security/device-security-in-the-windows-security-app) · [Original screenshot](https://support.microsoft.com/en-us/windows/media/device-security.png).*

Start → Windows Security → Device security. The numbered callouts are **1. Core isolation**, **2. Security processor (TPM)** and **3. Secure Boot**. Review Secure Boot, Security processor and core isolation, where available. To inspect the TPM separately, search Start for **tpm.msc**; note the reported readiness/specification if visible. Do not select Clear TPM, change keys, or change firmware settings.

A TPM being ready or Secure Boot being on is a reported configuration fact, not a clean-firmware certificate. A disabled or unsupported value is not a diagnosis of infection. [Windows Device Security](https://learn.microsoft.com/en-us/windows/security/threat-protection/device-guard/memory-integrity) · [Windows Secure Boot and Trusted Boot](https://learn.microsoft.com/en-us/windows/security/operating-system-security/system-security/trusted-boot) · [How Windows uses the TPM](https://learn.microsoft.com/en-us/windows/security/hardware-security/tpm/how-windows-uses-the-tpm).

## 3. GPU, disks, and drivers are separate

Open Device Manager → Display adapters → relevant adapter → Properties → Driver. Write down only the driver version and model. A graphics driver is not the GPU board's VBIOS. For storage, Disk drives → relevant drive shows its identity; Windows may expose disk firmware revision separately.

<picture>
  <source media="(max-width: 979px)" srcset="../media/component-map.compact.en.svg">
  <img src="../media/component-map.en.svg" alt="Component inventory: different version types">
</picture>

[Open full-size illustration](../media/component-map.en.svg)

For a desktop GPU, check the exact card manufacturer and model/revision; a board partner's device may differ from a reference design. If your vendor tool shows VBIOS, keep that as a separate field. Do not download or install a VBIOS just because a GPU chip name matches. [Win32_VideoController](https://learn.microsoft.com/en-us/windows/win32/cimwin32prov/win32-videocontroller) · [Win32_DiskDrive](https://learn.microsoft.com/en-us/windows/win32/cimwin32prov/win32-diskdrive).

## 4. Optional PowerShell (standard user, locally)

Open **Windows PowerShell** from Start, not CMD or WSL. Check the command exists first. If it is unavailable or access denied, stop that check and record unknown.

```powershell
Get-Command Get-CimInstance -ErrorAction SilentlyContinue
```

If available, run each command separately:

```powershell
Get-CimInstance Win32_ComputerSystem | Select-Object Manufacturer,Model
Get-CimInstance Win32_BaseBoard | Select-Object Manufacturer,Product,Version
Get-CimInstance Win32_BIOS | Select-Object Manufacturer,SMBIOSBIOSVersion,ReleaseDate
Get-CimInstance Win32_VideoController | Select-Object Name,DriverVersion
Get-CimInstance Win32_DiskDrive | Select-Object Model,FirmwareRevision
```

These deliberately select a narrow subset of OS-reported fields. Some providers omit/virtualize values. Do not export the whole object or send the results here publicly. [PowerShell CIM queries](https://learn.microsoft.com/en-us/powershell/scripting/samples/collecting-information-about-computers) · [Win32_BIOS](https://learn.microsoft.com/en-us/windows/win32/cimwin32prov/win32-bios) · [Win32_BaseBoard](https://learn.microsoft.com/en-us/windows/win32/cimwin32prov/win32-baseboard).

**Advanced, separate consent:** [Confirm-SecureBootUEFI (requires admin)](https://learn.microsoft.com/en-us/powershell/module/secureboot/confirm-securebootuefi) is a read-only Secure Boot query but requires administrator-mode PowerShell. Use the GUI first; no escalation is required just to remove an unknown result. [Get-Tpm](https://learn.microsoft.com/powershell/module/trustedplatformmodule/get-tpm) can report TPM state, but may also expose additional metadata; prefer the GUI and only review readiness, never clear or initialize TPM. A measurement chain requires an appropriate verifier and reference, not a simple hash.

**Before any independent maintenance decision:** verify backups, recovery methods (including [Back up the BitLocker recovery key](https://support.microsoft.com/en-us/windows/security/encryption/back-up-your-bitlocker-recovery-key) if applicable) and manufacturer-specific documentation. Do not reboot into firmware settings to make changes as part of this guide.

Next: [Package provenance and digest checks](package-review.en.md) · [Local worksheet](worksheet.en.md).

[Home](../README.md) · [Sources](sources.en.md)
