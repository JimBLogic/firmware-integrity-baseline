# Casos prácticos · registro de verificación

[English](practical-validation.en.md) · [Inicio](../README.es.md) · [Lecciones iniciales](practical-cases.es.md) · [Laboratorio de casos fijos](../experiments/practical-cases/README.es.md)

**30 de diciembre de 2026 · formación sintética, no atestación del firmware.** Las lecciones y los casos de software son recursos distintos. Este hito no demuestra ninguna prueba física en Windows, Debian o Raspberry Pi ni ningún compromiso real.

## Qué contiene el cambio público

| Recurso | Evidencia verificada |
| --- | --- |
| Seis lecciones iniciales y cuatro retos avanzados | EN/ES; identificadores `LESSON` y `CHALLENGE` separados y respuestas razonadas. |
| Laboratorio fijo opcional | Seis resultados `CASE`; comparaciones SHA-256 de textos inocuos, no del firmware. |
| Cuaderno de casos | Ficha de evidencia ficticia y preparación de entrevista, no acreditación profesional. |
| Cuatro diagramas nuevos | Dos parejas EN/ES, SVG originales; representación local inspeccionada a 320 y 880 px. |
| Interfaz de GitHub | Vista real de escritorio: ambos diagramas cargados en ambos idiomas; las 12 respuestas iniciales y 8 avanzadas se abrieron y cerraron con el teclado; navegación recíproca, cuaderno y laboratorio recorridos. No constituye certificación de accesibilidad ni prueba en un dispositivo móvil real. |

## Evidencia de software registrada

La [PR #4](https://github.com/JimBLogic/firmware-integrity-baseline/pull/4) se fusionó en [99a4dcc](https://github.com/JimBLogic/firmware-integrity-baseline/commit/99a4dcc40b65f26d507a9443731560b07e073efe). Se compararon exactamente los 24 archivos modificados inicialmente con la candidata local; se conservaron los 65 archivos anteriores ajenos a esos cambios.

| Comprobación | Linux local | Ubuntu alojado | Windows alojado |
| --- | ---: | ---: | ---: |
| Pruebas existentes de comparación sintética | 22/22 | 22/22 | 22/22 |
| Nuevas pruebas de casos prácticos fijos | 18/18 | 18/18 | 18/18 |
| Pruebas del comprobador de documentación | 9/9 | 9/9 | 9/9 |
| Lanzador desde directorio distinto / ruta con espacios y rechazo de argumentos | Superada | Superada | Superada |

Las 49 pruebas unitarias por plataforma no son 49 comprobaciones de equipos físicos. El SHA-256 canónico del JSON de casos fijos es `4519873052617550d7e1759278a46dd118166ab41b3beef6abb504ae45068ae2` (claves ordenadas, separadores compactos, bytes ASCII, sin salto de línea). La comprobación de la huella no depende de los saltos de línea de consola; el resultado sigue siendo `NOT_VERIFIED`.

En ese commit, el comprobador leyó 28 archivos Markdown, 308 referencias locales, 14 parejas lingüísticas recíprocas y 48 SVG. Es un resultado estructural y sin conexión, no una comprobación acumulada de disponibilidad de URL externas ni una prueba de representación en todos los dispositivos.

**Evidencia de CI:** [ejecución inicial, fallo de paso en Windows](https://github.com/JimBLogic/firmware-integrity-baseline/actions/runs/52855704698) · [candidata corregida superada](https://github.com/JimBLogic/firmware-integrity-baseline/actions/runs/52855909308) · [main publicada superada](https://github.com/JimBLogic/firmware-integrity-baseline/actions/runs/52856017900).

La primera ejecución alojada de Windows superó las pruebas unitarias y las del propio lanzador, luego mostró el rechazo de argumento esperado pero el paso de CI devolvió un fallo. La corrección hizo que el paso de PowerShell terminase explícitamente con éxito solo tras verificar el código de salida distinto de cero esperado y las demás condiciones. GitHub documenta el [tratamiento de los códigos de salida en PowerShell](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax) (EN). Las dos ejecuciones posteriores se superaron sin cambiar la política del laboratorio ni el lanzador. La primera queda como evidencia histórica, no se cuenta como éxito; un archivo concreto puede seguir indicando su commit anterior y su comprobación fallida.

## Ampliación · tres arquitecturas alojadas y pruebas negativas del lanzador

La [PR #5](https://github.com/JimBLogic/firmware-integrity-baseline/pull/5) se fusionó en [ad46168](https://github.com/JimBLogic/firmware-integrity-baseline/commit/ad461682e3414805b55616d6c66ab2bb3b63c911). Añadió cuatro grupos ejecutables de regresiones del lanzador y el [entorno estándar alojado Ubuntu ARM64](https://docs.github.com/en/actions/reference/runners/github-hosted-runners) (EN), sin cambiar la política, el código, las entradas fijas ni los lanzadores de los casos.

| Entorno alojado | Python | Existentes + casos + comprobaciones | Resultado |
| --- | --- | --- | --- |
| Ubuntu 24.04 x86_64 | 3.12.16 | 22 + 18 + 13 | 53/53 |
| Ubuntu 24.04 aarch64 | 3.12.16 | 22 + 18 + 13 | 53/53 |
| Windows AMD64 | 3.12.10 | 22 + 18 + 13 | 53/53 |

Los cuatro nuevos grupos del lanzador se ejecutaron en los tres entornos alojados, incluida la prueba negativa de intérprete ausente en un proceso hijo con entorno restringido. Comprueban la salida exacta del informe, la ausencia de informe cuando falla una prueba unitaria de manera controlada, el rechazo explícito de argumentos vacíos o no válidos y la conservación de los archivos fuente y del directorio de llamada temporales. Las pruebas no instalaron ni eliminaron ningún intérprete. La huella canónica del JSON seguía fijada y pasó en cada plataforma. No inspeccionan el equipo del lector.

[Verificación de la candidata](https://github.com/JimBLogic/firmware-integrity-baseline/actions/runs/52856462195) · [Verificación de main publicada](https://github.com/JimBLogic/firmware-integrity-baseline/actions/runs/52856579556). El entorno ARM64 aporta evidencia de portabilidad de este software Python, **no** de validación física de una Raspberry Pi. Las pruebas utilizan entornos virtuales alojados; siguen pendientes las comprobaciones físicas Q01–Q10.

## Revisión final de fuentes y navegación

Durante la revisión del 30 de diciembre se comprobaron 60 destinos distintos de documentación externa antes de la normalización final de enlaces: 44 respuestas HTTP 200 directas y 14 HTTP 200 tras redirección. Dos páginas oficiales de Raspberry Pi devolvieron HTTP 403 al cliente directo, pero se pudo consultar su contenido oficial mediante una consulta web independiente ([documentación](https://www.raspberrypi.com/documentation/), [guía de hardware](https://www.raspberrypi.com/documentation/computers/raspberry-pi.html), EN). No se confirmó ningún 404/410. Es una comprobación puntual, no una garantía de disponibilidad; las fuentes oficiales pueden cambiar de dirección o restringir clientes automatizados. La pasada final normaliza algunas redirecciones verificadas de Microsoft y utiliza las páginas oficiales en español cuando están disponibles.

Una revisión independiente desde la perspectiva de un lector principiante colocó los conceptos iniciales antes de los ejercicios, mantuvo la ruta opcional de terminal y aclaró los resultados del laboratorio público frente a los identificadores históricos de investigación. La tabla de evidencias aparece ahora antes de la galería visual completa, de modo que se pueden leer los límites sin recorrer todas las ilustraciones. Estos cambios de texto y navegación no modificaron imágenes, archivos ficticios históricos ni la política de ejecución.

## Qué sigue sin verificarse

- Comprobaciones nativas Q01–Q10 en equipos físicos con Windows 11, Debian y Raspberry Pi.
- Autenticidad del firmware físico, persistencia maliciosa o ausencia de compromiso.
- Atestación independiente, medición de hardware o cualquier procedimiento de reparación.

Mantén privada y minimizada la evidencia de equipos físicos. Los ejercicios públicos son únicamente formación ficticia fija. [Fuentes y atribuciones](sources.es.md) · [Cuaderno de casos](case-notebook.es.md).
