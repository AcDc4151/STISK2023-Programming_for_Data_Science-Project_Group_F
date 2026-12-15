# Contribution statement: `CHOH SIM YEN` (`310681`)

Copy this file to `contribution_<matric>.md`. 150 to 250 words, written by you alone.

**Role:** `Role 5: Product Lead`
**My graph or panel:** `Graph 5: Monthly Median Wages by Age Group and Year`

## What I built

- Developed plot_age_year_heatmap() in src/visualise.py using
  Seaborn and Matplotlib.
- Reused age_year_table() from src/analyse.py to obtain the
  required wage data.
- Integrated Graph 5 into run_all.py and product/graphs.qmd.
- Prepared the figure caption, alternative text and interpretation.
- Updated README.md and the project proposal.

## My graph or panel

- Research questions: Q1 and Q2.
- Purpose: Compare median monthly wages across eleven age
  groups from 2022 to 2026.
- Heatmap advantage: Makes wage patterns across age groups
  and years easier to identify using colour intensity.
- Possible alternative to discuss: A multiple-line chart,
  which could become crowded with eleven age groups.
- Finding: Wages for employees aged 20–24 increased from
  RM1,500 in 2022 to RM1,927 in 2026 (28.5%).

## What I reviewed

- Reviewed the team's existing data processing pipeline.
- Identified a SHA-256 checksum mismatch caused by CSV
  line-ending conversion.
- Restored the original LF line endings and retrieval timestamp.
- Added .gitattributes to prevent similar issues.
- Confirmed that all seven data checks and twenty-four
  result verification checks passed.

## A decision I can defend

- Decision: Use comparable months (January to June) across
  all five years.
- Alternative: Use every available month in each year.
- Justification: Ensure fairer comparisons because 2026
  contains only six months of data.
- Limitation: Wage patterns from July to December in
  previous years are excluded from this comparison.
