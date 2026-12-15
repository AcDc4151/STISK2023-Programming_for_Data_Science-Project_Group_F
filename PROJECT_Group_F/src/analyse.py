"""Stage 4: compute the numbers and tables that answer the two questions.

Owner: HENG JING HOE (role 3, Analysis Lead).  Reviewer: NAJMEE KAYEM (role 4).

RQ1: How have median monthly wages in Malaysia's formal sector changed from 2022 to 2026?
RQ2: How do median monthly wages in Malaysia's formal sector differ by gender and age group?

Each row of the data is already a national median for one month and one group. So a
"typical monthly median" below means the median of those monthly values. It is NOT the
median wage of all employees over the whole period.

Nothing here draws a graph, so every result can be checked and reused by the graphs
and the product page.
"""

from pathlib import Path

import numpy as np
import pandas as pd

from src import config

# DOSM may revise this many of the latest months (see the proposal).
REVISION_MONTHS = 15

MONTH_NAMES = ["January", "February", "March", "April", "May", "June",
               "July", "August", "September", "October", "November", "December"]


# ---------------------------------------------------------------- shared helpers

def select_series(wages: pd.DataFrame, sex: list[str], ages: list[str]) -> pd.DataFrame:
    """Rows for the chosen sex and age labels (all ethnic groups combined), sorted by date."""
    rows = wages[wages["sex"].isin(sex) & wages["age"].isin(ages) & (wages["ethnicity"] == "overall")]
    rows = rows.astype({"sex": str, "ethnicity": str, "age": str})
    if rows.empty:
        raise ValueError(f"No rows for sex={sex}, age={ages}")
    return rows.sort_values(["date", "sex", "age"]).reset_index(drop=True)


def overall_monthly(wages: pd.DataFrame) -> pd.DataFrame:
    """One row per month: the median wage of all formal employees."""
    return select_series(wages, ["both"], ["overall"])


def gender_monthly(wages: pd.DataFrame) -> pd.DataFrame:
    """One row per month and sex (male, female). Used by Graph 1 and Graph 3."""
    return select_series(wages, config.GROUP_ORDER["sex"], ["overall"])


def age_monthly(wages: pd.DataFrame) -> pd.DataFrame:
    """One row per month and age group, with age stored as an ordered category."""
    rows = select_series(wages, ["both"], config.GROUP_ORDER["age"])
    rows["age"] = pd.Categorical(rows["age"], categories=config.GROUP_ORDER["age"], ordered=True)
    return rows


def latest_year_months(wages: pd.DataFrame) -> list[int]:
    """The month numbers available in the latest year (used for like-for-like comparisons)."""
    latest_year = wages["year"].max()
    return sorted(int(m) for m in wages.loc[wages["year"] == latest_year, "month"].unique())


def month_range_label(months: list[int]) -> str:
    """[1, ..., 6] -> 'January to June'."""
    return f"{MONTH_NAMES[months[0] - 1]} to {MONTH_NAMES[months[-1] - 1]}"


def describe_wages(rows: pd.DataFrame, by: str) -> pd.DataFrame:
    """Months, mean, median, standard deviation, minimum and maximum of the monthly medians, per group."""
    return rows.groupby(by, observed=True)[config.WAGE_COLUMN].agg(
        months="count", mean_rm="mean", median_rm="median", std_rm="std",
        min_rm="min", max_rm="max",
    ).round(1)


# ---------------------------------------------------------------- RQ1: change over time

def yearly_overall(wages: pd.DataFrame) -> pd.DataFrame:
    """Yearly summary of the overall monthly median, plus a like-for-like comparison.

    The latest year is a part-year, so years are also compared using only the months
    that the latest year has.
    """
    rows = overall_monthly(wages)
    table = describe_wages(rows, "year")
    months = latest_year_months(wages)
    same = rows[rows["month"].isin(months)].groupby("year")[config.WAGE_COLUMN].median()
    table["part_year"] = table["months"] < 12
    table["same_months_median_rm"] = same
    table["same_months_change_pct"] = (same.pct_change() * 100).round(1)
    return table


def trend_numbers(wages: pd.DataFrame) -> dict:
    """NumPy calculations on the overall monthly series."""
    rows = overall_monthly(wages)
    values = rows[config.WAGE_COLUMN].to_numpy(dtype=float)
    change = np.diff(values)  # each month minus the month before
    direction = np.where(change > 0, "rise", np.where(change < 0, "fall", "no change"))

    # Straight-line slope through all months, converted from RM per month to RM per year.
    slope_per_month = np.polyfit(np.arange(values.size), values, 1)[0]

    # Compare the same calendar month in the first and latest year, to avoid seasonal effects.
    latest = rows.iloc[-1]
    start = rows[(rows["year"] == rows["year"].min()) & (rows["month"] == latest["month"])].iloc[0]
    first_value = float(start[config.WAGE_COLUMN])
    latest_value = float(latest[config.WAGE_COLUMN])

    # How many years had a December median above the November median of the same year?
    wide = rows.pivot(index="year", columns="month", values=config.WAGE_COLUMN)
    pairs = wide[[11, 12]].dropna()
    december_jump = pairs[12].to_numpy() - pairs[11].to_numpy()

    return {
        "months": int(values.size),
        "start_date": start["date"],
        "latest_date": latest["date"],
        "start_rm": first_value,
        "latest_rm": latest_value,
        "change_rm": latest_value - first_value,
        "change_pct": (latest_value / first_value - 1) * 100,
        "slope_rm_per_year": float(slope_per_month * 12),
        "rises": int(np.sum(direction == "rise")),
        "falls": int(np.sum(direction == "fall")),
        "unchanged": int(np.sum(direction == "no change")),
        "december_years": int(december_jump.size),
        "december_higher": int(np.sum(december_jump > 0)),
        "december_median_jump_rm": float(np.median(december_jump)),
    }


# ---------------------------------------------------------------- RQ2: male and female

def gender_gap_monthly(wages: pd.DataFrame) -> pd.DataFrame:
    """One row per month: male and female medians side by side, and the gap.

    gap_rm = male - female.  gap_pct = gap_rm as a percentage of the male median.
    """
    rows = gender_monthly(wages)
    wide = rows.pivot(index="date", columns="sex", values=config.WAGE_COLUMN)
    # The reshape must give exactly one complete row per month.
    if len(wide) != rows["date"].nunique() or wide[["male", "female"]].isna().any().any() \
            or len(rows) != 2 * len(wide):
        raise ValueError("Reshaping to male/female columns lost or duplicated rows")
    male = wide["male"].to_numpy(dtype=float)
    female = wide["female"].to_numpy(dtype=float)
    table = pd.DataFrame({
        "date": wide.index,
        "male_rm": male,
        "female_rm": female,
        "gap_rm": male - female,                      # NumPy array arithmetic
        "gap_pct": (male - female) / male * 100,
    })
    table["year"] = table["date"].dt.year
    table["month"] = table["date"].dt.month
    return table.reset_index(drop=True)


def gap_by_year(wages: pd.DataFrame, same_months_only: bool = False) -> pd.DataFrame:
    """Yearly summary of the monthly gap (for Graph 2)."""
    gap = gender_gap_monthly(wages)
    if same_months_only:
        gap = gap[gap["month"].isin(latest_year_months(wages))]
    table = gap.groupby("year").agg(
        months=("gap_rm", "count"),
        male_median_rm=("male_rm", "median"),
        female_median_rm=("female_rm", "median"),
        gap_median_rm=("gap_rm", "median"),
        gap_mean_rm=("gap_rm", "mean"),
        gap_min_rm=("gap_rm", "min"),
        gap_max_rm=("gap_rm", "max"),
        gap_median_pct=("gap_pct", "median"),
    )
    return table.round(2)


def gender_distribution(wages: pd.DataFrame) -> pd.DataFrame:
    """Box-plot statistics of the monthly medians for each sex (supports Graph 3).

    Quartiles use NumPy's default linear method, the same as Matplotlib. Outliers are
    values more than 1.5 x IQR below Q1 or above Q3.
    """
    rows = gender_monthly(wages)
    results = {}
    for sex in config.GROUP_ORDER["sex"]:
        values = rows.loc[rows["sex"] == sex, config.WAGE_COLUMN].to_numpy(dtype=float)
        q1, median, q3 = np.percentile(values, [25, 50, 75])
        iqr = q3 - q1
        inside = values[(values >= q1 - 1.5 * iqr) & (values <= q3 + 1.5 * iqr)]
        results[sex] = {
            "months": values.size,
            "mean_rm": np.mean(values),
            "median_rm": median,
            "std_rm": np.std(values, ddof=1),
            "min_rm": np.min(values),
            "q1_rm": q1,
            "q3_rm": q3,
            "max_rm": np.max(values),
            "iqr_rm": iqr,
            "lower_whisker_rm": np.min(inside),
            "upper_whisker_rm": np.max(inside),
            "outliers": values.size - inside.size,
        }
    table = pd.DataFrame.from_dict(results, orient="index")
    table.index.name = "sex"
    return table.astype({"months": int, "outliers": int}).round(2)


def gender_comparison(wages: pd.DataFrame) -> dict:
    """Headline comparison of male and female monthly medians, including their relationship."""
    gap = gender_gap_monthly(wages)
    male = gap["male_rm"].to_numpy()
    female = gap["female_rm"].to_numpy()
    same = gap_by_year(wages, same_months_only=True)
    return {
        "months": int(len(gap)),
        "months_male_higher": int(np.sum(male > female)),
        "gap_median_rm": float(np.median(gap["gap_rm"])),
        "gap_median_pct": float(np.median(gap["gap_pct"])),
        "gap_min_rm": float(gap["gap_rm"].min()),
        "gap_max_rm": float(gap["gap_rm"].max()),
        "first_year": int(same.index.min()),
        "latest_year": int(same.index.max()),
        "first_year_gap_rm": float(same["gap_median_rm"].iloc[0]),
        "latest_year_gap_rm": float(same["gap_median_rm"].iloc[-1]),
        "first_year_gap_pct": float(same["gap_median_pct"].iloc[0]),
        "latest_year_gap_pct": float(same["gap_median_pct"].iloc[-1]),
        # Correlation of levels is inflated by the shared upward trend, so the
        # correlation of month-to-month changes is reported as well.
        "r_levels": float(np.corrcoef(male, female)[0, 1]),
        "r_changes": float(np.corrcoef(np.diff(male), np.diff(female))[0, 1]),
    }


# ---------------------------------------------------------------- age groups (Graphs 4 and 5)

def age_summary(wages: pd.DataFrame) -> pd.DataFrame:
    """Per age group: summary over the latest year's months (for Graph 4)."""
    rows = age_monthly(wages)
    return describe_wages(rows[rows["year"] == rows["year"].max()], "age")


def age_year_table(wages: pd.DataFrame, same_months_only: bool = True) -> pd.DataFrame:
    """Typical monthly median for each age group (rows) and year (columns), for Graph 5.

    By default every year uses the same months as the latest year, so columns are comparable.
    """
    rows = age_monthly(wages)
    if same_months_only:
        rows = rows[rows["month"].isin(latest_year_months(wages))]
    return rows.pivot_table(index="age", columns="year", values=config.WAGE_COLUMN,
                            aggfunc="median", observed=True).round(1)


# ---------------------------------------------------------------- key numbers and text

def rm(value: float) -> str:
    """Format a ringgit amount: 3000 -> 'RM3,000', 3013.5 -> 'RM3,013.50'."""
    return f"RM{value:,.0f}" if float(value).is_integer() else f"RM{value:,.2f}"


def headline(wages: pd.DataFrame) -> dict:
    """The key numbers for the product page, already formatted as text."""
    trend = trend_numbers(wages)
    compare = gender_comparison(wages)
    yearly = yearly_overall(wages)
    ages = age_summary(wages)
    box = gender_distribution(wages)
    months = latest_year_months(wages)
    first_year, latest_year = int(yearly.index.min()), int(yearly.index.max())
    revised_from = trend["latest_date"] - pd.DateOffset(months=REVISION_MONTHS - 1)
    return {
        "first_year": str(first_year),
        "latest_year": str(latest_year),
        "period_months": month_range_label(months),
        "months": str(trend["months"]),
        "start_month": f"{trend['start_date']:%B %Y}",
        "latest_month": f"{trend['latest_date']:%B %Y}",
        "start_wage": rm(trend["start_rm"]),
        "latest_wage": rm(trend["latest_rm"]),
        "change_rm": rm(abs(trend["change_rm"])),
        "change_pct": f"{abs(trend['change_pct']):.1f}%",
        "change_word": "rose" if trend["change_rm"] > 0 else "fell" if trend["change_rm"] < 0 else "did not change",
        "slope": rm(round(trend["slope_rm_per_year"])),
        "first_period_typical": rm(yearly.loc[first_year, "same_months_median_rm"]),
        "latest_period_typical": rm(yearly.loc[latest_year, "same_months_median_rm"]),
        "rises": str(trend["rises"]),
        "falls": str(trend["falls"]),
        "unchanged": str(trend["unchanged"]),
        "december": f"{trend['december_higher']} of {trend['december_years']}",
        "december_jump": rm(trend["december_median_jump_rm"]),
        "male_higher": f"{compare['months_male_higher']} of {compare['months']}",
        "gap_rm": rm(compare["gap_median_rm"]),
        "gap_pct": f"{compare['gap_median_pct']:.1f}%",
        "gap_min": rm(compare["gap_min_rm"]),
        "gap_max": rm(compare["gap_max_rm"]),
        "first_gap_rm": rm(compare["first_year_gap_rm"]),
        "latest_gap_rm": rm(compare["latest_year_gap_rm"]),
        "first_gap_pct": f"{compare['first_year_gap_pct']:.1f}%",
        "latest_gap_pct": f"{compare['latest_year_gap_pct']:.1f}%",
        "gap_direction": "narrower" if compare["latest_year_gap_rm"] < compare["first_year_gap_rm"]
                         else "wider" if compare["latest_year_gap_rm"] > compare["first_year_gap_rm"]
                         else "unchanged",
        "male_box_median": rm(box.loc["male", "median_rm"]),
        "female_box_median": rm(box.loc["female", "median_rm"]),
        "male_iqr": rm(box.loc["male", "iqr_rm"]),
        "female_iqr": rm(box.loc["female", "iqr_rm"]),
        "male_range": f"{rm(box.loc['male', 'min_rm'])} to {rm(box.loc['male', 'max_rm'])}",
        "female_range": f"{rm(box.loc['female', 'min_rm'])} to {rm(box.loc['female', 'max_rm'])}",
        "outliers": str(int(box["outliers"].sum())),
        "age_20_24": rm(ages.loc["20-24", "median_rm"]),
        "age_25_29": rm(ages.loc["25-29", "median_rm"]),
        "r_levels": f"{compare['r_levels']:.2f}",
        "r_changes": f"{compare['r_changes']:.2f}",
        "revised_from": f"{revised_from:%B %Y}",
    }


def findings(wages: pd.DataFrame) -> list[str]:
    """Four short findings, each with a number."""
    n = headline(wages)
    return [
        f"The overall median monthly wage {n['change_word']} from "
        f"{n['start_wage']} ({n['start_month']}) to "
        f"{n['latest_wage']} ({n['latest_month']}), "
        f"{n['change_pct']}, before inflation adjustment.",

        f"From {n['period_months']} {n['latest_year']}, the typical monthly "
        f"median wage was {n['age_20_24']} for employees aged 20–24 "
        f"and {n['age_25_29']} for those aged 25–29.",

        f"The male median wage was higher than the female median wage "
        f"in {n['male_higher']} months, with a typical gap of "
        f"{n['gap_rm']} ({n['gap_pct']}).",

        f"The {n['period_months']} median gender wage gap was "
        f"{n['first_gap_rm']} in {n['first_year']} and "
        f"{n['latest_gap_rm']} in {n['latest_year']} "
        f"({n['gap_direction']}, subject to revision).",
    ]


def conclusion(wages: pd.DataFrame) -> str:
    """The overall conclusion, written for the user named in the proposal."""
    n = headline(wages)
    compare = gender_comparison(wages)

    if compare["months_male_higher"] == compare["months"]:
        gender_sentence = (
            "The male median wage was higher than the female "
            "median wage in every month."
        )
    else:
        gender_sentence = (
            f"The male median wage was higher than the female "
            f"median wage in {n['male_higher']} months."
        )

    return (
        f"Overall, the median monthly wage {n['change_word']} from "
        f"{n['start_wage']} in {n['start_month']} to "
        f"{n['latest_wage']} in {n['latest_month']}, "
        f"a change of {n['change_pct']} before inflation adjustment. "
        f"{gender_sentence} "
        f"For final-year students preparing to enter formal employment, "
        f"the typical monthly median wages from {n['period_months']} "
        f"{n['latest_year']} were {n['age_20_24']} for ages 20–24 "
        f"and {n['age_25_29']} for ages 25–29, compared with "
        f"{n['latest_period_typical']} for all ages. "
        f"Students can use these figures as reference points when "
        f"evaluating job offers and setting realistic salary expectations. "
        f"These national figures cannot guarantee individual starting "
        f"salaries or establish causal relationships. Data from "
        f"{n['revised_from']} may be revised."
    )


# ---------------------------------------------------------------- outputs

def run_analysis(wages: pd.DataFrame) -> dict[str, pd.DataFrame]:
    """Build every summary table. Keys become file names in outputs/tables/."""
    return {
        "overall_by_year": yearly_overall(wages),
        "gender_summary": describe_wages(gender_monthly(wages), "sex"),
        "gender_distribution": gender_distribution(wages),
        "gender_gap_monthly": gender_gap_monthly(wages).set_index("date").round(2),
        "gender_gap_by_year": gap_by_year(wages),
        "gender_gap_same_months": gap_by_year(wages, same_months_only=True),
        "age_summary_latest_year": age_summary(wages),
        "age_by_year_same_months": age_year_table(wages),
    }


def save_analysis(wages: pd.DataFrame, folder: Path = config.TABLES_DIR) -> dict[str, pd.DataFrame]:
    """Write all tables (CSV), the key numbers (JSON) and the findings (Markdown)."""
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    tables = run_analysis(wages)
    for name, table in tables.items():
        table.to_csv(folder / f"{name}.csv")
    pd.Series(headline(wages)).to_json(folder / "headline.json", indent=2)
    lines = ["# Overall findings and conclusion", "",
             "Written by `src/analyse.py` on every run. Do not edit by hand.", ""]
    lines += [f"{number}. {text}" for number, text in enumerate(findings(wages), start=1)]
    lines += ["", "## Conclusion", "", conclusion(wages), ""]
    (folder / "findings.md").write_text("\n".join(lines), encoding="utf-8")
    return tables
