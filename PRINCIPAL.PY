####Sistema de Limpieza de Archivos CSV, Conversión a Excel y Generación de Scripts SQL Server ###################

import os
import sys
from LIMPIADOR import CSVCleaner 
from GENERADOR_REPORTES import GeneradorReportes
from GENERADOR_ARCHIVOS import GeneradorArchivos
from GENERADOR_SQL import GeneradorSQL

LINEA = "─" * 55

def cls():
    os.system("cls" if os.name == "nt" else "clear")

def banner():
    print("\n" + "═" * 55)
    print("   CSV CLEANER + SQL SERVER GENERATOR")
    print("   Sistema Inteligente de Limpieza de Datos")
    print("═" * 55 + "\n")

def main():
    cls()
    banner()

    # 1. Seleccionar CSV
    while True:
        csv_path = input(" Ruta del archivo CSV: ").strip().strip('"')
        if os.path.exists(csv_path):
            break
        print("    Archivo no encontrado. Intenta de nuevo.\n")

    cleaner = CSVCleaner(csv_path)
    filas, cols = cleaner.info_inicial()
    print(f"\n    Archivo cargado")
    print(f"   • Filas    : {filas}")
    print(f"   • Columnas : {cols}")
    print(LINEA)

    # 2. Opción nulos
    print("\n ¿Cómo manejar valores nulos?")
    print("   1. Reemplazar por NULL (dejar vacíos)")
    print("   2. Reemplazar por un valor específico")
    print("   3. Eliminar filas con nulos")
    opcion = input("\n   Elige (1/2/3) [default=1]: ").strip() or "1"

    opcion_nulos = "NULL"
    valor_reemplazo = ""
    if opcion == "2":
        opcion_nulos = "valor"
        valor_reemplazo = input("   Valor de reemplazo: ").strip()
    elif opcion == "3":
        opcion_nulos = "eliminar"

    # 3. Limpiar
    print(f"\n{LINEA}")
    print(" Limpiando datos...")
    resultado = cleaner.limpiar(opcion_nulos=opcion_nulos, valor_reemplazo=valor_reemplazo)
    for k, v in resultado.items():
        print(f"   • {k}: {v}")

    # 4. Reporte
    print(f"\n{LINEA}")
    print(" Generando reporte...")
    gen_rep = GeneradorReportes(cleaner)
    rep_path = gen_rep.generar()
    print(f"   ✔ {os.path.basename(rep_path)}")

    # 5. Nombre Excel
    print(f"\n{LINEA}")
    nombre = input(" ¿Cómo llamar el archivo Excel? (sin .xlsx): ").strip() or "datos_limpios"
    dest = input("Carpeta de salida [Enter = ./output]: ").strip()
    if not dest:
        dest = os.path.join(os.path.dirname(__file__), "output")
    os.makedirs(dest, exist_ok=True)

    gen_arch = GeneradorArchivos(cleaner, dest)
    xlsx_path = gen_arch.exportar_excel(nombre)
    print(f"   {os.path.basename(xlsx_path)}")

    import shutil
    shutil.copy(rep_path, os.path.join(dest, os.path.basename(rep_path)))
    print(f"    Reporte copiado")

    # 6. SQL
    print(f"\n{LINEA}")
    tabla = input("🗄️  Nombre de la tabla SQL Server: ").strip() or "MiTabla"
    gen_sql = GeneradorSQL(cleaner, dest)
    sql_path = gen_sql.generar(tabla)
    print(f"    {os.path.basename(sql_path)}")

    print(f"\n{'═' * 55}")
    print("    PROCESO COMPLETADO")
    print(f"    Archivos en: {dest}")
    print("═" * 55 + "\n")


if __name__ == "__main__":
    main()
