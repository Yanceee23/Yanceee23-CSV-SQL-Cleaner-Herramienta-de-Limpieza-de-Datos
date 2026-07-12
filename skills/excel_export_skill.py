import os
import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter


class GeneradorArchivos:
    def __init__(self, cleaner, dest_dir: str):
        self.c = cleaner
        self.dest = dest_dir
        os.makedirs(dest_dir, exist_ok=True)

    def exportar_excel(self, nombre: str) -> str:
        nombre = nombre.replace(".xlsx", "").strip()
        path = os.path.join(self.dest, f"{nombre}.xlsx")

        wb = Workbook()

        AZUL_HEADER = "2E4057"
        AZUL_CLARO = "D6EAF8"
        VERDE = "A9DFBF"
        BLANCO = "FFFFFF"

        header_font = Font(name="Arial", bold=True, color="FFFFFF", size=11)
        header_fill = PatternFill("solid", start_color=AZUL_HEADER)
        header_align = Alignment(horizontal="center", vertical="center", wrap_text=True)
        thin = Side(style="thin", color="AAAAAA")
        border = Border(left=thin, right=thin, top=thin, bottom=thin)

        ws = wb.active
        ws.title = "Datos Limpios"

        cols = list(self.c.df.columns)
        for ci, col in enumerate(cols, 1):
            cell = ws.cell(row=1, column=ci, value=col)
            cell.font = header_font
            cell.fill = header_fill
            cell.alignment = header_align
            cell.border = border

        alt_fill = PatternFill("solid", start_color=AZUL_CLARO)
        normal_fill = PatternFill("solid", start_color=BLANCO)

        for ri, row in enumerate(self.c.df.itertuples(index=False), 2):
            fill = alt_fill if ri % 2 == 0 else normal_fill
            for ci, val in enumerate(row, 1):
                cell = ws.cell(row=ri, column=ci, value=val if pd.notna(val) else None)
                cell.fill = fill
                cell.border = border
                cell.font = Font(name="Arial", size=10)
                cell.alignment = Alignment(vertical="center")

        ws.row_dimensions[1].height = 30
        for ci, col in enumerate(cols, 1):
            max_w = max(len(str(col)), self.c.df[col].astype(str).str.len().max() or 10)
            ws.column_dimensions[get_column_letter(ci)].width = min(max_w + 4, 40)

        ws.freeze_panes = "A2"
        ws.auto_filter.ref = ws.dimensions

        ws2 = wb.create_sheet("Resumen de Limpieza")
        ws2.sheet_view.showGridLines = False
        ws2["B2"] = "REPORTE DE LIMPIEZA"
        ws2["B2"].font = Font(name="Arial", bold=True, size=14, color="2E4057")

        datos = [
            ("Archivo origen", os.path.basename(self.c.filepath)),
            ("Fecha/Hora", self.c.timestamp.strftime("%d/%m/%Y %H:%M:%S")),
            ("", ""),
            ("Filas originales", self.c.filas_originales),
            ("Filas finales", len(self.c.df)),
            ("Columnas originales", self.c.cols_originales),
            ("Columnas finales", len(self.c.df.columns)),
            ("", ""),
            ("Duplicados eliminados", self.c.duplicados_eliminados),
            ("Nulos encontrados", self.c.nulos_encontrados),
            ("Nulos corregidos", self.c.nulos_corregidos),
            ("Columnas eliminadas", len(self.c.columnas_eliminadas)),
        ]

        for i, (lbl, val) in enumerate(datos, 4):
            if lbl:
                ws2.cell(row=i, column=2, value=lbl).font = Font(name="Arial", bold=True, size=11)
                ws2.cell(row=i, column=3, value=val).font = Font(name="Arial", size=11)

        ws2.column_dimensions["B"].width = 28
        ws2.column_dimensions["C"].width = 30

        ws3 = wb.create_sheet("Tipos de Datos")
        for ci, titulo in enumerate(["Columna", "Tipo", "Tipo SQL Server"], 1):
            cell = ws3.cell(row=1, column=ci, value=titulo)
            cell.font = header_font
            cell.fill = header_fill
            cell.alignment = header_align

        for i, (col, tipo) in enumerate(self.c.tipos_detectados.items(), 2):
            ws3.cell(row=i, column=1, value=col)
            ws3.cell(row=i, column=2, value=tipo)
            ws3.cell(row=i, column=3, value=self.c.sql_type(col))

        for col_letter in ["A", "B", "C"]:
            ws3.column_dimensions[col_letter].width = 25

        wb.save(path)
        return path


class ExcelExportSkill:
    def execute(self, cleaner, output_dir: str, excel_name: str):
        os.makedirs(output_dir, exist_ok=True)
        generator = GeneradorArchivos(cleaner, output_dir)
        excel_path = generator.exportar_excel(excel_name)
        return excel_path
