import os
from pathlib import Path

from config import DEFAULT_EXCEL_NAME, DEFAULT_NULL_STRATEGY, DEFAULT_REPLACEMENT_VALUE, DEFAULT_TABLE_NAME, get_output_dir
from skills.ai_advisor_skill import AiAdvisorSkill
from skills.csv_cleaner_skill import CsvCleanerSkill
from skills.excel_export_skill import ExcelExportSkill
from skills.report_skill import ReportSkill
from skills.sql_generator_skill import SqlGeneratorSkill


class CleaningAgent:
    def __init__(self, skills=None):
        self.skills = skills or {
            "ai": AiAdvisorSkill(),
            "csv": CsvCleanerSkill(),
            "excel": ExcelExportSkill(),
            "report": ReportSkill(),
            "sql": SqlGeneratorSkill(),
        }

    def run(self, csv_path: str, null_strategy: str = DEFAULT_NULL_STRATEGY, replacement_value: str = DEFAULT_REPLACEMENT_VALUE, output_dir: str | None = None, excel_name: str = DEFAULT_EXCEL_NAME, table_name: str = DEFAULT_TABLE_NAME, interactive: bool = True):
        output_dir = str(get_output_dir(output_dir))
        os.makedirs(output_dir, exist_ok=True)

        if interactive:
            from ui.cli import CLI
            ui = CLI()
            ui.print_banner()
            csv_path = ui.prompt_csv_path()
            null_strategy, replacement_value = ui.prompt_null_strategy()
            excel_name, output_dir = ui.prompt_output()
            table_name = ui.prompt_table_name()

        suggestions = self.skills["ai"].analyze(csv_path, null_strategy=null_strategy)
        if interactive:
            from ui.cli import CLI
            CLI().display_suggestions(suggestions)

        cleaning_result = self.skills["csv"].execute(csv_path, null_strategy=null_strategy, replacement_value=replacement_value)
        cleaner = cleaning_result["cleaner"]

        report_path = self.skills["report"].execute(cleaner, output_dir)
        excel_path = self.skills["excel"].execute(cleaner, output_dir, excel_name)
        sql_path = self.skills["sql"].execute(cleaner, output_dir, table_name)

        return {
            "cleaner": cleaner,
            "suggestions": suggestions,
            "report_path": report_path,
            "excel_path": excel_path,
            "sql_path": sql_path,
            "output_dir": output_dir,
        }
