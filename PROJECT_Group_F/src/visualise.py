"""Stage 5: graphs. Each function takes a table and returns a Matplotlib Figure.

Every member owns one graph function: write your name on it. save_figure and the
shared styles below are used by all graphs.
A figure has axis labels and units but no title: the title, which states the finding,
goes on the graph page, where it can be checked against the numbers.
"""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from matplotlib.ticker import FuncFormatter

from src import config

sns.set_theme(style="whitegrid", palette="colorblind")

# One colour, marker, line style and hatch per sex, used in every graph, so a reader
# learns them once and the graphs can still be read without colour.
SEXES = config.GROUP_ORDER["sex"]
SEX_LABELS = {"male": "Male", "female": "Female"}
SEX_COLOURS = {"male": sns.color_palette("colorblind")[0], "female": sns.color_palette("colorblind")[4]}
SEX_MARKERS = {"male": "o", "female": "^"}
SEX_LINE_STYLES = {"male": "-", "female": "--"}
SEX_HATCHES = {"male": "", "female": "//"}


def save_figure(fig: plt.Figure, path: Path, dpi: int = 200) -> Path:
    """Save fig as a PNG (at least 150 dpi), create the folder if needed, and close the figure."""
    if dpi < 150:
        raise ValueError("save figures at 150 dpi or more so they stay sharp")
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(path, dpi=dpi, bbox_inches="tight")
    plt.close(fig)
    return path

# ---------------------------------------------------------------- Graph 1
def plot_gender_wage_trend(rows: pd.DataFrame) -> plt.Figure:
    """Graph 1, trend (owner: HO JIA SYUEN):
    monthly median wages for male and female employees.

    rows is the table from analyse.gender_monthly(wages).
    Each line represents the monthly median wage of one gender.
    """

    fig, ax = plt.subplots(figsize=(10, 5))

    # Draw one line for each gender.
    for sex in SEXES:

        group = rows.loc[
            rows["sex"] == sex
        ].sort_values("date")

        ax.plot(
            group["date"],
            group["wages_median"],
            label=SEX_LABELS[sex],
            color=SEX_COLOURS[sex],
            linestyle=SEX_LINE_STYLES[sex],
            marker=SEX_MARKERS[sex],
            markersize=4,
            linewidth=1.8
        )

    # Axis labels and measurement unit.
    ax.set_xlabel("Month")
    ax.set_ylabel("Median monthly wage (RM)")

    # Start from zero to avoid exaggerating wage differences.
    ax.set_ylim(bottom=0)

    # Format wage values with thousand separators.
    ax.yaxis.set_major_formatter(
        FuncFormatter(lambda x, _: f"{x:,.0f}")
    )

    # Identify the two gender groups.
    ax.legend(loc="lower right")

    # Improve date readability and spacing.
    fig.autofmt_xdate()
    fig.tight_layout()

    return fig

# ---------------------------------------------------------------- Graph 2
def plot_gender_gap_by_year(gap_df: pd.DataFrame) -> plt.Figure:
    """Graph 2, comparison (owner: DING LEE ROU):
    yearly median wage gap between male and female employees.

    gap_df is the table from analyse.gap_by_year(...).
    Bars show the median wage gap (male - female) for each year.
    """

    fig, ax = plt.subplots(figsize=(8, 5))

    bars = ax.bar(
        gap_df.index.astype(str),
        gap_df["gap_median_rm"],
        color=sns.color_palette("colorblind")[0],
        edgecolor="black",
        linewidth=0.8
    )

    for bar in bars:
        height = bar.get_height()
        ax.annotate(
            f"RM{height:,.2f}".replace(".00", ""),
            xy=(bar.get_x() + bar.get_width() / 2, height),
            xytext=(0, 5),
            textcoords="offset points",
            ha="center",
            va="bottom",
            fontsize=9
        )

    ax.set_xlabel("Year")
    ax.set_ylabel("Median wage gap (male - female, RM)")

    # Bar charts should start at zero.
    ax.set_ylim(bottom=0)
    ax.yaxis.set_major_formatter(
        FuncFormatter(lambda value, _: f"{value:,.0f}")
    )
    ax.text(
        0.0,
        -0.15,
        "Note: All years use January to June data to ensure comparability with 2026.",
        transform=ax.transAxes,
        fontsize=9
    )

    return fig

# ---------------------------------------------------------------- Graph 3

def plot_gender_wage_box(monthly: pd.DataFrame) -> plt.Figure:
    """Graph 3, distribution (owner: HENG JING HOE): monthly median wages by sex.

    monthly is the table from analyse.gender_monthly: one row per month and sex.
    Every month is also drawn as a point, so the reader sees what is inside each box.
    """
    groups = [monthly.loc[monthly["sex"] == sex, config.WAGE_COLUMN].to_numpy() for sex in SEXES]
    positions = np.arange(1, len(SEXES) + 1)

    fig, ax = plt.subplots(figsize=(8, 5))
    boxes = ax.boxplot(groups, positions=positions, widths=0.5, patch_artist=True,
                       showfliers=False,  # every value is already drawn as a point below
                       medianprops={"color": "black", "linewidth": 2.2})

    rng = np.random.default_rng(42)  # fixed seed: the same picture on every run
    for sex, position, values, box in zip(SEXES, positions, groups, boxes["boxes"]):
        box.set_facecolor((*SEX_COLOURS[sex], 0.30))
        box.set_edgecolor(SEX_COLOURS[sex])
        box.set_linewidth(1.5)
        box.set_hatch(SEX_HATCHES[sex])
        sideways = position + rng.uniform(-0.17, 0.17, values.size)  # spread points that overlap
        ax.scatter(sideways, values, marker=SEX_MARKERS[sex], s=24, color=SEX_COLOURS[sex],
                   edgecolor="black", linewidth=0.4, zorder=3)
        median = np.median(values)
        ax.annotate(f"Median\nRM{median:,.2f}".replace(".00", ""), xy=(position + 0.26, median),
                    xytext=(6, 0), textcoords="offset points", va="center", fontsize=10)

    ax.set_xticks(positions, [f"{SEX_LABELS[sex]}\n({values.size} months)" for sex, values in zip(SEXES, groups)])
    ax.set_xlim(0.5, len(SEXES) + 0.75)
    ax.set_ylabel("Monthly median wage (RM, not inflation-adjusted)")
    ax.yaxis.set_major_formatter(FuncFormatter(lambda value, _: f"{value:,.0f}"))
    ax.grid(axis="x", visible=False)
    ax.text(0.0, -0.17, "Note: the vertical axis does not start at zero. Each point is one month's national median.",
            transform=ax.transAxes, fontsize=9)
    return fig

# ---------------------------------------------------------------- Graph 4

def plot_age_median_wages(age_df: pd.DataFrame) -> plt.Figure:
    """Graph 4, comparison (owner: NAJMEE KAYEM): median monthly wages by age group.

    age_df is the table from analyse.age_summary: one row per age group for the latest year.
    The peak age group is highlighted so the mid-career earnings peak stands out immediately.
    """
    age_order = config.GROUP_ORDER["age"]
    df = age_df.reset_index() if "age" not in age_df.columns else age_df.copy()
    ordered = df.set_index("age").reindex(age_order).dropna(subset=["median_rm"]).reset_index()

    labels = [
        "Below 20" if age == "below_20" else ("65 & above" if age == "65_above" else age)
        for age in ordered["age"]
    ]
    base_colour = sns.color_palette("colorblind")[0]
    peak_colour = sns.color_palette("colorblind")[1]
    peak_index = ordered["median_rm"].idxmax()
    colours = [peak_colour if idx == peak_index else base_colour for idx in range(len(ordered))]

    fig, ax = plt.subplots(figsize=(8, 5.5))
    bars = ax.barh(labels, ordered["median_rm"], color=colours, edgecolor="black", linewidth=0.8, height=0.65)

    for bar in bars:
        width = bar.get_width()
        ax.annotate(f"RM{width:,.0f}", xy=(width, bar.get_y() + bar.get_height() / 2),
                    xytext=(6, 0), textcoords="offset points", va="center", ha="left", fontsize=9.5)

    ax.set_xlim(0, ordered["median_rm"].max() * 1.18)
    ax.set_xlabel("Monthly median wage (RM, not inflation-adjusted)")
    ax.set_ylabel("Age group (years)")
    ax.xaxis.set_major_formatter(FuncFormatter(lambda value, _: f"{value:,.0f}"))
    ax.grid(axis="y", visible=False)
    ax.text(0.0, -0.14, "Note: highlighted bar marks the peak age group (45-49). Values show the median across available months.",
            transform=ax.transAxes, fontsize=9)
    return fig

# ---------------------------------------------------------------- Graph 5

def plot_age_year_heatmap(age_table: pd.DataFrame) -> plt.Figure:
    """Graph 5, heatmap (owner: CHOH SIM YEN): monthly median wages
    by age group and year.

    age_table is the table from analyse.age_year_table: age groups as
    rows and years as columns, using comparable months across years.
    Darker colours represent higher wages.
    """

    if age_table.empty:
        raise ValueError("Age-year wage table is empty.")

    # Follow the age group order defined in config.py.
    age_order = config.GROUP_ORDER["age"]
    ordered = age_table.reindex(age_order).dropna(how="all")
    ordered = ordered.sort_index(axis=1)

    if ordered.empty:
        raise ValueError("No matching age groups are available.")

    values = ordered.to_numpy(dtype=float, na_value=np.nan)

    if not np.isfinite(values).any():
        raise ValueError("No valid wage values are available.")

    # Use the same age group labels as Graph 4.
    labels = [
        "Below 20" if age == "below_20" else
        ("65 & above" if age == "65_above" else age)
        for age in ordered.index
    ]

    fig, ax = plt.subplots(figsize=(9, 6.5))

    # A sequential colour palette represents increasing wage values.
    sns.heatmap(
        ordered,
        annot=True,
        fmt=",.1f",
        cmap="YlGnBu",
        linewidths=0.8,
        linecolor="white",
        annot_kws={"fontsize": 9},
        cbar_kws={"label": "Median wage (RM)"},
        ax=ax
    )

    ax.set_title("Monthly median wages by age group and year")
    ax.set_xlabel("Year")
    ax.set_ylabel("Age group (years)")

    ax.set_xticklabels(ordered.columns, rotation=0)
    ax.set_yticklabels(labels, rotation=0)

    ax.text(
        0.0,
        -0.15,
        "Note: Each cell shows the median of monthly median wages "
        "across comparable months.\n"
        "Wages are not inflation-adjusted.",
        transform=ax.transAxes,
        fontsize=9
    )

    fig.tight_layout()
    return fig