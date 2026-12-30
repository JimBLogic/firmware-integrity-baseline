# Debian y Raspberry Pi: identificar el ámbito

[English](linux-pi-review.en.md) · [Inicio](../README.es.md) · [Herramientas](tools.es.md)

**Tiempo:** 15–25 minutos. Revisión manual de datos declarados por el sistema operativo, no un colector nativo ni una herramienta de extracción de firmware. La ruta habitual no necesita privilegios de administrador.

## 1. ¿Es Linux físico?

<picture>
  <source media="(max-width: 979px)" srcset="../media/scope.compact.es.svg">
  <img src="../media/scope.es.svg" alt="Linux físico, WSL y contenedores">
</picture>

[Ver ilustración a tamaño completo](../media/scope.es.svg)

Antes de abrir la terminal, identifica si estás en Linux nativo, una máquina virtual, WSL o un contenedor. Si están disponibles, utiliza:

```sh
command -v systemd-detect-virt
systemd-detect-virt
uname -m
```

Un entorno invitado o contenedor describe su propia vista. Incluso `none` no es prueba independiente de hardware físico; utiliza el contexto de la instalación. **WSL2 es una máquina virtual gestionada:** para estudiar el anfitrión Windows, utiliza [la guía Windows](windows-review.es.md). [Referencia systemd-detect-virt (EN)](https://github.com/systemd/systemd/blob/main/man/systemd-detect-virt.xml) · [Comparativa WSL (EN)](https://learn.microsoft.com/en-us/windows/wsl/compare-versions/).

## 2. Debian nativo: observaciones de firmware y almacenamiento

En un PC nativo el kernel puede exponer datos SMBIOS/DMI; consulta solo archivos individuales cuando existan, nunca el directorio completo (puede contener números de serie y UUID).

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

Muestra lo que expone el kernel actual; los campos vacíos son desconocidos. No lee la memoria flash en bruto. [Implementación DMI en el kernel Linux (EN)](https://github.com/torvalds/linux/blob/master/drivers/firmware/dmi-id.c).

Comprueba primero `command -v lsblk`. Si existe:

```sh
lsblk -d -o NAME,TYPE,MODEL,REV
```

Algunas versiones no admiten REV o no pueden facilitar una revisión. Consulta `lsblk --help` o registra desconocido; no lo sustituyas por un número de serie. [Manual lsblk de Debian (EN)](https://manpages.debian.org/bookworm/util-linux/lsblk.8).

## 3. Configuración de arranque (no es un veredicto de confianza)

```sh
if [ -d /sys/firmware/efi ]; then
  printf 'EFI interface visible\n'
else
  printf 'EFI interface not visible; scope unknown\n'
fi
command -v mokutil
```

Si mokutil está instalado en un PC Linux UEFI compatible, consulta de solo lectura:

```sh
mokutil --sb-state
```

No inscribas ni quites claves ni modifiques variables EFI. Que falte la interfaz EFI puede ser normal en un contenedor, máquina virtual, PC en modo BIOS o Raspberry Pi; nunca lo equipares a una infección. [Manual mokutil de Debian (EN)](https://manpages.debian.org/bookworm/mokutil/mokutil.1.en.html).

## 4. fwupd / LVFS (opcional, estado local)

<picture>
  <source media="(max-width: 979px)" srcset="../media/linux-tools.compact.es.svg">
  <img src="../media/linux-tools.es.svg" alt="Revisión de dispositivos fwupd y sus límites">
</picture>

[Ver ilustración a tamaño completo](../media/linux-tools.es.svg)

Comprueba `command -v fwupdmgr`. Si está instalado, puedes consultar información de dispositivos en privado:

```sh
fwupdmgr get-devices
```

No publiques la salida completa: puede incluir identificadores únicos. No instales un servicio ni actualices metadatos automáticamente solo para quitar desconocidos. La cobertura, los formatos de versión y el firmware disponible dependen del equipo y repositorio configurado. Una lista vacía no demuestra salud ni cobertura completa. Consulta [Referencia fwupdmgr (EN)](https://github.com/fwupd/fwupd/blob/main/src/fwupdmgr.md) y [Documentación LVFS (EN)](https://lvfs.readthedocs.io/en/latest/). Las actualizaciones reales y cambios de atributos de seguridad quedan fuera.

## 5. Raspberry Pi OS nativo

En una Raspberry Pi confirma el modelo exacto de placa. Puede carecer de información SMBIOS/UEFI de PC; que falte DMI no es un fallo.

```sh
if [ -r /proc/device-tree/model ]; then
  tr -d '\000' < /proc/device-tree/model
  printf '\n'
fi
command -v vcgencmd
```

En un modelo aplicable con cargador de arranque EEPROM, si existe `vcgencmd`:

```sh
vcgencmd bootloader_version
```

Si no es compatible o accesible, anota desconocido; nunca actualices la EEPROM para superar la prueba. Son observaciones de versión/modelo declaradas, no medición de EEPROM en bruto. La recuperación y mantenimiento dependen de la placa y deben seguir la [Documentación de hardware Raspberry Pi (EN)](https://www.raspberrypi.com/documentation/computers/raspberry-pi.html); esta guía no los ejecuta.

Registra únicamente modelo/versión/estado y fuente; no MAC, números de serie, identificadores completos, volcado de configuración ni datos de cuenta. [Ficha local](worksheet.es.md).

[Inicio](../README.es.md) · [Fuentes](sources.es.md)
