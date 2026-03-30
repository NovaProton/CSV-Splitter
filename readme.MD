# CSV Splitter

Splits a large CSV file into smaller files of 99 rows each, preserving the header row in every output file.

## Usage

```bash
python split_csv.py <input_file.csv>
```

## Example

Given a file called `products.csv` with 250 data rows:

```bash
python split_csv.py products.csv
```

This produces:

| File             | Rows |
|------------------|------|
| `products_1.csv` | 99   |
| `products_2.csv` | 99   |
| `products_3.csv` | 52   |

Each file includes the original header row from `products.csv`.

## Requirements

- Python 3.x
- No external dependencies (uses only the standard library)