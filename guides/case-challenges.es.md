# Cuatro retos de razonamiento avanzado

[English](case-challenges.en.md) · [Inicio](../README.es.md) · [Seis lecciones iniciales](practical-cases.es.md) · [Cuaderno de casos](case-notebook.es.md)

**10–15 minutos · solo evidencia ficticia · sin terminal ni actuaciones sobre el hardware.**

¿Quieres ir más allá de los ejercicios iniciales? Estos ejemplos independientes, CHALLENGE-01–04, no son pruebas automatizadas de software ni hallazgos de dispositivos reales. En cada uno, explica cuatro aspectos con tus propias palabras: **la evidencia, su ámbito, qué sigue siendo desconocido y el siguiente paso seguro**. Después, compara tu razonamiento con la respuesta propuesta.

## CHALLENGE-01 · No disponible no significa desactivado

Dos informes ficticios contienen información distinta:

| Informe A | Informe B |
| --- | --- |
| Anfitrión Windows: arranque seguro comunicado como desactivado | Estado del arranque seguro no disponible |
| Método y ámbito registrados | Ámbito y método sin documentar suficientemente |

¿Puedes llegar a la misma conclusión sobre ambos sistemas? ¿Qué evidencia adicional permitiría una comparación válida?

<details>
<summary>Razonamiento propuesto</summary>

- **Evidencia:** A comunica que el control está desactivado. B no proporciona un estado utilizable; no demuestra que el control esté desactivado.
- **Ámbito:** A es un informe del sistema operativo anfitrión. Hay que aclarar el método y el ámbito de B. Los dos registros no establecen un cambio comparable.
- **Desconocido:** El contenido y la autenticidad del firmware instalado siguen siendo desconocidos, incluso en A. Ningún informe diagnostica un compromiso.
- **Siguiente paso seguro:** Conserva por separado el estado comunicado de A y el estado desconocido de B. Consulta las indicaciones aplicables del fabricante y del sistema operativo en el contexto autorizado adecuado; no modifiques un ajuste para que el resultado parezca mejor.

</details>

[Revisión del arranque de Windows](windows-review.es.md) · [Arranque seguro y de confianza de Microsoft](https://learn.microsoft.com/es-es/windows/security/operating-system-security/system-security/trusted-boot)

## CHALLENGE-02 · El controlador de la GPU no es su firmware

Una tarjeta gráfica ficticia presenta estas dos etiquetas de versión:

| Propiedades del adaptador de pantalla | Descripción del fabricante de la tarjeta |
| --- | --- |
| Controlador gráfico D-12.4 | VBIOS F-2.1 |
| Información sobre el controlador del sistema operativo | Versión de firmware específica del modelo |

Un compañero afirma que F-2.1 es numéricamente inferior a D-12.4, por lo que el firmware está desactualizado. Explica el error.

<details>
<summary>Razonamiento propuesto</summary>

- **Evidencia:** Una etiqueta identifica un controlador gráfico y la otra una versión de VBIOS. No son dos observaciones del mismo campo de versión.
- **Ámbito:** El software del sistema operativo y el firmware del dispositivo son capas distintas. La descripción de una versión por el fabricante no es una medición de lo que está instalado.
- **Desconocido:** No se han establecido de forma independiente la versión de VBIOS instalada, su aplicabilidad ni su autenticidad.
- **Siguiente paso seguro:** Registra cada campo por separado, incluido el método y el modelo exacto. Consulta las indicaciones específicas del modelo del fabricante de la tarjeta. De comparar ambas etiquetas no se desprende ninguna decisión de mantenimiento.

</details>

[Revisión de GPU y almacenamiento](windows-review.es.md) · [Referencia de Microsoft Win32_VideoController](https://learn.microsoft.com/es-es/windows/win32/cimwin32prov/win32-videocontroller)

## CHALLENGE-03 · Mismo nombre de modelo, revisión incorrecta

El inventario de un sistema ficticio comunica una familia de placas con la etiqueta Example-B y revisión 2.0. El sistema instalado es un ordenador premontado por un fabricante (OEM). Un paquete oficial para placas de venta al público indica que se aplica a Example-B revisión 1.0; el hash del archivo descargado coincide con la referencia obtenida de forma independiente.

¿Resuelve la coincidencia del hash la cuestión de la compatibilidad?

<details>
<summary>Razonamiento propuesto</summary>

- **Evidencia:** El hash coincidente del paquete respalda una afirmación sobre ese archivo y esa referencia. El objetivo registrado y la descripción de la versión difieren en revisión de placa y contexto OEM/venta al público.
- **Ámbito:** La procedencia del paquete y la compatibilidad del hardware son cuestiones distintas; ninguna autentica el firmware instalado.
- **Desconocido:** No se ha confirmado la aplicabilidad al dispositivo concreto, pese a la etiqueta de familia y al hash coincidentes.
- **Siguiente paso seguro:** Detén el mantenimiento propuesto. Consulta el servicio oficial del sistema OEM exacto y la documentación aplicable de modelo y revisión antes de tomar cualquier decisión de mantenimiento separada. Nunca apliques un paquete solo porque coincida un nombre de familia o un hash.

</details>

[Revisión del modelo en Windows](windows-review.es.md) · [Revisión de paquetes y condiciones de recuperación](package-review.es.md) · [Referencia de Microsoft Win32_BaseBoard](https://learn.microsoft.com/es-es/windows/win32/cimwin32prov/win32-baseboard)

## CHALLENGE-04 · Reinstalar el sistema operativo no resuelve todas las alertas

Una persona ficticia reinstala el sistema operativo. Su inventario posterior comunica el mismo texto de versión de firmware que antes. Sin embargo, una alerta de seguridad independiente, considerada previamente creíble por el servicio de asistencia autorizado, sigue sin resolverse.

¿Qué puede establecer el nuevo informe? ¿Cuál es el siguiente paso correcto?

<details>
<summary>Razonamiento propuesto</summary>

- **Evidencia:** Se comunica una reinstalación del sistema operativo y el texto de versión de firmware registrado no ha variado. El servicio de asistencia autorizado no ha resuelto la alerta creíble.
- **Ámbito:** La reinstalación afecta al software del sistema operativo. El texto de versión es una observación comunicada, no una medición independiente del firmware físico.
- **Desconocido:** Sigue sin resolverse si existe compromiso, la causa de la alerta y la autenticidad del firmware instalado.
- **Siguiente paso seguro:** No declares el sistema limpio ni infectado a partir de esta evidencia limitada. Conserva los registros relevantes, evita cambios improvisados y contacta con un servicio de asistencia cualificado y autorizado desde un dispositivo de confianza. Deja que la investigación establezca qué evidencia bastaría para resolver la alerta.

</details>

[NIST SP 800-193 — directrices de resiliencia del firmware de plataforma (inglés)](https://csrc.nist.gov/pubs/sp/800/193/final) · [Condiciones de recuperación](package-review.es.md)

## Comprueba tu razonamiento

Utiliza el [cuaderno de casos](case-notebook.es.md) para registrar tus respuestas y aplicar su rúbrica didáctica. Una buena respuesta no necesita ofrecer certeza: debe limitar el hallazgo, explicar la incertidumbre y evitar cambios injustificados. Es formación en razonamiento, no validación física, certificación de seguridad ni resultado de respuesta a incidentes.

[Volver a las seis lecciones iniciales](practical-cases.es.md) · [Inicio](../README.es.md) · [Fuentes](sources.es.md)
