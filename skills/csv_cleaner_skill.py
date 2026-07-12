import numpy as np
import pandas as pd
from datetime import datetime


class CSVCleaner:
    def __init__(self, filepath: str):
        self.filepath = filepath
        self.df_original = pd.read_csv(filepath, encoding="utf-8", on_bad_lines="skip")
        self.df = self.df_original.copy()
        self.timestamp = datetime.now()
        self.filas_originales = len(self.df_original)
        self.cols_originales = len(self.df_original.columns)
        self.duplicados_eliminados = 0
        self.nulos_encontrados = 0
        self.nulos_corregidos = 0
        self.columnas_eliminadas = []
        self.tipos_detectados = {}

    def info_inicial(self):
        return self.filas_originales, self.cols_originales

    def limpiar(self, opcion_nulos="NULL", valor_reemplazo=""):
        resultado = {}
        for col in self.df.select_dtypes(include="object").columns:
            self.df[col] = self.df[col].apply(lambda x: x.strip() if isinstance(x, str) else x)
        resultado["Espacios eliminados"] = "OK"
        antes = len(self.df)
        self.df.drop_duplicates(inplace=True)
        self.df.reset_index(drop=True, inplace=True)
        self.duplicados_eliminados = antes - len(self.df)
        resultado["Duplicados eliminados"] = self.duplicados_eliminados
        cols_vacias = [c for c in self.df.columns if self.df[c].isna().all()]
        if cols_vacias:
            self.df.drop(columns=cols_vacias, inplace=True)
            self.columnas_eliminadas = cols_vacias
        resultado["Columnas vacias eliminadas"] = len(cols_vacias)
        self.nulos_encontrados = int(self.df.isna().sum().sum())
        if opcion_nulos == "NULL":
            self.nulos_corregidos = 0
            resultado["Nulos"] = f"{self.nulos_encontrados} encontrados -> se dejan como NULL"
        elif opcion_nulos == "valor" and valor_reemplazo != "":
            for col in self.df.columns:
                if self.df[col].isna().any():
                    if self.df[col].dtype in [np.float64, np.int64]:
                        try:
                            self.df[col] = self.df[col].fillna(float(valor_reemplazo))
                        except ValueError:
                            self.df[col] = self.df[col].fillna(valor_reemplazo)
                    else:
                        self.df[col] = self.df[col].fillna(valor_reemplazo)
            self.nulos_corregidos = self.nulos_encontrados
            resultado["Nulos reemplazados por"] = f"'{valor_reemplazo}'"
        elif opcion_nulos == "eliminar":
            antes2 = len(self.df)
            self.df.dropna(inplace=True)
            self.df.reset_index(drop=True, inplace=True)
            resultado["Filas con nulos eliminadas"] = antes2 - len(self.df)
        self.tipos_detectados = self._detectar_tipos()
        resultado["Filas finales"] = len(self.df)
        return resultado

    def _detectar_tipos(self):
        tipos = {}
        for col in self.df.columns:
            serie = self.df[col].dropna()
            if serie.empty:
                tipos[col] = "VARCHAR"
                continue
            try:
                converted = pd.to_numeric(serie, errors="raise")
                if (converted == converted.astype(int)).all():
                    tipos[col] = "INT"
                else:
                    tipos[col] = "FLOAT"
                continue
            except Exception:
                pass
            try:
                pd.to_datetime(serie, errors="raise", infer_datetime_format=True)
                tipos[col] = "DATE"
                continue
            except Exception:
                pass
            tipos[col] = "VARCHAR"
        return tipos

    def sql_type(self, col: str) -> str:
        t = self.tipos_detectados.get(col, "VARCHAR")
        if t == "INT":
            return "INT"
        if t == "FLOAT":
            return "DECIMAL(18,4)"
        if t == "DATE":
            return "DATE"
        max_len = self.df[col].astype(str).str.len().max()
        max_len = max(50, int(max_len) + 20) if pd.notna(max_len) else 255
        return f"VARCHAR({max_len})"


class CsvCleanerSkill:
    def __init__(self, cleaner: CSVCleaner | None = None):
        self.cleaner = cleaner

    def execute(self, csv_path: str, null_strategy: str = "NULL", replacement_value: str = ""):
        cleaner = self.cleaner or CSVCleaner(csv_path)
        result = cleaner.limpiar(opcion_nulos=null_strategy, valor_reemplazo=replacement_value)
        return {
            "cleaner": cleaner,
            "result": result,
        }
