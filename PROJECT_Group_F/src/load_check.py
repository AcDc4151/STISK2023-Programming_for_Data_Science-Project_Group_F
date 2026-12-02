
"""Stage 2 and 3a: read and check the raw wage dataset."""

import pandas as pd

from src import config


EXPECTED_COLUMNS = [
    "date",
    "sex",
    "ethnicity",
    "age",
    "employees",
    "wages_median"
]

VALID_SEX = ["both", "male", "female"]

VALID_ETHNICITY = [
    "overall", "bumi", "chinese", "indian", "other"
]

VALID_AGE = [
    "overall", "below_20", "20-24", "25-29",
    "30-34", "35-39", "40-44", "45-49",
    "50-54", "55-59", "60-64", "65_above"
]


def read_raw(path=config.RAW_FILE) -> pd.DataFrame:
    """Read the original wage CSV file."""
    return pd.read_csv(path)


def check_raw(raw: pd.DataFrame) -> pd.DataFrame:
    """Check the structure, categories and values of the raw dataset."""

    missing_columns = [
        column for column in EXPECTED_COLUMNS
        if column not in raw.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing columns: {missing_columns}"
        )

    # Check 1: all required columns are present.
    columns_ok = list(raw.columns) == EXPECTED_COLUMNS

    # Check 2: no missing values.
    missing_ok = not raw[EXPECTED_COLUMNS].isna().any().any()

    # Check 3: dates follow YYYY-MM-DD format.
    date_ok = raw["date"].astype(str).str.fullmatch(
        r"\d{4}-\d{2}-\d{2}"
    ).all()

    # Check 4: dates are valid and represent the first day of each month.
    parsed_dates = pd.to_datetime(raw["date"], errors="coerce")
    valid_dates_ok = (
        parsed_dates.notna().all()
        and (parsed_dates.dt.day == 1).all()
    )

    # Check 5: demographic categories contain only allowed values.
    categories_ok = (
        raw["sex"].isin(VALID_SEX).all()
        and raw["ethnicity"].isin(VALID_ETHNICITY).all()
        and raw["age"].isin(VALID_AGE).all()
    )

    # Check 6: no duplicate demographic records for the same month.
    duplicates_ok = not raw.duplicated(
        ["date", "sex", "ethnicity", "age"]
    ).any()

    # Check 7: employee numbers and median wages are positive.
    values_ok = (
        (raw["employees"] > 0).all()
        and (raw["wages_median"] > 0).all()
    )

    # Check 8: each row represents at most one demographic breakdown.
    specific_dimensions = (
        (raw["sex"] != "both").astype(int)
        + (raw["ethnicity"] != "overall").astype(int)
        + (raw["age"] != "overall").astype(int)
    )

    dimension_ok = (specific_dimensions <= 1).all()

    checks = {
        "All required columns are present": columns_ok,
        "No missing values": missing_ok,
        "Dates follow YYYY-MM-DD format": date_ok,
        "Dates are valid first-of-month dates": valid_dates_ok,
        "Demographic categories are valid": categories_ok,
        "No duplicate demographic records": duplicates_ok,
        "Employee numbers and wages are positive": values_ok,
        "Each row has at most one demographic breakdown": dimension_ok
    }

    return pd.DataFrame({
        "check": list(checks.keys()),
        "passed": list(checks.values())
    })


def stop_if_failed(results: pd.DataFrame) -> None:
    """Stop the pipeline if any data check fails."""

    failed = results.loc[
        ~results["passed"], "check"
    ].tolist()

    if failed:
        raise ValueError(
            "These data checks failed: " + "; ".join(failed)
        )
