
"""Stage 3b: clean and prepare the formal wages dataset."""

import pandas as pd

from src import config


def clean(raw: pd.DataFrame) -> pd.DataFrame:
    """Prepare a tidy dataset with demographic dimension and group labels."""

    # Start with a copy so the original raw data remains unchanged.
    df = raw.copy()

    # Standardise column names and demographic labels.
    df.columns = df.columns.str.strip().str.lower()

    for column in ["sex", "ethnicity", "age"]:
        df[column] = df[column].astype(str).str.strip().str.lower()

    # Convert the date column into a proper datetime format.
    df["date"] = pd.to_datetime(df["date"])

    # Create new columns to identify each demographic breakdown.
    df["dimension"] = "overall"
    df["group"] = "overall"

    # Identify gender breakdown rows.
    sex_mask = df["sex"] != "both"
    df.loc[sex_mask, "dimension"] = "sex"
    df.loc[sex_mask, "group"] = df.loc[sex_mask, "sex"]

    # Identify ethnicity breakdown rows.
    ethnicity_mask = df["ethnicity"] != "overall"
    df.loc[ethnicity_mask, "dimension"] = "ethnicity"
    df.loc[ethnicity_mask, "group"] = df.loc[
        ethnicity_mask, "ethnicity"
    ]

    # Identify age breakdown rows.
    age_mask = df["age"] != "overall"
    df.loc[age_mask, "dimension"] = "age"
    df.loc[age_mask, "group"] = df.loc[age_mask, "age"]

    # Add year and month for time-based analysis.
    df["year"] = df["date"].dt.year
    df["month"] = df["date"].dt.month

    # Convert text categories into categorical data types.
    df["dimension"] = df["dimension"].astype("category")
    df["group"] = df["group"].astype("category")

    # Sort records by date and demographic dimension.
    df = df.sort_values(
        ["date", "dimension", "group"]
    ).reset_index(drop=True)

    # Check that cleaning has not unexpectedly removed any records.
    if len(df) != len(raw):
        raise ValueError(
            f"Cleaning changed the row count from {len(raw)} to {len(df)}"
        )

    return df[
        [
            "date",
            "year",
            "month",
            "dimension",
            "group",
            "sex",
            "ethnicity",
            "age",
            "employees",
            "wages_median"
        ]
    ]


def read_processed(path=config.PROCESSED_FILE) -> pd.DataFrame:
    """Read the processed dataset."""

    df = pd.read_csv(path, parse_dates=["date"])

    df["dimension"] = df["dimension"].astype("category")
    df["group"] = df["group"].astype("category")

    return df
