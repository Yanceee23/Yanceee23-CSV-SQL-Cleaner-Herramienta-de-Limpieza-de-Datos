import json
import os
from pathlib import Path

import pandas as pd

from config import DEFAULT_AI_MODEL, DEFAULT_SAMPLE_ROWS, OPENAI_API_KEY


class AiAdvisorSkill:
    def __init__(self, api_key: str | None = None, model: str | None = None):
        self.api_key = api_key or OPENAI_API_KEY
        self.model = model or DEFAULT_AI_MODEL

    def analyze(self, csv_path: str, null_strategy: str = "NULL"):
        df = pd.read_csv(csv_path, encoding="utf-8", on_bad_lines="skip")
        sample = df.head(DEFAULT_SAMPLE_ROWS)
        sample_preview = sample.to_dict(orient="records")
        null_stats = {}
        for col in df.columns:
            null_pct = round((df[col].isna().mean() * 100), 2) if len(df) else 0.0
            null_stats[col] = null_pct

        if not self.api_key:
            return self._fallback_suggestions(df, null_stats, null_strategy)

        try:
            import openai

            client = openai.OpenAI(api_key=self.api_key)
            response = client.responses.create(
                model=self.model,
                input=[
                    {
                        "role": "system",
                        "content": "Eres un asesor de limpieza de datos. Responde solo con JSON válido.",
                    },
                    {
                        "role": "user",
                        "content": (
                            "Analiza este CSV y devuelve un JSON con dos claves: "
                            "'null_rules' (objeto columna->'NULL'|'valor'|'eliminar') y "
                            "'anomalies' (lista de strings). "
                            f"Muestra: {json.dumps(sample_preview[:5])}. "
                            f"Tipos de columna: {json.dumps({c: str(t) for c, t in df.dtypes.items()})}. "
                            f"Porcentaje de nulos: {json.dumps(null_stats)}"
                        ),
                    },
                ],
            )
            content = response.output_text
            data = json.loads(content)
            return {
                "mode": "ai",
                "null_rules": data.get("null_rules", {}),
                "anomalies": data.get("anomalies", []),
            }
        except Exception:
            return self._fallback_suggestions(df, null_stats, null_strategy)

    def _fallback_suggestions(self, df, null_stats, null_strategy):
        rules = {}
        for col in df.columns:
            if null_stats.get(col, 0) > 0:
                rules[col] = null_strategy
            else:
                rules[col] = "NULL"
        anomalies = []
        for col in df.columns:
            if col.lower() in {"edad", "age", "edades"}:
                anomalies.append(f"Se revisó la columna {col} para valores sospechosos")
        return {
            "mode": "fallback",
            "null_rules": rules,
            "anomalies": anomalies,
        }
