# Firmware Integrity Baseline (FIB)

<picture>
  <source media="(max-width: 979px)" srcset="media/banner.compact.es.svg">
  <img src="media/banner.es.svg" alt="Firmware Integrity Baseline — portada del proyecto">
</picture>

[Ver ilustración a tamaño completo](media/banner.es.svg)

[Español](README.es.md) · [English](README.md) · [Portfolio de JimBLogic](https://jimblogic.github.io/)

> **Investigación experimental · demostración sintética pública (30/12/2026).** Las demostraciones sin conexión utilizan únicamente las observaciones ficticias incluidas. Aquí no se distribuye ningún recolector operativo, inventario real, registro privado ni imagen de firmware. No es un detector de malware ni una atestación de integridad.

## Por qué existe

El firmware es difícil de evaluar con las herramientas habituales del sistema operativo. FIB investiga cómo documentar lo que comunica un ordenador, comparar observaciones a lo largo del tiempo y determinar cuándo consultar documentación oficial del fabricante o a un especialista. No afirma que un dispositivo esté limpio ni infectado.

**¿No conoces el firmware?** [Introducción de tres minutos](guides/intro.es.md). **¿Quieres practicar?** [Casos prácticos que puedes resolver sin terminal](guides/practical-cases.es.md) · [Glosario](guides/glossary.es.md).

Aprende a distinguir lo que has observado, lo que has verificado y lo que todavía no sabes. Los casos prácticos no requieren acceso a ningún dispositivo, instalaciones ni cambios de configuración. No diagnostican ni el hardware ni el software.

## Elige tu ruta

| Ruta | Tiempo | Resultado |
| --- | --- | --- |
| [Introducción para cualquiera](guides/intro.es.md) | 3 min | Distinguir firmware, software e incertidumbre. |
| [Casos prácticos para todos](guides/practical-cases.es.md) | 15–20 min | Distinguir qué demuestra la evidencia ficticia y qué no. |
| [Laboratorio opcional de casos fijos (Python 3.12)](experiments/practical-cases/README.es.md) | 5–10 min | Evaluar solo los casos ficticios incluidos; sin acceder al dispositivo. |
| [Cuaderno de casos y práctica de entrevista](guides/case-notebook.es.md) | 15–20 min | Documenta un hallazgo ficticio y explica sus límites. |
| [Retos de razonamiento avanzado](guides/case-challenges.es.md) | 10–15 min | Resolver evidencias contradictorias sin tocar un dispositivo. |
| [Laboratorio reproducible de comparación sintética](experiments/synthetic-comparison/README.es.md) | 5–10 min | Comparación de registros ficticios; Python 3.12. |

## Qué está demostrado y qué no

[![CI sintética en main](https://github.com/JimBLogic/firmware-integrity-baseline/actions/workflows/synthetic-comparison.yml/badge.svg?branch=main)](https://github.com/JimBLogic/firmware-integrity-baseline/actions/workflows/synthetic-comparison.yml) · [Registro de verificación de casos prácticos](guides/practical-validation.es.md). Este indicador se refiere únicamente a pruebas sintéticas de software.

| Evidencia | Estado |
| --- | --- |
| Flujo conceptual y documentación bilingüe | Publicados en esta vista previa |
| Comparación sintética pública | 22/22 pruebas unitarias offline y salida exacta de CLI verificadas en Linux; 9 resultados ficticios. [Evidencia, comandos y límites](experiments/synthetic-comparison/README.es.md) |
| Casos prácticos y laboratorio opcional | Seis lecciones iniciales, cuatro retos avanzados y seis casos fijos de software. La suite completa superó 53/53 pruebas por entorno alojado (Ubuntu x64 / ARM64 y Windows x64). [Guía de casos](guides/practical-cases.es.md) · [laboratorio fijo](experiments/practical-cases/README.es.md). Sin medición de equipos físicos. |
| Candidata de investigación anterior | Se registraron 129 pruebas offline y 123.500 muestras sintéticas no únicas en un ejercicio histórico. Esta publicación no reproduce esos resultados de forma independiente. |
| Comprobaciones físicas Q01–Q10 en Windows 11, Debian y Raspberry Pi | Pendientes |
| Autenticidad del firmware instalado, persistencia maliciosa o ausencia de compromiso | No demostradas |
| Elevación automática, flasheo, reparación o remediación | No se incluyen |

## Profundiza: revisión manual en tu propio dispositivo

| Ruta | Tiempo | Resultado |
| --- | --- | --- |
| [Revisión en Windows 11](guides/windows-review.es.md) | 15–25 min | Identidad, Arranque seguro, TPM, GPU y disco declarados localmente. |
| [Debian y Raspberry Pi](guides/linux-pi-review.es.md) | 15–25 min | Distinguir hardware físico de WSL/VM y consultar observaciones. |
| [Paquetes y hashes](guides/package-review.es.md) | 15–20 min | Comprobar procedencia, archivo y límites; sin instalar. |

[Herramientas gratuitas y abiertas](guides/tools.es.md) · [Ficha local de revisión](guides/worksheet.es.md) · [Fuentes y atribuciones](guides/sources.es.md)

**Alcance didáctico:** casos prácticos, laboratorios sintéticos acotados y rutas de revisión manual, no un recolector nativo ni nuevas pruebas físicas. Las ilustraciones con capturas oficiales identifican su procedencia y distinguen la captura del equipo propio. Los diagramas conceptuales siguen señalizados como tales.

## Visión visual

En pantallas pequeñas, los diagramas verticales simplificados utilizan textos más grandes. El enlace bajo cada diagrama conserva todos los detalles de la versión de escritorio.

Los cuatro diagramas siguientes son ilustraciones conceptuales SVG del repositorio (versiones en inglés y español); no son capturas de fabricantes, diagramas oficiales de certificación ni evidencia de mediciones de hardware. La guía conceptual aplicable es [NIST SP 800-193](https://csrc.nist.gov/pubs/sp/800/193/final); el modelo de revisión FIB no es una certificación NIST.

<picture>
  <source media="(max-width: 979px)" srcset="media/layers.compact.es.svg">
  <img src="media/layers.es.svg" alt="Hardware, firmware, sistema operativo y aplicaciones son capas distintas.">
</picture>

[Ver ilustración a tamaño completo](media/layers.es.svg)

<picture>
  <source media="(max-width: 979px)" srcset="media/evidence.compact.es.svg">
  <img src="media/evidence.es.svg" alt="Ámbito de la evidencia y límites de confianza.">
</picture>

[Ver ilustración a tamaño completo](media/evidence.es.svg)

<picture>
  <source media="(max-width: 979px)" srcset="media/workflow.compact.es.svg">
  <img src="media/workflow.es.svg" alt="Revisión de solo lectura: observación, comparación y decisión siguiente.">
</picture>

[Ver ilustración a tamaño completo](media/workflow.es.svg)

<picture>
  <source media="(max-width: 979px)" srcset="media/comparison.compact.es.svg">
  <img src="media/comparison.es.svg" alt="Las observaciones comparables no demuestran integridad física.">
</picture>

[Ver ilustración a tamaño completo](media/comparison.es.svg)

## Próximos hitos previstos

1. Demostración pública de comparación sintética: completada. Aún no se ha publicado un recolector nativo acotado y revisado por separado.
2. Realizar comprobaciones nativas en dispositivos autorizados Windows, Debian y Raspberry Pi. Registrar únicamente evidencia minimizada y saneada.
3. Revisar falsos positivos, datos ausentes y limitaciones antes de afirmar capacidades operativas.

No subas inventarios reales, registros, números de serie, claves ni capturas específicas de dispositivos a incidencias públicas. Si tienes dudas, contacta con un especialista desde un dispositivo de confianza. Cualquier mantenimiento o actualización de firmware es una decisión separada, conforme a las indicaciones del fabricante.

## Lecturas recomendadas

- [NIST SP 800-193: directrices de resiliencia del firmware](https://csrc.nist.gov/pubs/sp/800/193/final)
- [Documentación de seguridad de Windows](https://learn.microsoft.com/es-es/windows/security/)
- [Documentación del kernel Linux](https://docs.kernel.org/)
- [Documentación de Raspberry Pi](https://www.raspberrypi.com/documentation/)

Esta edición pública de investigación contiene documentación educativa original y demostraciones sintéticas acotadas. Aún no se le ha asignado una licencia de código abierto.
