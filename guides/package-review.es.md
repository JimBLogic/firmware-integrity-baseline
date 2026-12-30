# Comparar paquetes oficiales sin instalarlos

[English](package-review.en.md) · [Inicio](../README.es.md) · [Herramientas](tools.es.md)

**Tiempo:** 15–20 minutos. Revisión de solo lectura de identidad, aviso, archivo descargado y metadatos disponibles de verificación. Sin instalación, flasheo, ejecución ni lectura física de chips internos.

<picture>
  <source media="(max-width: 979px)" srcset="../media/package-boundary.compact.es.svg">
  <img src="../media/package-boundary.es.svg" alt="Paquete descargado frente a firmware instalado">
</picture>

[Ver ilustración a tamaño completo](../media/package-boundary.es.svg)

## 1. Identifica antes el dispositivo exacto

1. Desde [Windows](windows-review.es.md) o [Linux/Pi](linux-pi-review.es.md), anota fabricante, modelo, revisión y versión de firmware declarada por el sistema.
2. Abre de forma independiente la web auténtica de soporte del fabricante. Localiza modelo y revisión aplicables; distingue equipo premontado frente a modelo comercial, firmware frente a controladores, estable frente a beta y aviso frente a fecha de lanzamiento.
3. Registra URL, fecha, versión exacta, dispositivo admitido y motivo de revisión. Una versión más nueva no es necesariamente aplicable.
4. Si el fabricante publica un hash o firma, localiza sus instrucciones oficiales y confirma qué objeto se verifica (archivo comprimido, ejecutable, cápsula o imagen extraída). No obtengas una imagen de un foro desconocido o colección genérica de firmware.

## 2. Comprueba únicamente un archivo ordinario local

No necesitas una imagen real de firmware para aprender. Usa dos copias de texto inocuo en una carpeta de práctica y modifica una con un editor. Solo compruebas bytes de archivos.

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

Ejecuta el comando de hash solo tras verificar que existe y que el archivo concreto está presente. Si falta un archivo o herramienta, registra desconocido. Utiliza el mismo algoritmo y exactamente el mismo objeto al comparar con la referencia publicada por el fabricante. No importa la combinación de mayúsculas y minúsculas de la representación hexadecimal, pero sí que los bytes coincidan. [Get-FileHash](https://learn.microsoft.com/es-es/powershell/module/microsoft.powershell.utility/get-filehash) · [Utilidades SHA-2 de GNU (EN)](https://www.gnu.org/software/coreutils/manual/html_node/sha2-utilities.html).

| Resultado | Siguiente paso |
| --- | --- |
| Modelo exacto y hash comparable coinciden | Registra **archivo descargado coincide con referencia**; no prueba integridad instalada. |
| El hash no coincide | Detente. No ejecutes ni instales; comprueba el objeto y ámbito de referencia oficiales. |
| Sin hash ni firma fiable | Marca verificación no disponible; no inventes una referencia. |
| Firma no válida o firmante incorrecto | Detente; consulta el soporte oficial. |

Un atacante que pueda cambiar el archivo y el hash de referencia puede vencer la comprobación si procede de la misma fuente. Una firma añade autenticidad solo si son correctos la clave/firmante de confianza, el procedimiento y el ámbito. Que un paquete sea válido no autoriza a aplicarlo a un modelo incompatible.

## 3. Condiciones de recuperación (no es un procedimiento de actualización)

<picture>
  <source media="(max-width: 979px)" srcset="../media/recovery.compact.es.svg">
  <img src="../media/recovery.es.svg" alt="Árbol de decisión: sin alteraciones automáticas del firmware">
</picture>

[Ver ilustración a tamaño completo](../media/recovery.es.svg)

- ¿Hay un motivo comprobado para actualizar, un procedimiento oficial específico del modelo y soporte aplicable?
- ¿Están los archivos importantes copiados, el acceso de recuperación confirmado y se conocen las opciones de recuperación/reversión del dispositivo? La reversión de firmware puede estar restringida o no existir.
- ¿Puede ayudarte una persona cualificada si no arranca? ¿Afectarían los cambios a la recuperación del cifrado o a un equipo gestionado?

Si alguna respuesta es desconocida, detente. No cambies configuración de firmware, borres TPM, bajes de versión ni hagas escrituras forzadas basándote en un inventario o hash. Si hay indicios fiables de compromiso activo, conserva evidencias y busca un especialista desde un equipo fiable; reflashear a ciegas puede destruir evidencias o dejar el dispositivo sin arrancar.

El marco conceptual es [NIST SP 800-193 — resiliencia de firmware (EN)](https://csrc.nist.gov/pubs/sp/800/193/final): proteger contra cambios no autorizados, detectar cambios y recuperar de forma segura. FIB no certifica el cumplimiento ni implementa esos mecanismos.

[Inicio](../README.es.md) · [Fuentes](sources.es.md)
