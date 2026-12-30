# Debian and Raspberry Pi: identify the scope

[Español](linux-pi-review.es.md) · [Home](../README.md) · [Tools](tools.en.md)

**Time:** 15–25 minutes. This is a manual review of what the operating system reports, not a native collector or firmware extraction tool. No root privileges are needed for the default steps.

## 1. Is this physical Linux?

<picture>
  <source media="(max-width: 979px)" srcset="../media/scope.compact.en.svg">
  <img src="../media/scope.en.svg" alt="Physical Linux, WSL and containers">
</picture>

[Open full-size illustration](../media/scope.en.svg)

Before opening a shell, know whether you are on a native Linux installation, a VM, WSL or a container. If available, use:

```sh
command -v systemd-detect-virt
systemd-detect-virt
uname -m
```

A detected guest/container describes its own view. Even `none` is not independent proof of bare metal; use your installation context. **WSL2 is a managed VM:** to review the Windows host, use [Windows instructions](windows-review.en.md). [systemd-detect-virt reference](https://github.com/systemd/systemd/blob/main/man/systemd-detect-virt.xml) · [WSL version comparison](https://learn.microsoft.com/en-us/windows/wsl/compare-versions/).

## 2. Native Debian: firmware and storage observations

For a native PC, the kernel may expose SMBIOS/DMI information; read only individual files if present, not the entire directory (which may include serials/UUIDs).

```sh
for field in sys_vendor product_name board_vendor board_name board_version bios_version; do
  path="/sys/class/dmi/id/$field"
  if [ -r "$path" ]; then
    printf '%s: ' "$field"
    cat "$path"
  else
    printf '%s: unknown\n' "$field"
  fi
done
```

This reports what the current kernel exposes; blank values are unknown. It does not read raw flash. [Linux kernel DMI sysfs implementation](https://github.com/torvalds/linux/blob/master/drivers/firmware/dmi-id.c).

Check `command -v lsblk` first. If present:

```sh
lsblk -d -o NAME,TYPE,MODEL,REV
```

Some kernels/versions don't support REV or cannot supply a revision. Consult `lsblk --help` or record unknown; don't substitute a serial number. [Debian lsblk manual](https://manpages.debian.org/bookworm/util-linux/lsblk.8).

## 3. Boot configuration (not a trust verdict)

```sh
if [ -d /sys/firmware/efi ]; then
  printf 'EFI interface visible\n'
else
  printf 'EFI interface not visible; scope unknown\n'
fi
command -v mokutil
```

If mokutil is present on a supported UEFI Linux PC, the read-only status check is:

```sh
mokutil --sb-state
```

Do not enroll/remove keys or modify EFI variables. The absence of an EFI interface may be expected in a container, VM, BIOS-mode PC or Raspberry Pi; never equate it with an infection. [Debian mokutil manual](https://manpages.debian.org/bookworm/mokutil/mokutil.1.en.html).

## 4. fwupd / LVFS (optional, local status only)

<picture>
  <source media="(max-width: 979px)" srcset="../media/linux-tools.compact.en.svg">
  <img src="../media/linux-tools.en.svg" alt="fwupd device review and limits">
</picture>

[Open full-size illustration](../media/linux-tools.en.svg)

Check `command -v fwupdmgr`. If it is installed, optionally view device information locally:

```sh
fwupdmgr get-devices
```

Do not upload the entire output: it may include unique device IDs. Do not install a daemon or refresh metadata automatically just to remove unknowns. Supported devices, version formats and available firmware depend on the platform and configured remote. An empty list does not establish health or full coverage. Review the [fwupdmgr command reference](https://github.com/fwupd/fwupd/blob/main/src/fwupdmgr.md) and [LVFS documentation](https://lvfs.readthedocs.io/en/latest/). Actual updates and security-attribute changes are out of scope.

## 5. Native Raspberry Pi OS

When using a Raspberry Pi, confirm the exact board model. A Pi can lack PC-style SMBIOS/UEFI information; missing DMI is not a failure.

```sh
if [ -r /proc/device-tree/model ]; then
  tr -d '\000' < /proc/device-tree/model
  printf '\n'
fi
command -v vcgencmd
```

On an applicable EEPROM-bootloader model, if `vcgencmd` exists:

```sh
vcgencmd bootloader_version
```

If unsupported or inaccessible, log unknown; never update EEPROM just to make the test pass. These are reported version/model observations, not a raw EEPROM measurement. Board-specific recovery and maintenance must follow the [Raspberry Pi hardware documentation](https://www.raspberrypi.com/documentation/computers/raspberry-pi.html); this guide does not execute them.

Record only model/version/status and source, not MAC, serials, complete device IDs, configuration dumps or account information. [Local worksheet](worksheet.en.md).

[Home](../README.md) · [Sources](sources.en.md)
