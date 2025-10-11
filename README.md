# Financial-Model-Templates

![Build](https://github.com/trisonssolutions/Financial-Model-Templates/actions/workflows/build-artifacts.yml/badge.svg?branch=main)

Clean, CFO-friendly Excel and Python templates for FP&A.

- Budgeting/forecast workbooks (Excel)
- Python helpers to generate schedules and sanity checks
- Guidance on version control and refresh workflows

## Quick start

```
python -m venv .venv
.venv/Scripts/activate
pip install -r requirements.txt
python tools/build_cashflow_from_csv.py --input data/revenue.csv --outdir build
```

Artifacts are written to `build/` (CSV and .xlsx). CI uploads them to the workflow run as artifacts.


