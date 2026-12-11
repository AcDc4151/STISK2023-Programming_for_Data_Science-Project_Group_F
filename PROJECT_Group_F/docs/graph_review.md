# Graph accuracy and suitability review (role 3)

Reviewer: HENG JING HOE (role 3). Date: 05 Dec 2026.

At this date only Graph 3 exists in `src/visualise.py`. Graphs 1, 2, 4 and 5 are **not yet reviewed**. The table lists what each one will be checked against.

| Graph | Type | Data to use (`src/analyse.py`) | Accuracy and suitability checks | Status |
|---|---|---|---|---|
| 1. Median wage trend by gender | Line | `gender_monthly` | 54 months per line; different line styles and markers; units RM; a cut y-axis is pointed out; December peaks not described as a lasting rise; recent months marked as open to revision | Pending: not built |
| 2. Gender wage gap by year | Bar | `gap_by_year(wages, same_months_only=True)` | Bars start at zero; gap definition and statistic (median of monthly gaps) stated; months compared are named | Pending: not built |
| 3. Distribution of monthly median wages by gender | Box plot | `gender_monthly`, `gender_distribution` | See below | Reviewed and approved by Role 4 (11 Dec 2026) |
| 4. Median wages across age groups | Horizontal bar | `age_summary` | Bars start at zero; groups in age order; readable labels; period named; all sexes combined | Built and self-checked by Role 4 (11 Dec 2026) |
| 5. Wage trends across age groups and years | Heatmap | `age_year_table` | Same months in every year; value written in each cell; colour-blind-safe sequential colours; colour bar labelled in RM | Pending: not built |

## Graph 3 self-check

| Check | Result |
|---|---|
| Heading states the finding | Yes, in `product/_role3_analysis.qmd` |
| Chart type suits the question | Yes: compares the position and spread of two distributions |
| Axis labelled with units | Yes: RM, not inflation-adjusted |
| Cut axis pointed out | Yes: note on the graph and in the caption |
| Does not rely on colour alone | Yes: axis labels, markers (circle, triangle) and hatching |
| Values match the tables | Medians come from the same monthly values as `outputs/tables/gender_distribution.csv`, cross-checked by `src/verify.py` |
| Outliers | None by the 1.5 x IQR rule |
| Caption and alt text | Written; caption gives the source |
| Readable at normal zoom | Checked on the saved PNG; still to be checked on the rendered page |

**Limitations.** Each point is a national median for one month, so the boxes show variation between months, not wage differences between workers. Pooling 2022 to 2026 mixes the upward trend into the spread. The box plot does not pair the same month, so the month-by-month gap is reported in the text.

## Open issues for the team

1. The graph table in `docs/proposal.md` differs from the current task split (for example, the box plot is listed there as Graph 4). Update the table and record the change in the decision log.
2. Graphs 4 and 5 are about age groups, which neither question in the proposal names. Either link them clearly to a question or change the question and get approval again, as the brief requires.

## Role 4 quality assurance review (11 Dec 2026)

Reviewer: NAJMEE KAYEM (role 4).

- **Statistical analysis & verification (`src/analyse.py`, `src/verify.py`):** Verified by running `python run_all.py --no-render`. All 7 raw/cleaning checks passed and 24 of 24 verification assertions matched the generated CSV tables (`gender_distribution.csv`, `age_summary_latest_year.csv`).
- **Graph 3 review (`plot_gender_wage_box`):** Confirmed that the box plot uses the `colorblind` palette, distinct markers (`o` and `^`) and hatching so it does not rely on colour alone, labels the y-axis in RM, and explicitly notes the non-zero vertical axis both on the figure and in the Quarto caption.
- **Graph 4 implementation (`plot_age_median_wages`):** Built horizontal bar chart ordered chronologically across all 11 age brackets (`below_20` to `65_and_over`) starting at RM 0, with direct value labels and the peak bracket (`45–49`) highlighted using the shared `colorblind` palette.