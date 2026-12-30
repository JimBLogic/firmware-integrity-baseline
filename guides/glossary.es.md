# Glosario: entender el resultado en castellano

[Inicio](../README.es.md) · [English](glossary.en.md)

Los comandos, claves JSON y valores en mayúsculas son identificadores
literales del programa. **No los traduzcas ni edites para cambiar un
resultado.** Esta página traduce su significado, no el formato de datos.

## Palabras que encontrarás

| Término | En lenguaje cotidiano |
| --- | --- |
| Hardware | Piezas físicas del ordenador. |
| Firmware | Programa interno que gobierna una pieza. |
| Driver / controlador | Programa que permite al sistema comunicarse con una pieza. |
| BIOS / UEFI | Firmware que ayuda a iniciar un PC compatible. |
| Secure Boot | Arranque seguro: política que restringe qué código puede arrancar. [Microsoft: arranque seguro y de confianza](https://learn.microsoft.com/es-es/windows/security/operating-system-security/system-security/trusted-boot). |
| TPM | Procesador/módulo de seguridad que protege ciertos datos y mediciones. [Microsoft: información general sobre TPM](https://learn.microsoft.com/es-es/windows/security/hardware-security/tpm/trusted-platform-module-overview). |
| OEM | Fabricante del equipo o pieza concreta. |
| Hash / digest SHA-256 | Huella digital de unos bytes; comparar dos huellas no demuestra procedencia. [Referencia de hashlib en Python](https://docs.python.org/es/3.12/library/hashlib.html). |
| Firma digital | Evidencia criptográfica sobre el contenido cubierto y su firmante, si se valida de forma apropiada. |
| Advisory | Aviso oficial de seguridad para un producto o versión. |
| Baseline | Informe inicial para comparar observaciones posteriores. |
| Atestación | Evaluación de evidencia autenticada frente a referencias y una política de confianza. FIB no la realiza. |
| WSL / VM | Entorno Linux dentro de Windows o máquina virtual; no equivale a consultar el firmware físico anfitrión. [Microsoft: comparación de versiones de WSL](https://learn.microsoft.com/es-es/windows/wsl/compare-versions). |
| Ámbito | El dispositivo y entorno al que se refiere un dato, como un PC anfitrión, una máquina virtual invitada o un archivo. |
| EEPROM | Memoria persistente regrabable; algunos modelos Raspberry Pi la usan para el cargador de arranque. [Documentación de hardware de Raspberry Pi](https://www.raspberrypi.com/documentation/computers/raspberry-pi.html) (EN). |
| VBIOS | Firmware de la tarjeta gráfica; no es el controlador gráfico del sistema operativo. [Revisión de GPU](windows-review.es.md). |
| Fixture | Dato ficticio preparado para una prueba. |
| Offline | Sin consultar servicios de red ni dispositivos reales en esta fase de pruebas. |
| JSON | Formato de texto estructurado de los informes; conserva sus campos literales. |

## Resultados de los laboratorios ficticios publicados

El [laboratorio de comparación](../experiments/synthetic-comparison/README.es.md) devuelve `equal`, `changed`, `unknown`, `incomparable`, `missing-earlier` o `missing-later`. Describen relaciones entre datos ficticios registrados, no el estado físico del firmware.

El [laboratorio de casos prácticos fijos](../experiments/practical-cases/README.es.md) utiliza los resultados siguientes. `CASE-05` incluye tres ejemplos de huellas; sigue siendo un solo caso.

| Valor literal | Significado |
| --- | --- |
| `reported_agreement` | Los datos comparables declarados coinciden. |
| `reported_difference` | Los datos comparables declarados difieren; hay que revisar el contexto. |
| `unknown` | No se dispone de un valor comparable. |
| `incomparable` | Los contextos de la evidencia difieren, aunque por casualidad coincidan los datos. |
| `training_digest_match` / `training_digest_mismatch` | Las huellas de textos fijos de formación coinciden / difieren. |
| `reference_missing` | No hay referencia con la que comparar. |
| `reported_difference_unresolved` | Diferencia declarada y alerta sin resolver; consultar a un especialista autorizado. |
| `NOT_VERIFIED` | El informe no verifica el firmware instalado. |

## Avanzado · vocabulario de la candidata de investigación no publicada

Se conservan los siguientes identificadores ilustrativos para interpretar el diseño de investigación anterior. **No** son el resultado de ninguno de los dos laboratorios públicos ni implican que se haya publicado un recolector nativo de dispositivos.

### Resultado inicial

| Texto literal | Lectura |
| --- | --- |
| `OBSERVED` | El SO comunicó un valor. No necesariamente está bien o mal. |
| `NOT_VERIFIED` | Falta evidencia; no se puede afirmar el estado. |
| `NOT_APPLICABLE` | La comprobación no aplica al ámbito indicado. |
| `MANUAL_REVIEW` | Hace falta revisión humana. |
| `ENABLED` / `DISABLED` | Activado / desactivado según la fuente. |
| `YES` / `NO` / `VISIBLE` | Sí / no / visible según la consulta y el ámbito. |
| `WINDOWS_OS_VIEW` | Vista del sistema Windows. No acredita integridad física. |
| `LINUX_OS_VIEW` | Vista genérica de Linux; no prueba que sea hardware físico. |
| `LINUX_GUEST_VIEW` | Vista del invitado detectado. |
| `WSL_HOST_NOT_ACCESSIBLE` / `CONTAINER_HOST_NOT_ACCESSIBLE` | No puede observarse el firmware físico anfitrión. |
| `NOT_AN_INTEGRITY_ATTESTATION` | Conclusión del informe: no es una atestación de integridad. |
| `VALID_SCHEMA_ASSERTIONS_ONLY` | La estructura del informe es válida; no se autentica su origen. |

Los campos `check`, `state`, `value`, `reason` significan comprobación,
estado, valor y motivo. `origin`, `scope`, `conclusion` son origen, ámbito y
conclusión. La vista del sistema y la identidad física no son lo mismo.

## Revisión y decisiones

| Texto literal | Lectura |
| --- | --- |
| `HOLD` | En espera: falta evidencia o hay contradicciones. |
| `REVIEW_CONFIGURATION` | Revisar configuración, no cambiarla automáticamente. |
| `UPDATE_CANDIDATE` | Las afirmaciones de la revisión cumplen la regla; no autoriza actualizar. |
| `REFER_TO_SPECIALIST` | Consultar a un especialista/OEM. |
| `NO_APPLICABLE_ADVISORY_IN_REVIEW` | El aviso concreto no aplica; no afirma ausencia de vulnerabilidades. |
| `SHA256_MATCH` / `SHA256_MISMATCH` | Huella aportada coincidente / discrepante. Una comparación se refiere al archivo aportado, no al firmware instalado. |
| `NO_DIGEST_PUBLISHED` | No existe una referencia publicada establecida en la revisión. |
| `OS_REPORTED` / `TRUNCATED` | Datos comunicados por el SO / listado limitado. |
| `NO_ROWS_REPORTED` / `NOT_REQUESTED` | Sin filas comunicadas / grupo no solicitado. |
| `NOT_EVALUATED` / `NOT_IN_COMPONENT_REVIEW` | No evaluado / fuera de la ficha revisada. |
| `VALID_REVIEW_ASSERTIONS_ONLY` | Reglas de la revisión satisfechas; no autentica la evidencia. |

### Plan avanzado

`privilege_guidance` indica orientación de privilegios, no permisos concedidos:
`STANDARD_FIRST` = usuario normal primero, `STANDARD_ONLY` = solo normal,
`MANUAL_ADMIN_READ_ONLY_IF_REQUIRED` = administrador manual únicamente
si la consulta documentada lo requiere, `SPECIALIST_OR_SEPARATELY_APPROVED_OEM_ACTION`
= especialista o actuación del fabricante con autorización separada.

- `purpose`: para qué se propone la consulta.
- `privacy_and_operational_risk`: privacidad e impacto operativo.
- `stop_if`: cuándo detenerse.
- `automatic_elevation`, `device_access_performed`, `device_mutations_authorized`:
  siempre falsos en el plan estático.

## Interpretar comparaciones y ejecuciones

| Resultado literal | Lectura |
| --- | --- |
| `OBSERVED_VALUE_CHANGED` | Cambió un valor declarado entre fechas ordenadas. |
| `OBSERVATION_GAINED` / `OBSERVATION_LOST` | Aparece / desaparece evidencia, no necesariamente la pieza. |
| `MISSING_EVIDENCE_CHANGED` | Cambia el motivo de falta de evidencia. |
| `SAME_REPORTED_TIMESTAMP_ORDER_UNPROVEN` | Fechas declaradas iguales: no se acredita el orden. |
| `PASS_OFFLINE_SUITE_ONLY` | Pruebas locales, documentación y taller correctos; no evaluación del PC. |
| `STOP_OFFLINE_SUITE` / `COUNT_MISMATCH` | El lanzador se ha detenido; revisar fase o recuento declarado. |
| `PASS_SYNTHETIC_WORKSHOP_ONLY` | Taller con datos ficticios completado. |
| `STOP` | Detente y revisa el mensaje; no fuerces permisos ni resultados. |

La vista previa pública incluye los dos laboratorios sintéticos fijos, no un recolector ejecutable de dispositivos.
Un resultado que se entiende bien es más útil que una pantalla con todos
los indicadores en verde.

[Inicio](../README.es.md) · [English](glossary.en.md)
