# Graph accuracy and suitability review (role 3)

Reviewer: HENG JING HOE (role 3). First review: 05 Dec 2026 (Graph 3 only). Full review of all five graphs: 16 Dec 2026.

**How each graph was checked.** Ran `python run_all.py --no-render` from a clean copy (7 of 7 data checks, 24 of 24 verified results, outputs identical to the submitted ones). Then recomputed every number in each graph and in the text beside it from `src/analyse.py`, and compared it with the tables in `outputs/tables/`. Finally, looked at each figure in `outputs/figures/` and in `product/graphs.html`, against the checks in `docs/graph_checklist.md`.

## Summary

| Graph | Owner | Type | Numbers match the tables | Status |
|---|---|---|---|---|
| 1. Male and female median wages, January 2022 to June 2026 | HO JIA SYUEN | Line (trend) | Yes | Accurate. One wording issue and one readability issue (below) |
| 2. Gender wage gap by year | DING LEE ROU | Bar (comparison) | Yes | Accurate. Minor layout issue |
| 3. Distribution of monthly median wages by sex | HENG JING HOE | Box plot (distribution) | Yes | Accurate. Reviewed by Role 4 on 11 Dec 2026 |
| 4. Median monthly wages by age group | NAJMEE KAYEM | Horizontal bar (comparison) | Yes, but three bar labels are rounded differently from the text | Fix the labels |
| 5. Median wages by age group and year | CHOH SIM YEN | Heatmap | Yes | Accurate. Minor duplication |

The page shows four kinds of graph (trend, comparison, distribution, and a heatmap of two categories), so the brief's minimum of three kinds is met. All five graphs have a caption that gives the source and alt text that describes the graph.

## Graph 1: line chart (`plot_gender_wage_trend`)

- **Accurate:** 54 months per line. The text's values match the data: male RM2,600 and female RM2,527 in January 2022; male RM3,000 and female RM2,964 in June 2026. The male median is higher in 54 of 54 months.
- **Suitable:** a line chart suits a monthly trend. The two lines are told apart by line style (solid, dashed) and marker (circle, triangle), not only by colour. The y-axis is labelled in RM.
- **Issue 1 (wording):** the text compares January 2022 with June 2026, which are different months. The rest of the page compares the same months because of the December rise. June to June would be consistent: male RM2,500 to RM3,000, female RM2,400 to RM2,964.
- **Issue 2 (readability):** the y-axis starts at zero, so the gap of about RM100 between the lines is hard to see. A line chart does not need a zero baseline. A cut axis with a note on the graph, as in Graph 3, would show the gap.

## Graph 2: bar chart (`plot_gender_gap_by_year`)

- **Accurate:** the bars match `outputs/tables/gender_gap_same_months.csv`, with six months (January to June) per year: RM91 (2022), RM100 (2023), RM82 (2024), RM82 (2025) and RM55.50 (2026).
- **Suitable:** bars compare yearly summaries; they start at zero and carry value labels. The note on the graph says which months are compared. The alt text matches the pattern (rise, fall, two equal years, lowest in 2026).
- **Issue (minor):** the x-axis label "Year" sits very close to the note below it. More space between them would help.
- **Limitation to state when presenting:** the 2026 values may still be revised by DOSM.

## Graph 3: box plot (`plot_gender_wage_box`)

| Check | Result |
|---|---|
| Heading states the finding | Yes, in `product/graphs.qmd` |
| Chart type suits the question | Yes: compares the position and spread of two distributions |
| Axis labelled with units | Yes: RM, not inflation-adjusted |
| Cut axis pointed out | Yes: note on the graph and in the caption |
| Does not rely on colour alone | Yes: axis labels, markers (circle, triangle) and hatching |
| Values match the tables | Yes: medians RM2,794.50 (male) and RM2,700 (female), as in `outputs/tables/gender_distribution.csv`, cross-checked by `src/verify.py` |
| Outliers | None by the 1.5 x IQR rule |
| Caption and alt text | Written; caption gives the source |
| Readable at normal zoom | Yes, checked on the saved PNG and in `product/graphs.html` |

**Limitations.** Each point is a national median for one month, so the boxes show variation between months, not wage differences between workers. Pooling 2022 to 2026 mixes the upward trend into the spread. The box plot does not pair the same month, so the month-by-month gap is reported in the text.

## Graph 4: horizontal bar chart (`plot_age_median_wages`)

- **Accurate:** values match `outputs/tables/age_summary_latest_year.csv` (January to June 2026). The text's numbers are correct: RM1,700 below 20, a peak of RM4,050 at 45-49 (2.38 times, RM2,350 more), and RM3,000 at 65 and above.
- **Suitable:** bars start at zero, age groups are in order, and every bar has a value label. The peak is shown by colour and also named in a note, so it does not rely on colour alone.
- **Issue 1 (fix):** three bar labels are rounded down: RM2,622.50 shows as RM2,622, RM3,622.50 as RM3,622 and RM3,922.50 as RM3,922. The page text says RM2,622.50 for ages 25-29, so the graph and the text disagree. Use the same format as the text (for example `analyse.rm`).
- **Issue 2 (fix):** the note's "(45-49)" is typed by hand. It should come from the data (the age group with the highest median), so it stays right if the data change.

## Graph 5: heatmap (`plot_age_year_heatmap`)

- **Accurate:** cells match `outputs/tables/age_by_year_same_months.csv`, with January to June in every year. The heading is correct: every age group is higher in 2026 than in 2022, by between RM422.50 (25-29) and RM850 (50-54).
- **Suitable:** a heatmap shows 11 age groups across 5 years more clearly than 11 lines would. Every cell carries its value, so the graph does not rely on colour alone. The colour bar is labelled in RM.
- **Issue (minor):** the figure has its own title, which repeats the page heading. The starter kit puts the title on the page only. Removing `ax.set_title(...)` would fix this.

## Open issues for the team

| Issue | Owner | Status |
|---|---|---|
| Graph table in `docs/proposal.md` did not match the task split | Role 1 | Resolved: the proposal now lists the box plot as Graph 3 |
| Graphs 4 and 5 are about age groups, which the first questions did not name | Role 1, team | Q2 now names age groups. The approval of the changed question still needs a row in `docs/decision_log.md` |
| Graph 1: compare the same month (June 2022 to June 2026) | Role 1 | Open |
| Graph 4: rounded bar labels and hand-typed "(45-49)" | Role 4 | Open |
| Graph 5: remove the duplicated title | Role 5 | Open, minor |
| Graph 2: space between "Year" and the note | Role 2 | Open, minor |
| `docs/graph_checklist.md`: Graphs 1, 2 and 5 not ticked | Role 4 | Open |

## Role 4 quality assurance review (11 Dec 2026)

Reviewer: NAJMEE KAYEM (role 4).

- **Statistical analysis & verification (`src/analyse.py`, `src/verify.py`):** Verified by running `python run_all.py --no-render`. All 7 raw/cleaning checks passed and 24 of 24 verification assertions matched the generated CSV tables (`gender_distribution.csv`, `age_summary_latest_year.csv`).
- **Graph 3 review (`plot_gender_wage_box`):** Confirmed that the box plot uses the `colorblind` palette, distinct markers (`o` and `^`) and hatching so it does not rely on colour alone, labels the y-axis in RM, and explicitly notes the non-zero vertical axis both on the figure and in the Quarto caption.
- **Graph 4 implementation (`plot_age_median_wages`):** Built horizontal bar chart ordered chronologically across all 11 age brackets (`below_20` to `65_and_over`) starting at RM 0, with direct value labels and the peak bracket (`45–49`) highlighted using the shared `colorblind` palette.
