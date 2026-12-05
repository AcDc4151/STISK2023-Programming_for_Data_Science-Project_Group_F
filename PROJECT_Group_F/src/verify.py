"""Stage 4 check: recompute the key results a second way and compare.

Owner: HENG JING HOE (role 3).

This module reads the RAW file with Python's standard library only (csv, statistics),
so it does not reuse the pandas or NumPy code it is checking. The pipeline stops if
any result differs.
"""

import csv
import statistics
from pathlib import Path

import pandas as pd

from src import analyse, config

TOLERANCE = 0.01  # tables are rounded to 2 decimals or fewer


def raw_series(sex: str, age: str = "overall", path: Path = config.RAW_FILE) -> dict[str, float]:
    """{date: median wage} for one sex and age group (all ethnic groups combined)."""
    with open(path, newline="", encoding="utf-8") as handle:
        return {row["date"]: float(row["wages_median"]) for row in csv.DictReader(handle)
                if row["sex"] == sex and row["age"] == age and row["ethnicity"] == "overall"}


def verify_results(wages: pd.DataFrame) -> pd.DataFrame:
    """Compare analyse.py with an independent calculation. One row per compared number."""
    results = []

    def compare(name: str, from_analysis: float, independent: float) -> None:
        results.append({"result": name, "analyse_py": round(float(from_analysis), 4),
                        "independent": round(float(independent), 4),
                        "match": abs(float(from_analysis) - float(independent)) <= TOLERANCE})

    overall = raw_series("both")
    male, female = raw_series("male"), raw_series("female")
    dates = sorted(overall)
    trend = analyse.trend_numbers(wages)
    compare("overall: months", trend["months"], len(dates))
    compare("overall: latest median", trend["latest_rm"], overall[dates[-1]])
    same_month_start = dates[0][:4] + dates[-1][4:]
    compare("overall: % change, same month", trend["change_pct"],
            (overall[dates[-1]] / overall[same_month_start] - 1) * 100)
    slope = statistics.linear_regression(range(len(dates)), [overall[d] for d in dates]).slope
    compare("overall: slope per year", trend["slope_rm_per_year"], slope * 12)

    box = analyse.gender_distribution(wages)
    for sex, series in (("male", male), ("female", female)):
        values = [series[d] for d in dates]
        q1, q2, q3 = statistics.quantiles(values, n=4, method="inclusive")
        for column, value in [("mean_rm", statistics.mean(values)), ("median_rm", q2),
                              ("std_rm", statistics.stdev(values)), ("min_rm", min(values)),
                              ("q1_rm", q1), ("q3_rm", q3), ("max_rm", max(values))]:
            compare(f"{sex}: {column}", box.loc[sex, column], round(value, 2))

    gaps = [male[d] - female[d] for d in dates]
    compare_numbers = analyse.gender_comparison(wages)
    compare("gap: median RM", compare_numbers["gap_median_rm"], statistics.median(gaps))
    compare("gap: median %", compare_numbers["gap_median_pct"],
            statistics.median([(male[d] - female[d]) / male[d] * 100 for d in dates]))
    compare("gap: months male higher", compare_numbers["months_male_higher"], sum(g > 0 for g in gaps))
    compare("male-female r (levels)", compare_numbers["r_levels"],
            statistics.correlation([male[d] for d in dates], [female[d] for d in dates]))

    latest_year = dates[-1][:4]
    for age in ("20-24", "25-29"):
        series = raw_series("both", age)
        compare(f"age {age}: typical median, {latest_year}",
                analyse.age_summary(wages).loc[age, "median_rm"],
                statistics.median([v for d, v in series.items() if d.startswith(latest_year)]))

    table = pd.DataFrame(results)
    if not table["match"].all():
        failed = ", ".join(table.loc[~table["match"], "result"])
        raise ValueError(f"Verification failed for: {failed}")
    return table
