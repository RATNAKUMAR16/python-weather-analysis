import argparse
import csv
import math
import statistics
from pathlib import Path


def read_temperatures(path: Path) -> list[tuple[str, float]]:
    rows = []
    with path.open(newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        if not reader.fieldnames or not {"date", "temperature_c"}.issubset(reader.fieldnames):
            raise ValueError("CSV requires date and temperature_c columns")
        for number, row in enumerate(reader, 2):
            try: value = float(row["temperature_c"])
            except (TypeError, ValueError) as error: raise ValueError(f"invalid temperature at row {number}") from error
            if not math.isfinite(value): raise ValueError(f"non-finite temperature at row {number}")
            date = row["date"].strip()
            if not date: raise ValueError(f"missing date at row {number}")
            rows.append((date, value))
    if not rows: raise ValueError("CSV contains no data rows")
    return rows


def summarize(rows: list[tuple[str, float]]) -> dict[str, float | int]:
    values = [value for _, value in rows]
    if not values: raise ValueError("at least one temperature is required")
    return {"count": len(values), "mean_c": statistics.fmean(values), "min_c": min(values), "max_c": max(values)}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("csv_file", type=Path)
    args = parser.parse_args()
    print(summarize(read_temperatures(args.csv_file)))

if __name__ == "__main__": main()
