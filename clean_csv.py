"""
Normalize the raw Street Tree List CSV from data.sf.gov so that daily
diffs only reflect real changes to trees.

- Drops data_loaded_at, which is identical on every row and changes on
  every export, so it would otherwise make every tree look changed.
- Sorts rows by numeric treeid for a stable file order.

Usage: python clean_csv.py input.csv output.csv
"""

import csv
import sys

DROP_COLUMNS = {"data_loaded_at"}


def main(input_path, output_path):
    with open(input_path, newline="", encoding="utf-8") as fp:
        reader = csv.DictReader(fp)
        fieldnames = [f for f in reader.fieldnames if f not in DROP_COLUMNS]
        if "treeid" not in fieldnames:
            sys.exit(f"Expected a treeid column, got: {reader.fieldnames}")
        rows = list(reader)
    rows.sort(key=lambda r: int(r["treeid"]))
    with open(output_path, "w", newline="", encoding="utf-8") as fp:
        writer = csv.DictWriter(
            fp, fieldnames=fieldnames, extrasaction="ignore", lineterminator="\n"
        )
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    main(*sys.argv[1:])
