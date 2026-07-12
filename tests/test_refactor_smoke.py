import os
import shutil
import tempfile
import unittest

from main import main


class RefactorSmokeTest(unittest.TestCase):
    def test_main_can_process_sample_csv(self):
        root = os.path.dirname(os.path.dirname(__file__))
        sample_path = os.path.join(root, "tests", "sample.csv")
        with open(sample_path, "w", encoding="utf-8") as fh:
            fh.write("nombre,edad,ciudad\n")
            fh.write("Ana,25,Bogotá\n")
            fh.write("Ana,,Bogotá\n")
            fh.write("Luis,30,\n")

        out_dir = tempfile.mkdtemp(prefix="csv-cleaner-test-", dir=root)
        try:
            result = main(
                csv_path=sample_path,
                output_dir=out_dir,
                excel_name="prueba",
                table_name="Prueba",
                null_strategy="NULL",
                replacement_value="",
                interactive=False,
            )
            self.assertTrue(result["excel_path"].endswith(".xlsx"))
            self.assertTrue(os.path.exists(result["excel_path"]))
            self.assertTrue(os.path.exists(result["sql_path"]))
            self.assertTrue(os.path.exists(result["report_path"]))
        finally:
            shutil.rmtree(out_dir, ignore_errors=True)


if __name__ == "__main__":
    unittest.main()
