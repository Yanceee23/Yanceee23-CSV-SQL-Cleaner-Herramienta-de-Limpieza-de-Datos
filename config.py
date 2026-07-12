import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = BASE_DIR / "output"
REPORTS_DIR = BASE_DIR / "reports"
DEFAULT_EXCEL_NAME = "datos_limpios"
DEFAULT_TABLE_NAME = "MiTabla"
DEFAULT_NULL_STRATEGY = "NULL"
DEFAULT_REPLACEMENT_VALUE = ""
DEFAULT_AI_MODEL = "gpt-4o-mini"
DEFAULT_SAMPLE_ROWS = 20
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")


def get_output_dir(custom_dir: str | None = None) -> Path:
    if custom_dir:
        return Path(custom_dir).expanduser().resolve()
    return OUTPUT_DIR
