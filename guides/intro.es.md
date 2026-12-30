# ¿Qué hace este proyecto? Para cualquier persona

[Inicio](../README.es.md) · [English](intro.en.md)

**Lectura de tres minutos. No necesitas instalar nada ni entender informática.**

¿Prefieres aprender haciendo? [Resuelve casos prácticos ficticios](practical-cases.es.md). No necesitas acceder a ningún dispositivo, utilizar la terminal ni cambiar la configuración.

Imagina que compras un coche de segunda mano. Puedes mirar el cuadro de mandos,
comprobar su modelo y consultar su historial de revisiones. Eso te ayuda a
detectar cosas que conviene comprobar. Pero no demuestra que conozcas cada
pieza interna del motor.

Con un ordenador pasa algo parecido. FIB es una herramienta para organizar
esas comprobaciones, no para prometer que el ordenador esté libre de virus.

## ¿Qué mira?

- Qué piezas dice tener tu ordenador: placa, procesador, memoria, tarjeta
  gráfica y discos.
- Si algunas protecciones del arranque aparecen activadas o no.
- Si el fabricante tiene información relevante para el modelo concreto.
- Si hay datos que no puedes comprobar con las herramientas disponibles.

El **firmware** es el pequeño programa interno que permite funcionar a
muchas piezas. No es lo mismo que Windows ni que una aplicación que instalas.

## Un ejemplo fácil

Supón que el ordenador dice que lleva una versión concreta de su firmware.
Consultas al fabricante y encuentras una versión más reciente.

| Lo que ves | Lo que significa |
| --- | --- |
| Versión antigua | Conviene revisar si el aviso del fabricante realmente se aplica. No demuestra una infección. |
| Archivo de actualización que coincide con la referencia oficial | Has comprobado ese archivo descargado; no lo que está instalado dentro del ordenador. |
| Dato que no puedes leer | **No sabemos.** No significa que la pieza esté dañada ni que esté bien. |

Las demostraciones publicadas solo utilizan datos ficticios. No actualizan ninguna pieza, no borran tus archivos, no te piden permisos de administrador automáticamente ni diagnostican tu hardware o software.

## ¿Cuándo puedo usarlo y cuándo debo parar?

Si el ordenador funciona con normalidad, puedes empezar consultando la documentación oficial en tu propio equipo. No cambies nada de lo que no entiendas.
Si tienes dudas, detente y pide ayuda. No tienes que hacer que todos los
resultados sean positivos.

Si hay una alerta creíble de infección, has perdido acceso a una cuenta o
hay indicios independientes de que algo está mal, no improvises reparaciones:
consulta con un profesional desde un dispositivo de confianza. FIB no reemplaza
al antivirus ni a una investigación profesional.

## Tres preguntas para saber si se ha entendido

1. Si una protección no se puede comprobar, ¿significa que hay un virus?
2. Si un archivo descargado es correcto, ¿sabemos que ese archivo está
   instalado en la pieza?
3. ¿Hay que actualizar automáticamente el ordenador porque aparece un aviso?

<details>
<summary>Respuestas</summary>

No a las tres. Puede haber datos desconocidos. Un archivo descargado y el
programa interno instalado son cosas distintas. Cualquier decisión de
actualizar requiere revisión y autorización separadas.

</details>

Si te apetece seguir, [mira los diagramas conceptuales](../README.es.md#visión-visual). Si no
quieres utilizar la terminal, no necesitas hacer el laboratorio: entender
estas diferencias ya es útil.

## Elige el siguiente paso

- [Lee los casos prácticos sin terminal](practical-cases.es.md).
- [Prueba el laboratorio opcional de casos fijos](../experiments/practical-cases/README.es.md).
- [Prueba el laboratorio de comparación ficticia](../experiments/synthetic-comparison/README.es.md).

Los ejercicios no aportan evidencia sobre tu propio ordenador. Siguen pendientes las comprobaciones Q01–Q10 en dispositivos físicos con Windows 11, Debian y Raspberry Pi.

[Inicio](../README.es.md) · [Glosario](glossary.es.md)
