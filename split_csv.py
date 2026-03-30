import csv
import sys
import os
import math

def split_csv(input_file, rows_per_chunk=99):
    base, ext = os.path.splitext(input_file)

    with open(input_file, "r", newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        header = next(reader)
        rows = list(reader)

    total_chunks = math.ceil(len(rows) / rows_per_chunk)
    print(f"Total rows: {len(rows)}")
    print(f"Splitting into {total_chunks} files of up to {rows_per_chunk} rows each...\n")

    for i in range(total_chunks):
        chunk = rows[i * rows_per_chunk : (i + 1) * rows_per_chunk]
        output_file = f"{base}_{i + 1}{ext}"

        with open(output_file, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(header)
            writer.writerows(chunk)

        print(f"  {output_file}  ({len(chunk)} rows)")

    print(f"\nDone! {total_chunks} files created.")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python split_csv.py <input_file.csv>")
        sys.exit(1)

    split_csv(sys.argv[1])