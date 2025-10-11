import argparse
from pathlib import Path
import pandas as pd

from python_helpers.generate_cashflow_schedule import generate_schedule


def main():
    parser = argparse.ArgumentParser(description="Build cashflow schedule from CSV and export to CSV/XLSX")
    parser.add_argument("--input", default=str(Path("data/revenue.csv")), help="Input CSV with columns: Period,Revenue")
    parser.add_argument("--outdir", default=str(Path("build")), help="Output directory")
    args = parser.parse_args()

    in_path = Path(args.input)
    outdir = Path(args.outdir)
    outdir.mkdir(parents=True, exist_ok=True)

    df_rev = pd.read_csv(in_path)
    df_rev = df_rev.set_index("Period")["Revenue"]

    schedule = generate_schedule(df_rev, expense_ratio=0.6)
    schedule.index.name = "Period"

    # CSV
    csv_path = outdir / "cashflow_schedule.csv"
    schedule.to_csv(csv_path)

    # Excel
    xlsx_path = outdir / "cashflow_schedule.xlsx"
    with pd.ExcelWriter(xlsx_path, engine="openpyxl") as writer:
        schedule.to_excel(writer, sheet_name="Cashflow")

    print(f"Wrote: {csv_path}")
    print(f"Wrote: {xlsx_path}")


if __name__ == "__main__":
    main()

