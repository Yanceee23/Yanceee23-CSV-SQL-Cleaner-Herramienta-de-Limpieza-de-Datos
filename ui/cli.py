import os

from config import DEFAULT_EXCEL_NAME, DEFAULT_NULL_STRATEGY, DEFAULT_REPLACEMENT_VALUE, DEFAULT_TABLE_NAME, get_output_dir


class CLI:
    def __init__(self):
        self.banner = "CSV CLEANER + SQL SERVER GENERATOR"

    def print_banner(self):
        print("\n" + "═" * 55)
        print("   " + self.banner)
        print("   Sistema Inteligente de Limpieza de Datos")
        print("═" * 55 + "\n")

    def prompt_csv_path(self):
        while True:
            csv_path = input(" Ruta del archivo CSV: ").strip().strip('"')
            if os.path.exists(csv_path):
                return csv_path
            print("    Archivo no encontrado. Intenta de nuevo.\n")

    def prompt_null_strategy(self):
        print("\n ¿Cómo manejar valores nulos?")
        print("   1. Reemplazar por NULL (dejar vacíos)")
        print("   2. Reemplazar por un valor específico")
        print("   3. Eliminar filas con nulos")
        opcion = input("\n   Elige (1/2/3) [default=1]: ").strip() or "1"
        if opcion == "2":
            replacement_value = input("   Valor de reemplazo: ").strip()
            return "valor", replacement_value
        if opcion == "3":
            return "eliminar", ""
        return DEFAULT_NULL_STRATEGY, DEFAULT_REPLACEMENT_VALUE

    def prompt_output(self):
        excel_name = input(" ¿Cómo llamar el archivo Excel? (sin .xlsx): ").strip() or DEFAULT_EXCEL_NAME
        output_dir = input("Carpeta de salida [Enter = ./output]: ").strip()
        if not output_dir:
            output_dir = str(get_output_dir())
        return excel_name, output_dir

    def prompt_table_name(self):
        return input("🗄️  Nombre de la tabla SQL Server: ").strip() or DEFAULT_TABLE_NAME

    def display_suggestions(self, suggestions):
        print("\n Sugerencias del asesor de datos:")
        for col, rule in suggestions.get("null_rules", {}).items():
            print(f"   • {col}: {rule}")
        if suggestions.get("anomalies"):
            print("   • Anomalías detectadas:")
            for anomaly in suggestions["anomalies"]:
                print(f"      - {anomaly}")

    def display_results(self, output_dir: str):
        print(f"\n{'═' * 55}")
        print("    PROCESO COMPLETADO")
        print(f"    Archivos en: {output_dir}")
        print("═" * 55 + "\n")
