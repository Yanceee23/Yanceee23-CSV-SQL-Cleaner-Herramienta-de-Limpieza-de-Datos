import argparse
import sys

from agent import CleaningAgent
from ui.cli import CLI


def parse_args(argv=None):
    parser = argparse.ArgumentParser(description="CSV Cleaner + SQL Server Generator")
    parser.add_argument("csv_path", nargs="?", default=None)
    parser.add_argument("--output-dir", default=None)
    parser.add_argument("--excel-name", default=None)
    parser.add_argument("--table-name", default=None)
    parser.add_argument("--null-strategy", default=None, choices=["NULL", "valor", "eliminar"])
    parser.add_argument("--replacement-value", default=None)
    parser.add_argument("--no-interactive", action="store_true")
    return parser.parse_args(argv or sys.argv[1:])


def main(csv_path=None, output_dir=None, excel_name=None, table_name=None, null_strategy=None, replacement_value=None, interactive=True):
    agent = CleaningAgent()
    if interactive and csv_path is None:
        args = parse_args()
        if args.csv_path:
            csv_path = args.csv_path
        output_dir = args.output_dir or output_dir
        excel_name = args.excel_name or excel_name
        table_name = args.table_name or table_name
        null_strategy = args.null_strategy or null_strategy
        replacement_value = args.replacement_value or replacement_value
        interactive = not args.no_interactive

    if interactive:
        cli = CLI()
        cli.print_banner()
        csv_path = csv_path or cli.prompt_csv_path()
        null_strategy, replacement_value = cli.prompt_null_strategy() if null_strategy is None else (null_strategy, replacement_value or "")
        excel_name, output_dir = cli.prompt_output() if excel_name is None or output_dir is None else (excel_name, output_dir)
        table_name = cli.prompt_table_name() if table_name is None else table_name

    return agent.run(
        csv_path=csv_path,
        null_strategy=null_strategy or "NULL",
        replacement_value=replacement_value or "",
        output_dir=output_dir,
        excel_name=excel_name or "datos_limpios",
        table_name=table_name or "MiTabla",
        interactive=False,
    )


if __name__ == "__main__":
    main()
