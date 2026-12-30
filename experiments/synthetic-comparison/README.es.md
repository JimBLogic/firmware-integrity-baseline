# FIB · laboratorio de comparación sintética

[English](README.md) · [Descripción del proyecto](../../README.es.md) · [Introducción de tres minutos](../../guides/intro.es.md)

**Práctica exclusivamente ficticia.** Este programa compara dos registros ficticios incluidos y fijos. No recoge datos del dispositivo, lee firmware instalado, verifica firmas del fabricante ni evalúa tu ordenador. No es un detector de malware ni una atestación de integridad.

## Empieza aquí

El firmware está integrado en un dispositivo. Un valor comunicado no demuestra de forma independiente lo que está instalado físicamente. El ejercicio permite pensar como una persona que investiga: revisar el ámbito y procedencia de la evidencia, comparar únicamente lo comparable y conservar la incertidumbre.

```mermaid
flowchart TD
    A["Dos registros ficticios fijos"] --> B{"¿Esquema y cronología válidos?"}
    B -- No --> X["Rechazar datos de prueba"]
    B -- Sí --> C{"¿Ambas observaciones presentes?"}
    C -- No --> M["Ausente: sin conclusión"]
    C -- Sí --> D{"¿Mismo dispositivo, componente, método y ámbito?"}
    D -- No --> N["No comparable"]
    D -- Sí --> E{"¿Valores conocidos?"}
    E -- No --> U["Desconocido"]
    E -- Sí --> F{"¿Coinciden los valores registrados?"}
    F -- Sí --> G["Igual: solo coincidencia"]
    F -- No --> H["Cambio: investigar contexto"]
```

## Cómo leer los resultados

| Salida | Qué significa | Qué no significa |
| --- | --- | --- |
| `equal` | Coinciden versión y digest registrados comparables | Firmware auténtico o limpio |
| `changed` | Difiere un valor registrado comparable | Malware detectado |
| `unknown` | La evidencia no está disponible o no se conoce | Valor cero o prueba de salud |
| `incomparable` | Dispositivo, componente, ámbito, método o algoritmo no comparables | Un cambio medido válido |
| `missing-earlier` / `missing-later` | Falta un registro de componente en una de las observaciones | Un componente apareció o desapareció con certeza |
| Entrada rechazada | Esquema, procedencia, cronología o integridad de datos de prueba incorrectos | Un diagnóstico del dispositivo |

Un digest SHA-256 identifica bytes; que los digests coincidan respalda la coincidencia entre valores registrados, no demuestra una fuente auténtica. El programa comprueba los hashes esperados de los archivos incluidos para rechazar modificaciones accidentales. No verifica los bytes del firmware instalado, una firma, una medición independiente ni una raíz de confianza.

## Ejecuta localmente

Solo necesitas Python 3.12 de [python.org](https://www.python.org/downloads/). No se necesitan paquetes pip, permisos de administrador, escaneos de dispositivos ni llamadas de red durante la demostración. Desde la raíz del repositorio utiliza una de estas alternativas.

Linux/macOS o WSL2:

```sh
python3 --version
python3 -B experiments/synthetic-comparison/compare.py
python3 -B -m unittest discover -s experiments/synthetic-comparison -p "test_*.py" -v
```

Windows PowerShell (con el lanzador de Python instalado):

```powershell
py -3.12 --version
py -3.12 -B experiments/synthetic-comparison/compare.py
py -3.12 -B -m unittest discover -s experiments/synthetic-comparison -p "test_*.py" -v
```

La interfaz CLI no acepta rutas personalizadas ni argumentos. Es una interfaz de datos de prueba fijos, no un aislamiento de seguridad; las funciones Python pueden llamarse con datos en memoria del esquema sintético. Los registros incluidos son la [observación anterior](fixtures/earlier.json) y la [posterior](fixtures/later.json). Consulta el [código de comparación](compare.py) y las [pruebas unitarias](test_compare.py). Si falla, investiga el motivo; no lo conviertas silenciosamente en un diagnóstico positivo.

## Resultado verificado · 30 de diciembre de 2026

Linux x86_64, Python 3.12.16; candidata exacta [9415314](https://github.com/JimBLogic/firmware-integrity-baseline/tree/9415314666b1b64c486f9c4db1f58526444a816c/experiments/synthetic-comparison). **22/22 pruebas unitarias correctas**, incluidas la salida exacta de CLI y el rechazo de argumentos. La ejecución directa devolvió los nueve registros ficticios:

| Resultado | Cantidad |
| --- | ---: |
| equal | 1 |
| changed | 2 (uno solo de versión con digest sin cambios) |
| unknown | 1 |
| incomparable | 3 |
| missing-earlier | 1 |
| missing-later | 1 |

Otra prueba clasifica los nueve registros como no comparables cuando los dispositivos ficticios difieren. Se rechazan fechas inválidas, duplicados, claves JSON duplicadas, valores incorrectos y bytes de prueba alterados. El resultado no equivale a nueve mediciones físicas ni a un veredicto de malware.

SHA-256 exacto de las entradas incluidas:
- Anterior: `6d66bb0756c94f11a91dd4822bded457d24247f6d6abab9feb672326d8c8feea`
- Posterior: `1c934ff7b19fe594eb39e9494b9bb57a62b32d18deea4835496317aa39d80129`

## Tres preguntas

1. ¿Pueden coincidir dos informes que dependen de la misma fuente incompleta? Sí. La coincidencia no es verificación independiente.
2. ¿Demuestra malware una discrepancia? No. Un cambio legítimo, una referencia incorrecta o un método distinto pueden explicarla.
3. Si no puedes leer un valor, ¿debes considerarlo limpio? No. Conserva el estado desconocido.

Para cada caso registra: observación, procedencia, por qué es comparable (o no), resultado esperado frente a observado, incertidumbre y siguiente paso seguro. Nunca subas identificadores reales de dispositivos, rutas privadas, registros en bruto ni capturas.

## Límites

Este experimento público no reproduce las cifras de pruebas registradas por la candidata de investigación privada. Las comprobaciones físicas Q01–Q10 en Windows 11 / Debian / Raspberry Pi del propietario siguen pendientes. No hay flasheo, reparación, recogida privilegiada ni cambios en el dispositivo. No implementa NIST SP 800-193; consulta las [directrices de resiliencia del firmware de NIST (EN)](https://csrc.nist.gov/pubs/sp/800/193/final) para el contexto de protección, detección y recuperación, y [Python hashlib (EN)](https://docs.python.org/3.12/library/hashlib.html) para la primitiva de digest.
