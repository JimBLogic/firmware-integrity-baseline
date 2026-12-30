# Herramientas: qué aportan y qué no

[English](tools.en.md) · [Inicio](../README.es.md)

No instales todo. La ruta básica utiliza herramientas integradas. Descarga opcionales únicamente desde el autor o repositorios oficiales de tu distribución, revisando licencia, mantenimiento, permisos y documentación. La disponibilidad de código no demuestra seguridad. No se recomienda ningún servicio de escaneo externo ni se suben archivos reales.

| Necesidad | Fuente oficial | Modelo | Qué demuestra y límites |
| --- | --- | --- | --- |
| Inventario Windows | [Información del sistema (msinfo32, EN)](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/msinfo32) | Incluido en Windows, propietario | Modelo y modo BIOS declarados. |
| Campos de componentes Windows | [Consultas CIM de PowerShell](https://learn.microsoft.com/es-es/powershell/scripting/samples/collecting-information-about-computers) | PowerShell incluido en Windows | Consultas CIM acotadas; controlador no es VBIOS. |
| Protección de arranque | [Seguridad del dispositivo en Windows (EN)](https://learn.microsoft.com/en-us/windows/security/threat-protection/device-guard/memory-integrity) | Incluido en Windows | Configuración, no atestación. |
| Utilidad de GPU del fabricante | [Interfaz de gestión NVIDIA (EN)](https://docs.nvidia.com/deploy/nvidia-smi/) | Utilidad gratuita para equipos NVIDIA compatibles, propietaria | Versión opcional; sin reinicio, flasheo ni lectura física. |
| Diagnóstico de almacenamiento | [smartmontools (EN)](https://www.smartmontools.org/) | Gratuito y abierto, GPL-2.0-o-posterior | Indicadores de salud/revisión; puede incluir series. No diagnostica firmware. |
| Entorno Linux | [Referencia systemd-detect-virt (EN)](https://github.com/systemd/systemd/blob/main/man/systemd-detect-virt.xml) | Componente systemd de código abierto | Un invitado detectado no prueba nada del anfitrión físico. |
| Estado UEFI | [Manual mokutil de Debian (EN)](https://manpages.debian.org/bookworm/mokutil/mokutil.1.en.html) | Paquete gratuito y abierto | Solo estado; nunca modificar inscripción de claves. |
| Metadatos de soporte | [Proyecto fwupd (EN)](https://github.com/fwupd/fwupd) | Servicio/cliente de código abierto | Solo dispositivos admitidos; limita su uso a observación. |
| Metadatos firmware | [Documentación LVFS (EN)](https://lvfs.readthedocs.io/en/latest/) | Servicio de firmware de fabricantes | Comprueba dispositivo y versión aplicable, no verificación de ROM. |
| Cargador de Raspberry Pi | [Documentación de hardware Raspberry Pi (EN)](https://www.raspberrypi.com/documentation/computers/raspberry-pi.html) | Documentación del fabricante y herramientas del SO | Según modelo; solo consultas. |
| Comparación de archivos | [Get-FileHash](https://learn.microsoft.com/es-es/powershell/module/microsoft.powershell.utility/get-filehash) | Integrado Windows | Hash de archivo, no firmware instalado. |
| Comparación de archivos | [Utilidades SHA-2 de GNU (EN)](https://www.gnu.org/software/coreutils/manual/html_node/sha2-utilities.html) | GNU coreutils, gratuito/código abierto | Hash SHA-256 de archivo. |

## Avanzado: por qué no ofrecemos un botón de reparación

La lectura física de memoria flash, la validación de registros de arranque medido/atestación remota y la reparación de firmware requieren herramientas y conocimientos específicos, autorización y una referencia fiable. No se incluyen instrucciones de lectura física, acceso a secretos, desbloqueo, escritura o flasheo. Un PCR no es el hash bruto de toda la BIOS; una firma de un paquete no prueba qué bytes están instalados. Consulta la documentación del fabricante o un profesional.

[NIST SP 800-193 — resiliencia de firmware (EN)](https://csrc.nist.gov/pubs/sp/800/193/final) · [Uso del TPM en Windows (EN)](https://learn.microsoft.com/en-us/windows/security/information-protection/tpm/how-windows-uses-the-tpm) · [Documentación LVFS (EN)](https://lvfs.readthedocs.io/en/latest/)
