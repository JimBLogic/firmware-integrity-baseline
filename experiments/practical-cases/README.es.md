# FIB · Ejecuta seis casos prácticos ficticios

[English](README.md) · [Portada del proyecto](../../README.es.md) · [Guía de práctica personal](../../guides/practical-cases.es.md)

**Ejercicio sin conexión, no una revisión del dispositivo.** En 5–10 minutos, compara observaciones ficticias y decide qué registrar, investigar o derivar a un especialista. Empieza por `LESSON-01`–`LESSON-06` de la guía de práctica personal si prefieres trabajar sin Python: son ejercicios distintos de los casos automatizados `CASE-01`–`CASE-06` de esta página.

Este programa no admite argumentos. Todas las observaciones, alertas y entradas de las huellas son fijas y figuran en el [código fuente](cases.py) revisado. No obtiene inventarios de dispositivos, no lee firmware, no instala nada, no contacta con servicios de red ni modifica ajustes de seguridad. Nunca emite un veredicto de integridad de un dispositivo físico. Los ejemplos fijos de versión presuponen una misma identificación ficticia de dispositivo y componente, pero el alcance y el método también deben coincidir. No es un comparador general de dispositivos.

## 1. Comprueba primero los requisitos

Utiliza Python **3.12** y una copia local de este repositorio, obtenida de la [página oficial del proyecto](https://github.com/JimBLogic/firmware-integrity-baseline). Desde la raíz del repositorio, confirma que existe el archivo de ejecución y que el intérprete muestra la versión 3.12 antes de continuar.

Primera vez: en GitHub pulsa **Code → Download ZIP**, extrae el archivo en una carpeta local y abre la carpeta que contiene `README.md` y `experiments/`. Abre PowerShell (Windows) o la terminal (Linux) en esa carpeta. No necesitas permisos de administrador para este laboratorio. La primera comprobación de Windows debe mostrar `True`; la de Linux debe mostrar `Runner found` («Archivo encontrado»). En ambos casos el intérprete debe indicar `Python 3.12.x`. Si falla la comprobación del archivo o de la versión, detente y revisa la ubicación o el requisito con las indicaciones siguientes.

**Windows PowerShell** (con el lanzador de Python):

```powershell
Test-Path .\experiments\practical-cases\cases.py
py -3.12 --version
```

Si `py` no está disponible, comprueba `python --version`; utiliza `python` en lugar de `py -3.12` en los comandos siguientes solo si muestra Python 3.12. Si ninguno funciona, instala Python desde [python.org/downloads](https://www.python.org/downloads/) y vuelve a abrir la terminal. No ignores que falte el archivo de ejecución o que falle algún requisito.

**Debian/Linux, Raspberry Pi OS o WSL2**:

```sh
test -f experiments/practical-cases/cases.py && echo "Runner found"
python3 --version
```

Si Python 3.12 no está disponible, utiliza una distribución compatible o un entorno de Python 3.12 de confianza. No sustituyas el intérprete propio del sistema operativo solo para este ejercicio. Python 3.12 es el entorno probado, no una afirmación de que todas las imágenes de sistemas operativos lo incluyan.

No necesita paquetes de pip ni privilegios de administración. Obtener Python o el repositorio puede requerir conexión; el ejercicio en sí funciona sin ella.

## 2. Ejecuta el laboratorio fijo

Lanzador opcional en un solo paso (comprueba Python 3.12, ejecuta las pruebas propias del laboratorio y devuelve el mismo JSON fijo; sin instalaciones, argumentos ni inspección del dispositivo). Ejecútalo desde la raíz del repositorio o utiliza su ruta completa. El lanzador de Windows requiere `py` ya instalado.

- Windows PowerShell: `& .\experiments\practical-cases\Run-PracticalCases.cmd` ([lanzador](Run-PracticalCases.cmd)).
- Debian/Linux/WSL2: `sh experiments/practical-cases/run-practical-cases.sh` ([lanzador](run-practical-cases.sh)).

Si falla un requisito o una prueba, el lanzador se detiene sin generar informe. Los avisos pueden aparecer en la salida de errores (`stderr`); el JSON se imprime solo en la salida estándar (`stdout`).

Utiliza únicamente el comando correspondiente a tu intérprete.

Windows PowerShell:

```powershell
py -3.12 -B experiments/practical-cases/cases.py
py -3.12 -B -m unittest discover -s experiments/practical-cases -p "test_*.py" -v
```

Linux / Raspberry Pi OS / WSL2:

```sh
python3 -B experiments/practical-cases/cases.py
python3 -B -m unittest discover -s experiments/practical-cases -p "test_*.py" -v
```

El primer comando devuelve un JSON en inglés con seis `cases`; el segundo comprueba el ejercicio fijo y su interfaz de línea de comandos. La opción `-B` impide escribir archivos de caché de código de Python. No añadas rutas reales ni otras entradas: una salida de error indica que debes detenerte y revisar los requisitos o el código del ejercicio, no que exista una incidencia en un dispositivo real.

## 3. Interpreta el informe

Antes de leer la respuesta, intenta contestar a la pregunta (`question`) de cada caso. El campo `outcome` identifica la observación; `next_step` es una recomendación didáctica, no una actuación automática.

| Caso · evidencia ficticia | Resultado esperado | Qué debería hacer un analista |
| --- | --- | --- |
| CASE-01 · misma versión y método declarados | `reported_agreement` | Registrar la coincidencia; no afirmar que existe una verificación independiente. |
| CASE-02 · cambia la versión declarada | `reported_difference` | Revisar el mantenimiento autorizado y la referencia exacta del fabricante/modelo. |
| CASE-03 · no se dispone del valor posterior | `unknown` | Registrar la carencia; no equivale a cero ni a un estado libre de amenazas. |
| CASE-04 · máquina física frente a invitada | `incomparable` | Comparar el mismo alcance, no solo el texto coincidente. |
| CASE-05 · huellas didácticas distintas | `training_digest_mismatch` | No instalar; revisar la referencia de confianza. |
| CASE-06 · cambia el valor y hay una alerta sin resolver | `reported_difference_unresolved` | Detenerse y contactar con un especialista autorizado desde un dispositivo de confianza. |

CASE-05 contrasta además tres ejemplos, sin aumentar el total de seis casos:

- `training_digest_match`: se sabe que los dos textos fijos de esta comparación son idénticos y sus huellas SHA-256 coinciden. Registrar solo la coincidencia de las huellas; no demuestra autenticidad.
- `training_digest_mismatch`: dos textos deliberadamente distintos producen huellas diferentes. Para una descarga real comparada con una referencia de confianza independiente, implica detenerse; no es un veredicto de malware.
- `reference_missing`: sin una referencia de confianza, no hay una huella de referencia fiable con la que comparar la observada.

Son cálculos SHA-256 de textos inocuos, no del firmware descargado o instalado. Una huella coincidente constituye evidencia sólida compatible con la coincidencia de bytes, no una prueba matemática de identidad, una firma ni una declaración de autenticidad.

El informe debe indicar siempre `kind: synthetic-only`, `firmware_integrity: NOT_VERIFIED`, `collects_device_information: false` y `device_changes_performed: false`. Cada caso debe indicar `independent_firmware_verification: false`.

## 4. Comprueba las evidencias del ejercicio

Verificado localmente en Linux x86_64 con Python 3.12.16: **18/18** [pruebas de regresión](test_cases.py) superadas. Incluyen:

- Las seis decisiones, estados desconocidos e incomparables, prioridad de derivación y tres contrastes de huellas.
- Las huellas exactas de los textos fijos y el fallo de validación de un ejemplo de discrepancia no válido.
- Salida determinista desde un directorio vacío separado, sin creación de archivos en él, rechazo de argumentos con código de salida 2 y sin JSON, y un subproceso con control que rechaza aperturas de archivos, enumeración de directorios, acceso a conexiones de red, creación de procesos y ciertas modificaciones auditadas durante `main` después de importar los módulos.
- SHA-256 exacto del JSON estructurado canónico (claves ordenadas, separadores compactos, codificación ASCII, sin salto de línea final):  
  `4519873052617550d7e1759278a46dd118166ab41b3beef6abb504ae45068ae2`

Las pruebas unitarias comprueban esa huella sin depender de la sangría de la consola ni de los saltos de línea. Estas evidencias no demuestran un aislamiento general de seguridad, la ausencia de efectos en sistemas arbitrarios, ni una validación de dispositivos físicos Windows, Debian o Raspberry Pi. Consulta el [registro fechado de verificación](../../guides/practical-validation.es.md) y los [controles de integración continua](https://github.com/JimBLogic/firmware-integrity-baseline/actions) para las evidencias de los entornos alojados y el [estado general del proyecto](../../README.es.md#qué-está-demostrado-y-qué-no) para los hitos físicos.

## Siguiente paso

Practica con las lecciones personales sin ejecutar código o revisa el [laboratorio de comparación independiente](../synthetic-comparison/README.es.md). Si más adelante examinas un dispositivo real autorizado, sigue la guía de solo lectura y mantén las evidencias reales en privado. No utilices el ejercicio fijo para diagnosticar malware, autenticar firmware, eludir protecciones o realizar reparaciones.

Fuentes: [Fuentes y atribución de FIB](../../guides/sources.es.md), [hashlib en Python 3.12](https://docs.python.org/3.12/library/hashlib.html), [NIST SP 800-193](https://csrc.nist.gov/pubs/sp/800/193/final). FIB es un ejemplo didáctico, no una certificación NIST.
