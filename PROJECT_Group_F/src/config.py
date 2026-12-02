"""Paths and settings shared by every module.

Keep the folder paths as they are. Change the settings under "Your project" for your data.
Everything marked EXAMPLE belongs to the fuel-price example and should be replaced.
"""

from pathlib import Path

# Folders (relative to the project folder, so the project runs on any computer)
ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = ROOT / "data" / "raw"
PROCESSED_DIR = ROOT / "data" / "processed"
TABLES_DIR = ROOT / "outputs" / "tables"
FIGURES_DIR = ROOT / "outputs" / "figures"
PRODUCT_DIR = ROOT / "product"

# Your project
PRODUCT = "dashboard.qmd"  # "dashboard.qmd" (Option A) or "graphs.qmd" (Option B); delete the other file
RAW_FILE = RAW_DIR / "formal_wages.csv"
PROCESSED_FILE = PROCESSED_DIR / "formal_wages_cleaned.csv"

# EXAMPLE settings: the fuel series to analyse, with the labels readers see.
# A dictionary keeps codes and labels together, so a label is typed only once.
DEMOGRAPHIC_COLUMNS = ["sex", "ethnicity", "age"]

WAGE_COLUMN = "wages_median"

EMPLOYEE_COLUMN = "employees"

GROUP_ORDER = {
    "sex": ["male", "female"],
    "ethnicity": ["bumi", "chinese", "indian", "other"],
    "age": [
        "below_20", "20-24", "25-29", "30-34",
        "35-39", "40-44", "45-49", "50-54",
        "55-59", "60-64", "65_above"
    ]
}