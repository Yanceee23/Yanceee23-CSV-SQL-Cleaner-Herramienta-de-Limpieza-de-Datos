import os
import pandas as pd


class GeneradorSQL:
    def __init__(self, cleaner, dest_dir: str):
        self.c = cleaner
        self.dest = dest_dir
        os.makedirs(dest_dir, exist_ok=True)

    def generar(self, tabla: str) -> str:
        path = os.path.join(self.dest, f"{tabla}.sql")
        lineas = []
        lineas.append("-- ============================================================")
        lineas.append("-- Script SQL Server generado automaticamente")
        lineas.append(f"-- Tabla    : {tabla}")
        lineas.append(f"-- Archivo  : {os.path.basename(self.c.filepath)}")
        lineas.append(f"-- Fecha    : {self.c.timestamp.strftime('%d/%m/%Y %H:%M:%S')}")
        lineas.append("-- ============================================================")
        lineas.append("")
        lineas.append(f"IF OBJECT_ID(N'dbo.{tabla}', N'U') IS NOT NULL")
        lineas.append(f"    DROP TABLE dbo.{tabla};")
        lineas.append("GO")
        lineas.append("")
        lineas.append(f"CREATE TABLE dbo.{tabla} (")
        cols = list(self.c.df.columns)
        col_defs = []
        for col in cols:
            sql_t = self.c.sql_type(col)
            nullable = "NULL" if self.c.df[col].isna().any() else "NOT NULL"
            col_defs.append(f"    [{col}] {sql_t} {nullable}")
        lineas.append(",\n".join(col_defs))
        lineas.append(");")
        lineas.append("GO")
        lineas.append("")
        for _, row in self.c.df.iterrows():
            valores = []
            for col in cols:
                val = row[col]
                if pd.isna(val):
                    valores.append("NULL")
                elif self.c.tipos_detectados.get(col) in ("INT", "FLOAT"):
                    valores.append(str(val))
                else:
                    val_str = str(val).replace("'", "''")
                    valores.append(f"N'{val_str}'")
            lineas.append(f"INSERT INTO dbo.{tabla} VALUES ({', '.join(valores)});")
        lineas.append("")
        lineas.append("GO")
        lineas.append(f"-- Total registros: {len(self.c.df)}")
        lineas.append("-- ============================================================")
        with open(path, "w", encoding="utf-8") as f:
            f.write("\n".join(lineas))
        return path


class SqlGeneratorSkill:
    def execute(self, cleaner, output_dir: str, table_name: str):
        os.makedirs(output_dir, exist_ok=True)
        generator = GeneradorSQL(cleaner, output_dir)
        sql_path = generator.generar(table_name)
        return sql_path
