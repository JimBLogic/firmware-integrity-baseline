# Cuaderno de casos: evidencias antes que conclusiones

[English](case-notebook.en.md) · [Inicio](../README.es.md) · [Lecciones prácticas](practical-cases.es.md) · [Laboratorio de casos fijos](../experiments/practical-cases/README.es.md) · [Ficha de revisión local](worksheet.es.md)

**15–20 minutos · solo evidencias ficticias.** Practica el razonamiento que necesita un analista defensivo júnior para explicar un hallazgo sin exagerar su alcance. Utiliza solo evidencia ficticia, no tu equipo personal. No se necesitan permisos de administrador, cambios en el equipo, actividad de red ni datos sensibles.

## Ficha para copiar

Elige una `LESSON` (sin terminal), un `CHALLENGE` (sin terminal) o un `CASE` (laboratorio opcional). Conserva su identificador exacto y completa una copia de esta ficha por ejercicio. Deja como desconocidos los campos inciertos. No copies registros, capturas, identificadores ni claves de recuperación reales. La revisión de un equipo físico requeriría un ámbito autorizado por separado y la [ficha de revisión local privada](worksheet.es.md).

| Campo | Tus notas |
| --- | --- |
| Identificador y ámbito ficticio (anfitrión, invitado, texto descargado) | |
| Observación anterior / posterior (si procede) | |
| Método de obtención y fuente/referencia | |
| ¿Son comparables? ¿Por qué? | |
| Hallazgo respaldado por la evidencia | |
| ¿Qué sigue siendo desconocido? | |
| Siguiente paso seguro y motivo | |
| Condición para detenerse o escalar | |

## Ejemplo resuelto — CASE-04

| Campo | Respuesta de ejemplo (ficticia) |
| --- | --- |
| Ámbito | Anterior: anfitrión físico ficticio; posterior: invitado ficticio. |
| Observación | Ambos declaran `fixture-v1.2.0`. |
| Método/fuente | Registros fijos de formación, método ficticio de información del sistema operativo. Sin lectura independiente del hardware ni referencia del fabricante. |
| ¿Son comparables? | No; ámbitos distintos aunque el texto sea idéntico. |
| Hallazgo respaldado | Coinciden los textos declarados, pero un invitado no sustituye la referencia del anfitrión físico. |
| Desconocido | Contenido del firmware instalado, autenticidad y configuración real del anfitrión. |
| Siguiente paso | Registrar la diferencia de ámbito; solicitar una observación autorizada del mismo ámbito si es necesario. |
| Detención/escalado | No deducir el estado del anfitrión físico ni modificar su configuración basándose en evidencias del invitado. Si persisten indicios creíbles sin resolver, acudir al soporte autorizado. |

La diferencia importa: [WSL 2 ejecuta un núcleo Linux dentro de una máquina virtual administrada](https://learn.microsoft.com/es-es/windows/wsl/compare-versions). En una revisión real, ni siquiera una versión declarada del mismo ámbito constituye una prueba independiente de autenticidad del firmware.

## Práctica de entrevista (60 segundos)

> Dos textos de versión de firmware son idénticos, pero uno procede de un invitado y el otro de un informe del anfitrión físico. Un compañero concluye que el firmware físico es auténtico. ¿Qué puedes demostrar, qué sigue siendo desconocido y cómo procederías?

Responde en cinco pasos: ámbito → evidencia → hallazgo respaldado → incertidumbre → siguiente paso seguro. Explica después por qué un hash coincidente de un archivo descargado no resolvería la cuestión del firmware instalado.

<details>
<summary>Ejemplo de respuesta en una entrevista</summary>

Los textos coinciden, pero proceden de ámbitos distintos. No puedo compararlos como referencia inicial de un equipo físico ni certificar el firmware. Registraría ambas fuentes, determinaría qué evidencia comparable y autorizada hace falta y derivaría cualquier indicio creíble aún sin resolver. Si el hash de un archivo descargado coincide, solo respalda su coincidencia con la referencia de ese archivo. Es mi razonamiento en un ejercicio ficticio, no un incidente real que haya gestionado.

</details>

## Rúbrica de autoevaluación (0–2 por criterio)

| Criterio | 0 | 1 | 2 |
| --- | --- | --- | --- |
| Ámbito | Ausente/incorrecto | Nombra el ámbito | Separa evidencias del anfitrión, invitado y archivo |
| Procedencia | Da por fiable cualquier valor | Nombra la fuente | Distingue los datos declarados de referencias independientes |
| Hallazgo | Afirma seguridad o compromiso sin prueba | Describe la observación | Limita la conclusión y explica la comparabilidad |
| Incertidumbre | Supone que la ausencia indica seguridad | Identifica una carencia | Explica qué evidencia falta y qué no puede deducir |
| Respuesta | Propone cambios peligrosos o injustificados | Sugiere revisar | Explica un paso seguro y una condición clara de detención |

**Es una rúbrica didáctica, no una puntuación de seguridad ni una acreditación profesional.** Cualquier actuación peligrosa o conclusión no respaldada debe corregirse antes de dar el ejercicio por completado, independientemente de la puntuación total. Una buena respuesta demuestra razonamiento, no una respuesta real a incidentes ni una verificación independiente de la integridad del firmware instalado.

Prueba los [retos de razonamiento avanzado](case-challenges.es.md) o continúa con la [revisión de Windows](windows-review.es.md), la [revisión de Linux/Pi](linux-pi-review.es.md) o la [revisión de paquetes](package-review.es.md). Esas guías tienen límites y requisitos propios; esta ficha no ha ejecutado ninguna prueba física. [Fuentes](sources.es.md).
