# Seis casos prácticos: piensa como un analista defensivo

[English](practical-cases.en.md) · [Inicio](../README.es.md) · [Introducción](intro.es.md)

**15–20 minutos · solo evidencia ficticia · sin instalaciones ni cambios en el dispositivo.**

¿Sabes distinguir una observación útil de una prueba concluyente? En cada caso, lee la ficha de evidencia, elige una decisión y comprueba el razonamiento. Los ejemplos son inventados: no representan dispositivos reales, versiones reales de fabricantes ni resultados de pruebas físicas. Identificamos los seis ejercicios de razonamiento como LESSON-01–06; complementan las pruebas automatizadas CASE-01–06, pero utilizan evidencia y numeración separadas (por ejemplo, LESSON-04 trata de Raspberry Pi, no del CASE-04 del laboratorio).

¿Los términos son nuevos para ti? El **firmware** es el programa interno de una pieza; el **ámbito** indica de qué equipo o entorno procede un dato. Consulta BIOS, UEFI, TPM, WSL2 y EEPROM en el [glosario](glossary.es.md) o empieza por la [introducción de tres minutos](intro.es.md).

## Empieza por tres preguntas

![Árbol de decisión: los ámbitos distintos no son comparables; si falta un valor en ámbitos comparables, sigue siendo desconocido; compara solo valores conocidos. Coincidencia no implica autenticación.](../media/practical-decision.es.svg)

[Abrir ilustración a tamaño completo](../media/practical-decision.es.svg) · Diagrama conceptual, no una captura del dispositivo.

1. **¿Qué se ha observado realmente?** Identifica tanto el valor como su procedencia.
2. **¿Se puede comparar esta evidencia?** Comprueba que ambas observaciones se refieren al mismo dispositivo, componente, método y ámbito.
3. **¿Cuál es la siguiente decisión más segura?** Registra lo que sigue siendo incierto; no conviertas la incertidumbre en un diagnóstico.

| Decisión | Significado |
| --- | --- |
| Observado | Hay un valor comunicado, sin autenticar de forma independiente. |
| Revisar | Una discrepancia o carencia de evidencia requiere contexto. |
| No comparable | Las observaciones no abarcan lo mismo. |
| Desconocido | La evidencia falta o resulta insuficiente. |
| Detener / derivar | No continuar con la actuación propuesta; buscar ayuda cualificada u orientación de una fuente autorizada. |

## LESSON-01 · Windows: dos protecciones figuran como activas

**Situación:** Una persona quiere saber si están activas las protecciones de arranque de su ordenador.

| Ficha de evidencia ficticia | Observación comunicada |
| --- | --- |
| Información del sistema, Windows | Modo de BIOS: UEFI; Estado de arranque seguro: Activado |
| Panel de administración del TPM de Windows | TPM listo para usar |
| Mediciones independientes del hardware | No aportadas |

**Elige:** A. Firmware certificado como limpio; B. Configuración comunicada observada; C. No hay conclusión de ningún tipo.

<details>
<summary>Respuesta y razonamiento</summary>

**B · Observado.** Registra las dos protecciones comunicadas sin certificar el dispositivo. Ambas aportan información útil sobre la configuración, pero ninguna demuestra la autenticidad de todos los componentes de firmware ni descarta un compromiso. Faltan una medición independiente y una referencia de confianza. El siguiente paso seguro es conservar el registro limitado como referencia inicial, no cambiar ajustes de arranque.

</details>

Más información: [Revisión de Windows](windows-review.es.md), [Información del sistema](https://learn.microsoft.com/es-es/windows-server/administration/windows-commands/msinfo32) y [Arranque seguro y de confianza de Windows](https://learn.microsoft.com/es-es/windows/security/operating-system-security/system-security/trusted-boot).

## LESSON-02 · Dos versiones comunicadas del firmware difieren

**Situación:** Dos informes ficticios con fecha se refieren al mismo dispositivo físico ficticio y revisión de placa, y emplean el mismo método de inventario del sistema operativo. La persona cree que pudo haber un mantenimiento, pero no dispone de un registro.

| Informe anterior | Informe posterior |
| --- | --- |
| Placa Example-A rev. 1 · Firmware 1.04 | Placa Example-A rev. 1 · Firmware 1.05 |
| Comunicado por el sistema operativo | Comunicado por el sistema operativo |

**Elige:** A. El ordenador está infectado; B. El valor difiere y requiere contexto; C. La versión más reciente está garantizada como auténtica.

<details>
<summary>Respuesta y razonamiento</summary>

**B · Revisar.** Es un cambio comparable de la versión comunicada. Podría deberse a un mantenimiento previsto o a una diferencia de notificación, entre otras explicaciones; no prueba una escritura no autorizada. Registra la fecha, el modelo exacto, el método y la incertidumbre. Consulta las indicaciones del fabricante localizadas de forma independiente y el historial de mantenimiento. No instales nada como parte del ejercicio.

</details>

Más información: [Procedencia de paquetes](package-review.es.md) y [NIST SP 800-193 — directrices de resiliencia del firmware de plataforma (inglés)](https://csrc.nist.gov/pubs/sp/800/193/final).

## LESSON-03 · Debian no informa sobre el firmware del equipo Windows anfitrión

**Situación:** Una persona ejecuta Debian dentro de WSL2. El entorno invitado no expone una interfaz EFI de PC. Otro informe en Windows comunica que el arranque seguro está activado.

| Evidencia A | Evidencia B |
| --- | --- |
| Invitado WSL2; interfaz EFI no visible | Windows anfitrión; arranque seguro comunicado como activo |
| Ámbito del invitado | Ámbito comunicado por el sistema anfitrión |

**Elige:** A. Ha fallado la protección del anfitrión; B. La contradicción demuestra una manipulación; C. Los registros abarcan ámbitos distintos.

<details>
<summary>Respuesta y razonamiento</summary>

**C · No comparable.** La falta de una interfaz EFI en el invitado no contradice el estado de arranque seguro comunicado por el anfitrión. Ningún registro autentica el firmware físico. Conserva por separado el estado observado del anfitrión y la visibilidad limitada del invitado. El siguiente paso seguro en una revisión real y autorizada es utilizar la vía adecuada del anfitrión, sin cambiar ajustes solo para obtener un valor.

</details>

Más información: [Revisión de Linux y Pi](linux-pi-review.es.md) y [Comparación de versiones de WSL de Microsoft](https://learn.microsoft.com/es-es/windows/wsl/compare-versions).

## LESSON-04 · Raspberry Pi: falta una versión

**Situación:** El inventario ficticio identifica una Raspberry Pi 4 Model B; no se dispone de la revisión de placa ni de la versión del cargador de arranque EEPROM en la evidencia aportada.

| Ficha de evidencia ficticia | Observación |
| --- | --- |
| Modelo | Raspberry Pi 4 Model B |
| Revisión de placa | No registrada |
| Versión del cargador de arranque EEPROM | No disponible |

**Elige:** A. Desconocido; B. Tratar la ausencia de versión como cero; C. Tratarla como prueba de infección.

<details>
<summary>Respuesta y razonamiento</summary>

**A · Desconocido.** El modelo y la ausencia de revisión y versión son hechos distintos. No todos los sistemas exponen los mismos campos de firmware y la falta de un valor no demuestra un fallo ni seguridad. Consulta la [documentación oficial específica del modelo (inglés)](https://www.raspberrypi.com/documentation/computers/raspberry-pi.html) antes de considerar un mantenimiento. Comparar la BIOS de un PC no equivale a comprobar la integridad de una EEPROM.

</details>

Más información: [Revisión de Linux y Pi](linux-pi-review.es.md).

## LESSON-05 · Un paquete descargado: ¿coincidencia, diferencia o falta de referencia?

**Situación:** Una persona compara un archivo inocuo ficticio con una referencia ficticia del fabricante. Cada fila es un supuesto separado, no una descarga real de firmware. Estas etiquetas no representan los valores hash completos.

| Supuesto | Evidencia | Elige |
| --- | --- | --- |
| 5A | Artefacto exacto esperado, referencia SHA-256 de confianza obtenida de forma independiente; el hash coincide | ¿Registrar coincidencia / Instalar ya? |
| 5B | Referencia SHA-256 comparable; el hash difiere | ¿Registrar discrepancia y detenerse / Instalar igualmente? |
| 5C | No hay referencia autorizada disponible | ¿Registrar desconocido / Asumir validez? |

<details>
<summary>Respuestas y razonamiento</summary>

- **5A · Observado:** el hash del archivo coincide con la referencia indicada. Esto no demuestra que el paquete esté instalado, que cualquier referencia sea fiable ni que actualizar sea adecuado.
- **5B · Detener / derivar:** no ejecutar ni instalar. Determina si se seleccionaron el artefacto y la referencia correctos; consulta la fuente oficial o su servicio de asistencia.
- **5C · Desconocido:** nunca inventes una referencia ni conviertas silenciosamente su ausencia en una coincidencia. Si no puede establecerse una verificación autorizada, la decisión sigue sin resolverse.

Ninguno de estos resultados autentica el firmware instalado. Una firma, cuando está disponible, tiene sus propios requisitos de firmante de confianza, ámbito y validación.

</details>

Más información: [Guía de procedencia y hash de paquetes](package-review.es.md), [Get-FileHash de PowerShell](https://learn.microsoft.com/es-es/powershell/module/microsoft.powershell.utility/get-filehash) y [Utilidades SHA-2 de GNU (inglés)](https://www.gnu.org/software/coreutils/manual/html_node/sha2-utilities.html).

## LESSON-06 · La recuperación no está preparada

**Situación:** Un aviso hipotético podría afectar a un ordenador, pero la revisión del hardware es incierta. Se desconoce el estado de las copias de seguridad y no se ha confirmado el acceso a la clave de recuperación. No se aporta ningún indicio independiente y creíble de compromiso.

| Requisito previo | Estado |
| --- | --- |
| Coincidencia exacta del hardware con el aviso | Desconocido |
| Copia de seguridad recuperable | Desconocido |
| Acceso de recuperación del cifrado, si procede | No confirmado |

**Elige:** A. Aplicar el paquete y confiar en que todo salga bien; B. Detenerse y establecer los requisitos pendientes; C. Dar todos los requisitos por cumplidos sin comprobarlos.

<details>
<summary>Respuesta y razonamiento</summary>

**B · Detener / derivar.** Ninguno de los requisitos pendientes autoriza un cambio de hardware o firmware. Para un mantenimiento ordinario, consulta con el servicio oficial y establece por separado las medidas de recuperación. Si hay indicios creíbles de compromiso, conserva la evidencia y contacta con un especialista adecuado desde un dispositivo de confianza; no improvises una reparación. Nunca envíes una clave de recuperación, número de serie o captura completa a una incidencia pública.

</details>

Más información: [Condiciones de recuperación](package-review.es.md) y [Guía de recuperación de BitLocker de Microsoft](https://support.microsoft.com/es-es/windows/security/encryption/find-your-bitlocker-recovery-key).

![Límites de la evidencia: un control comunicado como activo no es un examen del firmware; un hash coincidente no es el firmware instalado; si se desconoce el acceso de recuperación, hay que detenerse.](../media/practical-evidence.es.svg)

[Abrir ilustración a tamaño completo](../media/practical-evidence.es.svg) · Resumen conceptual de LESSON-01, LESSON-05 y LESSON-06.

## Avanzado · registra el razonamiento, no una puntuación de seguridad

Utiliza este ejemplo formativo ficticio como modelo para tus propias notas; no se trata de un incidente real.

| Campo | Ejemplo de LESSON-02 |
| --- | --- |
| Observación y ámbito | Versión comunicada 1.04 → 1.05; misma placa ficticia y método de inventario del sistema operativo |
| Decisión | Revisar; cambio comunicado comparable |
| Qué no se ha establecido | Causa, autenticidad y contenido del firmware instalado |
| Siguiente paso seguro | Consultar las indicaciones oficiales específicas del modelo y el historial de mantenimiento |
| Evidencia que conservar | Registros fechados ficticios y notas de referencia |
| Actuación realizada en el dispositivo | Ninguna |

No adjuntes identificadores reales de dispositivos ni registros sensibles al repositorio. Prueba el [cuaderno de casos](case-notebook.es.md) con los ejercicios ficticios; usa una [hoja de trabajo](worksheet.es.md) privada y local para un equipo autorizado. Si un método resulta inaccesible, conserva el estado desconocido en vez de tratarlo como un fallo que deba eludirse.

¿Quieres reproducir pruebas de software? El [laboratorio sintético de casos fijos](../experiments/practical-cases/README.es.md) y el [experimento de comparación](../experiments/synthetic-comparison/README.es.md) se limitan a supuestos ficticios. Sus pruebas superadas demuestran el comportamiento del software, no hallazgos en dispositivos físicos. La validación nativa en Windows, Debian y Raspberry Pi sigue pendiente salvo que se registre por separado con evidencia.

**¿Quieres profundizar?** [Cuatro retos de razonamiento avanzado](case-challenges.es.md) plantean ámbitos distintos, componentes mal identificados y límites de recuperación.

[Inicio](../README.es.md) · [Fuentes](sources.es.md) · [Glosario](glossary.es.md)
