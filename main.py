from pathlib import Path
import pandas as pd
import sys

SOURCE_FILE = Path(r"\\Es001vs0178\kpi_pbi_project\PROJECTS\Test_Azure\Test_read.xlsx")
TARGET_FILE = Path(r"\\Es001vs0178\kpi_pbi_project\PROJECTS\Test_Azure\Test_save.xlsx")

if not SOURCE_FILE.exists():
    print(f"ERROR: Source file not found: {SOURCE_FILE}")
    sys.exit(1)

df = pd.read_excel(SOURCE_FILE)

if df.empty:
    print("ERROR: Excel file is empty")
    sys.exit(2)

df.to_excel(TARGET_FILE, index=False)

print("SUCCESS: File processed")