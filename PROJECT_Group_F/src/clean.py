"""Stage 3b: clean and prepare the formal wages dataset."""

import pandas as pd

from src import config


def clean(raw: pd.DataFrame) -> pd.DataFrame:
    """Prepare a tidy wage dataset with standardised demographic categories."""

    # Start with a copy so the original raw data remains unchanged.
    df = raw.copy()

    # Standardise column names so filtering and analysis use one consistent form.
    df.columns = df.columns.str.strip().str.lower()

    # Standardise demographic labels and store them as categories.
    # These columns contain a fixed set of values and are used repeatedly for grouping and comparisons.
    for column in ["sex", "ethnicity", "age"]:
        df[column] = (df[column]
                      .astype(str)
                      .str.strip()
                      .str.lower()
                      .astype("category")
                      )

    # Convert dates into datetime objects. Invalid dates stop the pipeline.
    df["date"] = pd.to_datetime(df["date"], errors="raise")

    # Extract year and month from the date. These fields are used in yearly and monthly wage comparisons.
    df["year"] = df["date"].dt.year
    df["month"] = df["date"].dt.month

    # Sort records into a consistent order so tables and analyses are reproducible.
    df = df.sort_values(["date", "sex", "ethnicity", "age"]).reset_index(drop=True)

    # Check that cleaning has not unexpectedly removed any records.
    if len(df) != len(raw):
        raise ValueError(
            f"Cleaning changed the row count from {len(raw)} to {len(df)}"
        )

    return df[
        ["date","year","month","sex",
        "ethnicity", "age","employees","wages_median"
        ]
    ]


def read_processed(path=config.PROCESSED_FILE) -> pd.DataFrame:
    """Read the processed dataset."""
    
    df = pd.read_csv(path, parse_dates=["date"])

    for column in ["sex", "ethnicity", "age"]:
        df[column] = df[column].astype("category")
    return df