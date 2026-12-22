import sys
import tempfile
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parents[1] / "src"))
from weather import read_temperatures, summarize

class WeatherTests(unittest.TestCase):
    def test_sample_summary(self):
        rows = read_temperatures(Path(__file__).parents[1] / "examples" / "sample.csv")
        self.assertEqual(summarize(rows), {"count": 3, "mean_c": 19.666666666666668, "min_c": 18.0, "max_c": 21.5})
    def test_bad_value(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "bad.csv"; path.write_text("date,temperature_c\nx,nan\n", encoding="utf-8")
            with self.assertRaises(ValueError): read_temperatures(path)

if __name__ == "__main__": unittest.main()
