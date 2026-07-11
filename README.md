# CSV Cleaner + SQL Server Generator

Sistema de limpieza de archivos CSV con exportación automática a Excel y generación de scripts SQL Server.

---

## ¿Qué hace este proyecto?

Toma un archivo CSV sucio (con duplicados, nulos, espacios, etc.) y lo transforma en:

-  Un **Excel profesional** con formato, colores y 3 hojas (datos limpios, resumen y tipos)
-  Un **script SQL Server** listo para crear la tabla e insertar los datos
-  Un **reporte .txt** con estadísticas detalladas de la limpieza

---

##  Estructura del proyecto

```
DEVS IA/
│
├── PRINCIPAL.PY           # Punto de entrada, menú interactivo
├── LIMPIADOR.PY           # Clase CSVCleaner — limpia los datos
├── GENERADOR_ARCHIVOS.PY  # Clase GeneradorArchivos — exporta a Excel
├── GENERADOR_REPORTES.PY  # Clase GeneradorReportes — genera reporte .txt
├── GENERADOR_SQL.PY       # Clase GeneradorSQL — genera script SQL Server
├── Requerimientos.txt     # Librerías necesarias
└── README.md              # Este archivo
```

---

##  Instalación

### 1. Clonar o descargar el proyecto

### 2. Crear entorno virtual
```bash
python -m venv .venv
```

### 3. Activar entorno virtual
```bash
# Windows
.venv\Scripts\activate
```

### 4. Instalar dependencias
```bash
pip install -r Requerimientos.txt
```

---

##  Cómo usar

Desde la terminal, dentro de la carpeta del proyecto:

```bash
python PRINCIPAL.PY
```

El programa te pedirá:

1. **Ruta del archivo CSV** a limpiar
2. **Cómo manejar los nulos** (dejar como NULL, reemplazar por un valor, o eliminar filas)
3. **Nombre del archivo Excel** de salida
4. **Carpeta de salida** (por defecto crea una carpeta `output/`)
5. **Nombre de la tabla SQL Server**

---

##  Dependencias

```
pandas
openpyxl
numpy
```

---

##  ¿Qué limpia exactamente?

| Problema | Acción |
|---|---|
| Espacios en blanco | Se eliminan automáticamente |
| Filas duplicadas | Se eliminan |
| Columnas completamente vacías | Se eliminan |
| Valores nulos | Según tu elección |

---

##  Archivos generados

Todos se guardan en la carpeta `output/` (o la que elijas):

| Archivo | Descripción |
|---|---|
| `nombre.xlsx` | Excel con 3 hojas: datos, resumen y tipos |
| `tabla.sql` | Script para SQL Server |
| `reporte_YYYYMMDD_HHMMSS.txt` | Reporte de limpieza |

---

##  Desarrollado por

Yancy  Abarca — Analista de datos 