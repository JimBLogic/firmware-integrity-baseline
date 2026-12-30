# Windows 11: identificar y observar

[English](windows-review.en.md) · [Inicio](../README.es.md) · [Herramientas](tools.es.md)

**Tiempo:** 15–25 minutos. Utiliza tu propio equipo Windows u otro expresamente autorizado. No necesitas instalar Python ni un detector de terceros para esta ruta. Todos los pasos son de observación.

## 1. Identifica el equipo y la placa base

[Ejemplo oficial de Información del sistema con modo BIOS UEFI y estado de Arranque seguro señalado (captura Microsoft Learn en inglés)](https://learn.microsoft.com/es-es/troubleshoot/windows-client/windows-security/enforcing-bitlocker-policies-by-using-intune-known-issues). El ejemplo del fabricante es de una versión anterior de Windows, no del equipo del lector; no se copia esa captura parcial.

Abre Inicio → escribe **Información del sistema** (o `msinfo32`) → Resumen del sistema. Revisa Fabricante y modelo del sistema, fabricante/producto/versión de placa base, versión y fecha de BIOS, modo de BIOS y estado de Arranque seguro. Los nombres pueden variar. Guarda modelo y revisión en privado; excluye nombre del equipo, números de serie, UUID y cuentas. [Documentación oficial de la herramienta (EN)](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/msinfo32).

Si dos campos discrepan, registra ambas fuentes y no adivines la revisión física de la placa. Un PC premontado puede requerir firmware específico del fabricante, aunque utilice una placa parecida a un modelo comercial.

## 2. TPM y Arranque seguro

<picture>
  <source media="(max-width: 979px)" srcset="../media/device-security.compact.es.svg">
  <img src="../media/device-security.es.svg" alt="Captura real de Seguridad del dispositivo; indicaciones externas">
</picture>

[Ver ilustración a tamaño completo](../media/device-security.es.svg)

*Captura oficial íntegra de Microsoft, sin modificar; las flechas están fuera del área original. Los estados de ejemplo no corresponden a tu equipo. Used with permission from Microsoft. [Fuente e instrucciones](https://support.microsoft.com/es-es/windows/security/windows-security/device-security-in-the-windows-security-app) · [Original sin anotaciones](https://support.microsoft.com/es-es/windows/media/device-security.png).*

Inicio → Seguridad de Windows → Seguridad del dispositivo. Las indicaciones numeradas corresponden a **1. Aislamiento del núcleo**, **2. Procesador de seguridad (TPM)** y **3. Arranque seguro**. Revisa Arranque seguro, Procesador de seguridad y Aislamiento del núcleo, si aparecen. Para consultar el TPM, busca **tpm.msc** en Inicio; anota la preparación y especificación declaradas si se muestran. No elijas Borrar TPM ni cambies claves o ajustes de firmware.

Que el TPM esté preparado o el Arranque seguro activo es un dato de configuración declarado, no una certificación de firmware limpio. Un estado desactivado o no compatible no diagnostica una infección. [Seguridad del dispositivo en Windows (EN)](https://learn.microsoft.com/en-us/windows/security/threat-protection/device-guard/memory-integrity) · [Arranque seguro de Windows (EN)](https://learn.microsoft.com/en-us/windows/security/operating-system-security/system-security/trusted-boot) · [Uso del TPM en Windows (EN)](https://learn.microsoft.com/en-us/windows/security/hardware-security/tpm/how-windows-uses-the-tpm).

## 3. GPU, discos y controladores son cosas distintas

Abre Administrador de dispositivos → Adaptadores de pantalla → adaptador correspondiente → Propiedades → Controlador. Anota solo modelo y versión del controlador. El controlador gráfico no es la VBIOS de la tarjeta. En almacenamiento, Unidades de disco → unidad correspondiente permite consultar su identidad; Windows puede exponer por separado la revisión de firmware.

<picture>
  <source media="(max-width: 979px)" srcset="../media/component-map.compact.es.svg">
  <img src="../media/component-map.es.svg" alt="Inventario de componentes: tipos de versión diferentes">
</picture>

[Ver ilustración a tamaño completo](../media/component-map.es.svg)

Si tienes una GPU de sobremesa, comprueba el fabricante exacto de la tarjeta, modelo y revisión; una tarjeta de un ensamblador puede diferir del diseño de referencia. Si la herramienta oficial muestra VBIOS, consérvala como campo separado. No descargues ni instales una VBIOS por coincidir el nombre del chip. [Win32_VideoController](https://learn.microsoft.com/es-es/windows/win32/cimwin32prov/win32-videocontroller) · [Win32_DiskDrive](https://learn.microsoft.com/es-es/windows/win32/cimwin32prov/win32-diskdrive).

## 4. PowerShell opcional (usuario estándar, local)

Abre **Windows PowerShell** desde Inicio, no CMD ni WSL. Comprueba primero que existe el comando. Si no está disponible o se deniega el acceso, detén esa comprobación y registra desconocido.

```powershell
Get-Command Get-CimInstance -ErrorAction SilentlyContinue
```

Si existe, ejecuta cada comando por separado:

```powershell
Get-CimInstance Win32_ComputerSystem | Select-Object Manufacturer,Model
Get-CimInstance Win32_BaseBoard | Select-Object Manufacturer,Product,Version
Get-CimInstance Win32_BIOS | Select-Object Manufacturer,SMBIOSBIOSVersion,ReleaseDate
Get-CimInstance Win32_VideoController | Select-Object Name,DriverVersion
Get-CimInstance Win32_DiskDrive | Select-Object Model,FirmwareRevision
```

Se seleccionan deliberadamente pocos campos declarados por el sistema. Algunos proveedores omiten o virtualizan valores. No exportes el objeto entero ni publiques los resultados. [Consultas CIM de PowerShell](https://learn.microsoft.com/es-es/powershell/scripting/samples/collecting-information-about-computers) · [Win32_BIOS](https://learn.microsoft.com/es-es/windows/win32/cimwin32prov/win32-bios) · [Win32_BaseBoard](https://learn.microsoft.com/es-es/windows/win32/cimwin32prov/win32-baseboard).

**Avanzado, consentimiento separado:** [Confirm-SecureBootUEFI (requiere administrador)](https://learn.microsoft.com/es-es/powershell/module/secureboot/confirm-securebootuefi) consulta Arranque seguro en solo lectura pero exige PowerShell como administrador. Utiliza primero la interfaz gráfica; no es necesario elevar privilegios solo para eliminar un desconocido. [Get-Tpm](https://learn.microsoft.com/powershell/module/trustedplatformmodule/get-tpm) (EN) puede mostrar el estado del TPM y otros metadatos; prioriza la interfaz gráfica y consulta únicamente su preparación, nunca lo borres ni inicialices. Una cadena de mediciones requiere un verificador y referencias apropiados, no un simple hash.

**Antes de cualquier decisión independiente de mantenimiento:** comprueba copias, métodos de recuperación (incluida la [Copia de la clave de recuperación de BitLocker](https://support.microsoft.com/es-es/windows/security/encryption/back-up-your-bitlocker-recovery-key) si procede) y documentación del fabricante. No reinicies hacia ajustes de firmware para modificarlos como parte de esta guía.

Siguiente: [Origen de paquetes y comprobación de hashes](package-review.es.md) · [Ficha local](worksheet.es.md).

[Inicio](../README.es.md) · [Fuentes](sources.es.md)
