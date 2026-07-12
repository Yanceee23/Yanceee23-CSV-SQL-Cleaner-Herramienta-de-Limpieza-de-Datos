# CSV Cleaner + SQL Server Generator

Este proyecto toma un CSV con problemas de calidad (duplicados, espacios, nulos, columnas vacías) y lo convierte en un resultado listo para análisis: un archivo Excel con formato, un script SQL Server y un reporte de limpieza. Además, ahora incorpora un flujo orientado a agente que puede sugerir reglas de limpieza antes de aplicar la transformación.

---

## 1. Descripción del proyecto

El sistema realiza cuatro tareas principales:

- Limpia archivos CSV: elimina espacios alrededor de valores, quita filas duplicadas, elimina columnas completamente vacías y aplica reglas para tratar nulos.
- Exporta el resultado a Excel con tres hojas: Datos Limpios, Resumen de Limpieza y Tipos de Datos.
- Genera un script SQL Server para crear la tabla y cargar los registros limpios.
- Produce un reporte .txt con métricas de limpieza y una vista previa de los datos finales.

Además, incluye un módulo de asistencia con IA que analiza una muestra del CSV y propone reglas de manejo para nulos y anomalías antes de ejecutar la limpieza.

---

## 2. Arquitectura

El flujo actual es el siguiente:

```mermaid
flowchart LR
    A[main.py] --> B[agent.py]
    B --> C[skills/ai_advisor_skill.py]
    B --> D[skills/csv_cleaner_skill.py]
    B --> E[skills/excel_export_skill.py]
    B --> F[skills/report_skill.py]
    B --> G[skills/sql_generator_skill.py]
    B --> H[ui/cli.py]
    B --> I[config.py]
```

- main.py actúa como punto de entrada.
- agent.py orquesta la ejecución de las skills.
- ui/cli.py encapsula los inputs y outputs de consola.
- config.py centraliza valores por defecto, rutas y la API key de OpenAI.

---

## 3. Skills del sistema

| Skill | Archivo | Responsabilidad |
|---|---|---|
| Asesor de IA | [skills/ai_advisor_skill.py](skills/ai_advisor_skill.py) | Analiza una muestra del CSV, calcula porcentaje de nulos por columna y devuelve sugerencias de reglas para nulos y anomalías. Si no hay API key, usa un modo degradado. |
| Limpieza de CSV | [skills/csv_cleaner_skill.py](skills/csv_cleaner_skill.py) | Implementa la lógica de limpieza: recorta espacios, elimina duplicados, quita columnas vacías y aplica la estrategia elegida para nulos. |
| Exportación a Excel | [skills/excel_export_skill.py](skills/excel_export_skill.py) | Genera el archivo Excel con las hojas de datos, resumen y tipos, usando openpyxl. |
| Generador de reportes | [skills/report_skill.py](skills/report_skill.py) | Crea el archivo .txt con métricas de limpieza, columnas eliminadas y vista previa de los datos. |
| Generador de SQL | [skills/sql_generator_skill.py](skills/sql_generator_skill.py) | Produce el script SQL Server con CREATE TABLE e INSERT INTO a partir del DataFrame limpio. |

---

## 4. Integración de IA

El módulo [skills/ai_advisor_skill.py](skills/ai_advisor_skill.py) funciona de esta manera:

1. Lee el CSV con pandas.
2. Toma una muestra de las primeras filas del archivo, junto con los tipos de columna y el porcentaje de nulos por columna.
3. Construye un payload de texto/JSON para la API de OpenAI, pidiéndole que devuelva:
   - un objeto de reglas para nulos por columna (`NULL`, `valor`, `eliminar`),
   - y una lista de anomalías detectadas.
4. Si la llamada a la API falla o no hay API key configurada, el módulo entra en modo degradado y usa reglas internas simples basadas en el porcentaje de nulos detectado.

La configuración de la API se toma desde [config.py](config.py), que lee la variable de entorno `OPENAI_API_KEY`.

---

## 5. Antes y después

La versión original estaba concentrada en archivos sueltos en la raíz: [version_anterior/PRINCIPAL.PY](version_anterior/PRINCIPAL.PY), [version_anterior/LIMPIADOR.PY](version_anterior/LIMPIADOR.PY), [version_anterior/GENERADOR_ARCHIVOS.PY](version_anterior/GENERADOR_ARCHIVOS.PY), [version_anterior/GENERADOR_REPORTES.PY](version_anterior/GENERADOR_REPORTES.PY) y [version_anterior/GENERADOR_SQL.PY](version_anterior/GENERADOR_SQL.PY).

En la nueva arquitectura:

- main.py se convirtió en el punto de entrada único.
- agent.py orquesta las tareas en lugar de mezclar la lógica con la consola.
- ui/cli.py encapsula todos los inputs y outputs de consola.
- config.py centraliza rutas, nombres por defecto y la API key.
- cada skill tiene una responsabilidad clara y puede extenderse sin modificar el flujo principal.

El problema de acoplamiento que se resolvió fue que antes la lógica de negocio, la interfaz y la configuración estaban mezcladas. Ahora están separadas en capas más claras y mantenibles.

---

## 6. Instalación y uso

### Requisitos

- Python 3.10 o superior
- Dependencias listadas en [Requerimientos.txt](Requerimientos.txt)

### Crear y activar el entorno virtual

En Windows PowerShell:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### Instalar dependencias

```powershell
python -m pip install --upgrade pip
pip install -r Requerimientos.txt
```

### Configurar la API de OpenAI (opcional)

Copia el archivo de ejemplo:

```powershell
Copy-Item .env.example .env
```

Edita [.env](.env) y define:

```env
OPENAI_API_KEY=tu_clave_aqui
```

### Ejecutar el proyecto

```powershell
python main.py
```

También se puede ejecutar de forma no interactiva pasando argumentos:

```powershell
python main.py tests\sample.csv --output-dir output --excel-name prueba --table-name Prueba --null-strategy NULL --no-interactive
```

---

## 7. Estructura de carpetas

El árbol actual del proyecto es el siguiente:

```text
DEVS IA/
├── .env.example
├── .gitignore
├── .pytest_cache/
├── .venv/
├── .vscode/
├── agent.py
├── config.py
├── legacy/
├── main.py
├── output/
├── README.md
├── reports/
├── Requerimientos.txt
├── skills/
│   ├── ai_advisor_skill.py
│   ├── csv_cleaner_skill.py
│   ├── excel_export_skill.py
│   ├── report_skill.py
│   └── sql_generator_skill.py
├── tests/
│   ├── sample.csv
│   └── test_refactor_smoke.py
├── ui/
│   └── cli.py
├── version_anterior/
│   ├── GENERADOR_ARCHIVOS.PY
│   ├── GENERADOR_REPORTES.PY
│   ├── GENERADOR_SQL.PY
│   ├── LIMPIADOR.PY
│   └── PRINCIPAL.PY
└── __pycache__/
```

---

## 8. Tests

El proyecto incluye un test de humo en [tests/test_refactor_smoke.py](tests/test_refactor_smoke.py).

Ese test verifica que el flujo principal pueda:

- crear un CSV de prueba en memoria,
- ejecutar main() con parámetros no interactivos,
- generar un archivo Excel,
- generar un archivo SQL,
- y generar un reporte .txt.

Para correrlo:

```powershell
pytest -q tests/test_refactor_smoke.py
```

O usando el intérprete del entorno virtual:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests/test_refactor_smoke.py
```
