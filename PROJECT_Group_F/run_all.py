"""Build the whole project from the raw data with one command.

    python run_all.py              # data -> checks -> cleaning -> analysis -> graphs -> product page
    python run_all.py --no-render  # the same, but without running Quarto at the end

Each stage reads the previous stage's output and nothing is edited by hand, so anyone
with this folder gets the same results. Keep this file short: the work happens in src/.
"""

import subprocess
import sys

import matplotlib

matplotlib.use("Agg")  # draw figures to files without opening windows

import fetch_data
from src import analyse, clean, config, load_check, verify, visualise


def log(stage: str, rows: int) -> None:
    """Print one line per stage, so a problem shows where it happened."""
    print(f"{stage:<34} {rows:>8,} rows")


def main(render: bool = True) -> None:
    # Stage 2: get the raw data (downloads only what is missing) and read it.
    fetch_data.fetch_all(config.RAW_DIR)
    raw = load_check.read_raw()
    log("read raw file", len(raw))

    # Stage 3: check, then clean. Stop here if a check fails.
    checks = load_check.check_raw(raw)
    config.TABLES_DIR.mkdir(parents=True, exist_ok=True)
    checks.to_csv(config.TABLES_DIR / "checks.csv", index=False)
    load_check.stop_if_failed(checks)
    print(f"{'data checks passed':<34} {len(checks):>8} of {len(checks)}")

    wages = clean.clean(raw)
    config.PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    wages.to_csv(config.PROCESSED_FILE, index=False)
    log("cleaned wage dataset", len(wages))

    # Stage 4: analysis tables, findings, and an independent check of the key numbers.
    tables = analyse.save_analysis(wages)
    for name, table in tables.items():
        log(f"table {name}", len(table))
    verification = verify.verify_results(wages)
    verification.to_csv(config.TABLES_DIR / "verification.csv", index=False)
    print(f"{'results verified':<34} {len(verification):>8} of {len(verification)}")

    # Stage 5: graphs, saved as PNG files. The product page draws the same graphs
    # by calling the same functions, so the page and these files always agree.
    figures = {
        "graph1_gender_wage_trend":visualise.plot_gender_wage_trend(analyse.gender_monthly(wages)),
        "graph2_gender_gap_by_year": visualise.plot_gender_gap_by_year(analyse.gap_by_year(wages, same_months_only=True)),
        "graph3_gender_wage_box": visualise.plot_gender_wage_box(analyse.gender_monthly(wages)),
        "graph4_age_median_wages": visualise.plot_age_median_wages(analyse.age_summary(wages)),
        "graph5_age_year_heatmap": visualise.plot_age_year_heatmap(analyse.age_year_table(wages, same_months_only=True)),
    }
    for name, fig in figures.items():
        visualise.save_figure(fig, config.FIGURES_DIR / f"{name}.png")
    print(f"{'figures saved':<34} {len(figures):>8}")

    # Stage 6: render the dashboard or graph page with Quarto.
    if render:
        page = config.PRODUCT_DIR / config.PRODUCT
        try:
            subprocess.run(["quarto", "render", str(page)], check=True)
        except FileNotFoundError:
            sys.exit("Quarto was not found. Install it from https://quarto.org/docs/get-started/, open a new "
                     "terminal and run again, or use --no-render to skip this step.")
        print(f"Product written to {page.with_suffix('.html')}")


if __name__ == "__main__":
    main(render="--no-render" not in sys.argv)
