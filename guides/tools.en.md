# Tools: what they do and do not establish

[Español](tools.es.md) · [Home](../README.md)

Do not install everything. The basic route uses built-in facilities. Obtain optional tools only from the author or official distro repositories, reviewing licensing, maintenance, privileges and documentation. Source availability does not prove security. No external scan services are recommended; no real files are uploaded.

| Need | Official source | Model | Evidence and limits |
| --- | --- | --- | --- |
| Windows inventory | [System Information (msinfo32)](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/msinfo32) | Included in Windows, proprietary | Reported platform model and BIOS mode. |
| Windows component fields | [PowerShell CIM queries](https://learn.microsoft.com/en-us/powershell/scripting/samples/collecting-information-about-computers) | Included Windows PowerShell | Narrow CIM queries; driver version is not VBIOS. |
| Boot protection | [Windows Device Security](https://learn.microsoft.com/en-us/windows/security/threat-protection/device-guard/memory-integrity) | Included in Windows | Configuration, not firmware attestation. |
| GPU vendor utility | [NVIDIA System Management Interface](https://docs.nvidia.com/deploy/nvidia-smi/) | Free utility for supported NVIDIA hardware, proprietary | Optional version information; no reset, flashing or raw reading. |
| Storage diagnostics | [smartmontools](https://www.smartmontools.org/) | Free/open source, GPL-2.0-or-later | Health/revision indicators; may include serials. Not a firmware verdict. |
| Linux environment | [systemd-detect-virt reference](https://github.com/systemd/systemd/blob/main/man/systemd-detect-virt.xml) | Open-source systemd component | Detected guest is not physical host evidence. |
| UEFI status | [Debian mokutil manual](https://manpages.debian.org/bookworm/mokutil/mokutil.1.en.html) | Free/open-source package | Only status in this guide; never modify key enrollment. |
| Vendor support metadata | [fwupd upstream](https://github.com/fwupd/fwupd) | Open-source daemon/client | Supported devices only. Some operations modify firmware; limit to listed observation. |
| Firmware metadata | [LVFS documentation](https://lvfs.readthedocs.io/en/latest/) | Vendor firmware service | Check applicable device and release, not independent ROM verification. |
| Pi bootloader | [Raspberry Pi hardware documentation](https://www.raspberrypi.com/documentation/computers/raspberry-pi.html) | Vendor documentation and OS tools | Model-specific; status queries only. |
| File comparison | [Get-FileHash](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.utility/get-filehash) | Windows built-in | Digest of file provided, not installed firmware. |
| File comparison | [GNU sha2 utilities](https://www.gnu.org/software/coreutils/manual/html_node/sha2-utilities.html) | GNU coreutils, free/open source | Standard SHA-256 file digest. |

## Advanced: why there is no repair button

Physical flash readback, validation of measured-boot records/remote attestation and firmware repair require specific tools, knowledge, authorization and trusted references. No physical acquisition, secret access, unlocking, write or flashing instructions are provided. A PCR is not the raw hash of the entire BIOS; a package signature does not establish which bytes are installed. Consult vendor documentation or a specialist.

[NIST SP 800-193 — Platform Firmware Resiliency Guidelines](https://csrc.nist.gov/pubs/sp/800/193/final) · [How Windows uses the TPM](https://learn.microsoft.com/en-us/windows/security/information-protection/tpm/how-windows-uses-the-tpm) · [LVFS documentation](https://lvfs.readthedocs.io/en/latest/)
