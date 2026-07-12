import os
from datetime import datetime


class GeneradorReportes:
    def __init__(self, cleaner):
        self.c = cleaner
        self.reports_dir = os.path.join(os.path.dirname(__file__), "..", "reports")
        os.makedirs(self.reports_dir, exist_ok=True)

    def generar(self) -> str:
        ts = self.c.timestamp.strftime("%Y%m%d_%H%M%S")
        path = os.path.join(self.reports_dir, f"reporte_limpieza_{ts}.txt")

        lineas = [
            "=" * 60,
            "   REPORTE DE LIMPIEZA DE DATOS",
            "=" * 60,
            f"Archivo origen  : {os.path.basename(self.c.filepath)}",
            f"Fecha/Hora      : {self.c.timestamp.strftime('%d/%m/%Y %H:%M:%S')}",
            "-" * 60,
            "ESTADISTICAS GENERALES",
            "-" * 60,
            f"Filas originales        : {self.c.filas_originales}",
            f"Filas finales           : {len(self.c.df)}",
            f"Columnas originales     : {self.c.cols_originales}",
            f"Columnas finales        : {len(self.c.df.columns)}",
            "",
            "DETALLES DE LIMPIEZA",
            "-" * 60,
            f"Duplicados eliminados   : {self.c.duplicados_eliminados}",
            f"Nulos encontrados       : {self.c.nulos_encontrados}",
            f"Nulos corregidos        : {self.c.nulos_corregidos}",
            f"Columnas eliminadas     : {len(self.c.columnas_eliminadas)}",
        ]

        if self.c.columnas_eliminadas:
            lineas.append(f"  -> {', '.join(self.c.columnas_eliminadas)}")

        lineas += [
            "",
            "TIPOS DE DATOS DETECTADOS",
            "-" * 60,
        ]
        for col, tipo in self.c.tipos_detectados.items():
            lineas.append(f"  {col:<30} {tipo}")

        lineas += [
            "",
            "VISTA PREVIA (primeras 5 filas)",
            "-" * 60,
            self.c.df.head(5).to_string(index=False),
            "",
            "=" * 60,
            "   FIN DEL REPORTE",
            "=" * 60,
        ]

        with open(path, "w", encoding="utf-8") as f:
            f.write("\n".join(lineas))

        return path


class ReportSkill:
    def execute(self, cleaner, output_dir: str):
        generator = GeneradorReportes(cleaner)
        report_path = generator.generar()
        return report_path
